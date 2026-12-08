# How a token moves through DeepSeek

> [← Atlas contents](../00-introduction/02-guide.md)

A coding agent has just read a long test log. To suggest the next edit, the model must find the relevant failure, process the current token and choose what to write next. Which part of that work grows with the log, and which part repeats for every output token?

![A decoder step reads the prefix, mixes information with attention, routes the result through experts and predicts a token.](figures/deepseek-version-quick.svg)

## What fits in a context window?

The model sees token IDs. [Byte-pair encoding (BPE)](../04-model-generations/00-v1-bbpe-tokenizer.md) starts from bytes and merges common sequences. A path that appears in hundreds of stack frames might use several tokens each time. The tokenizer therefore affects both the length of the prompt and how much state the server has to keep.

The original [DeepSeek LLM](../04-model-generations/00-v1.md) used dense transformer blocks. Its 7B and 67B models provide a useful baseline. In a dense feed-forward layer, every token uses the same weights. Standard multi-head attention keeps a key and value for every head at every position. The 67B model already saved space by sharing eight key–value (KV) heads across groups of queries.

## What does attention keep?

At each decode step, attention reads earlier positions. Caching their keys and values avoids running the whole prefix again. The cache still grows with the number of tokens, the number of layers and the number of concurrent requests.

[DeepSeek-V2](../04-model-generations/00-v2.md) changed the size of a cache entry. Its [Multi-Head Latent Attention (MLA)](../02-architecture/02-mla-latent-attention.md) stores a joint latent vector with 512 components and a positional key with 64. The total is **576 scalars per position per layer**. The current query is computed afresh.

![The joint latent and rotary key persist between steps. The query is used only at the current step.](figures/mla-cache.svg)

Compression changes how much data each position occupies. A second question matters for a long log. How many of those positions does a query need to read?

## Which positions matter?

In [DeepSeek-V3.2](../04-model-generations/02-v3-2.md), the [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md) scans compact keys and returns promising positions. Main attention fetches the corresponding latent vectors and computes its own weights. A useful indexer needs to retain the line that explains the error, even if many nearby lines look similar.

![The indexer scores compact keys, selects addresses and gathers the corresponding payloads for attention.](figures/dsa-selection.svg)

[DeepSeek-V4](../04-model-generations/03-v4.md) keeps recent tokens in an exact local window. For older context, it uses [two kinds of compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md). Compressed Sparse Attention (CSA) groups four tokens into one entry and selects the entries most relevant to the query. Heavily Compressed Attention (HCA) groups 128 tokens into one entry and reads every compressed entry.

![A 128-token span gives 32 four-token records in a CSA layer or one 128-token record in an HCA layer.](figures/kv-groups.svg)

In [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md), the causal encoder prepares the global state used by the decoder. Some layers can reuse stored keys or a prior selection. The decoder still needs its own recent window. That distinction explains why restoring a long prefix can require a short replay at its end.

## Which weights process the result?

Attention mixes information across positions. The feed-forward sublayer transforms the result at each position. [DeepSeekMoE](../02-architecture/05-deepseek-moe.md) uses a mixture of experts (MoE). Shared experts handle common features, and the router selects specialists for the current token.

![DeepSeek-V2 selects six routed experts from 160. DeepSeek-V3 selects eight from 256. Shared experts run separately.](figures/expert-routing.svg)

For [DeepSeek-V3](../02-architecture/01-v3.md), 671B total parameters and roughly 37B active per token answer different capacity questions. The deployment needs access to the full model. Each token visits only a fraction of it. If too many tokens choose the same device, [expert dispatch](../02-architecture/qa/moe-expert-parallel-ep.md) can hold up the batch. A [routing bias](../02-architecture/03-aux-loss-free-moe-routing.md) helps distribute that work.

## How many tokens can one pass produce?

The output head scores possible next tokens. Standard decoding accepts one and repeats. [Speculative decoding](../06-inference-systems/04-dspark-speculative-decoding.md) lets a smaller predictor draft several tokens. The target checks them together, accepting the valid prefix. After the first rejection, it samples a correction and discards the rest of the draft.

A predictable boilerplate edit can yield a long accepted prefix. A surprising identifier can cut it short. Compare the number of tokens emitted per second, including the time to draft and verify each block. The [sampling derivation](../06-inference-systems/qa/spec-decode-rejection-sampling.md) explains how to preserve the target distribution.

## What changed during training?

Two models can run the same operations and produce very different answers. [DeepSeek-R1](../03-post-training-and-r1/02-r1.md) starts from DeepSeek-V3-Base. Its [training pipeline](../03-post-training-and-r1/05-training-pipeline.md) uses verified solutions, supervised examples and broader alignment signals.

[Group Relative Policy Optimization (GRPO)](../03-post-training-and-r1/01-rlvr.md) compares completions for the same prompt against the group’s mean reward. In Proximal Policy Optimization (PPO), a learned value function typically provides the baseline.

![PPO uses a learned value estimate. GRPO compares sampled solutions for one problem.](figures/advantage.svg)

[DeepSeek-V3.1 and DeepSeek-V3.1-Terminus](../04-model-generations/01-v3-1.md) let an application request either a direct answer or extended reasoning from the same checkpoint. For the coding agent, that choice affects how long it takes to produce a patch.

A passing test can reward a correct fix without distinguishing a short solution from a long sequence of failed attempts. The [four-trajectory example](../03-post-training-and-r1/04-optimize.md) shows exactly what a binary reward loses. [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md) handles the next step outside the model, recording the tool result and assembling the next request.

## Where does the time go?

![Choose a metric for cache size, expert dispatch, draft acceptance or solution length.](figures/deepseek-version-lineage.svg)

For the test-log example, measure **time to first token** separately from **time per output token**. A long wait before generation points toward prompt processing and prefix reuse. Slow streaming warrants a look at active weights, KV reads and draft acceptance. Compare requests at the same context length and concurrency.

Three comparisons help separate the costs of training, retrieval and input processing.

- **Hold training compute fixed.** The [DeepSeek LLM scaling curves](../04-model-generations/00-v1.md#reading-an-isoflop-curve) vary parameter count against the number of training tokens.
- **Count indexer calls and memory transfers separately.** [IndexCache](../05-sparse-attention/06-index-share-logic.md) can skip one indexer call in four with FFFS, or three in four with FSSS. [ESS](../06-inference-systems/01-ess-latent-cache-offload.md) changes where selected payloads live. The two savings come from separate operations.
- **Change the input modality.** [Visual primitives](../09-appendix/03-thinking-with-visual-primitives-highlights.md) show how image patches become model tokens and then compressed cache entries.

## Sources

- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [deepseek-ai / DeepSeek-V3.2-Exp · DeepSeek_V3_2.pdf](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [Paper · Thinking with Visual Primitives](../09-appendix/papers/Thinking_with_Visual_Primitives.pdf)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [deepseek-ai / DeepGEMM · 200](https://github.com/deepseek-ai/DeepGEMM/pull/200)