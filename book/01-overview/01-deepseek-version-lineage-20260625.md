# How a token moves through DeepSeek

> [← Atlas contents](../00-introduction/02-guide.md)

Imagine asking a coding agent to fix a failing test. You paste in a long log, wait a few seconds, then watch the patch appear a few words at a time. Why the pause before the first word? And once the model has read the log, why does its length still matter?

![A decoder step reads the prefix, mixes information with attention, routes the result through experts and predicts a token.](figures/deepseek-version-quick.svg)

## What fits in a context window?

Start with a file path that appears in hundreds of stack frames. Each occurrence takes up several positions in the prompt. How many depends on the tokenizer. [Byte-pair encoding (BPE)](../04-model-generations/00-v1-bbpe-tokenizer.md) starts with individual bytes and learns which frequent sequences to merge into tokens. Even one extra token per path can add hundreds of positions to the prompt, and the server has to keep track of all of them.

To see what the server stores, consider the original [DeepSeek LLM](../04-model-generations/00-v1.md). Its 7B and 67B models used dense transformer blocks, so every token went through the same feed-forward weights. In standard multi-head attention, each head keeps its own key and value for every position. The 67B model saved space by letting groups of queries share eight key–value (KV) heads.

## What does attention keep?

Once the model has read the log, it can reuse the keys and values it computed along the way. That saves it from running the whole log through the network for every new token. The catch is that each layer needs its own cache, and every concurrent request adds more positions to store.

[DeepSeek-V2](../04-model-generations/00-v2.md) shrank each cache entry. With [Multi-Head Latent Attention (MLA)](../02-architecture/02-mla-latent-attention.md), the model stores a 512-component vector that encodes keys and values together, plus a 64-component key for position. That works out to **576 scalars per position per layer**. The query only matters for the current step, so there’s no need to save it.

![The joint latent and rotary key persist between steps. The query is used only at the current step.](figures/mla-cache.svg)

Even with smaller entries, the model could still end up reading the entire log to write a single token. What if it could skip most of those reads?

## Which positions matter?

Suppose the first stack trace names the failing function and the next thousand lines repeat a warning. In [DeepSeek-V3.2](../04-model-generations/02-v3-2.md), the [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md) scans compact keys to decide which positions deserve a closer look. Main attention then fetches the corresponding latent vectors and computes its own weights. If the indexer skips the function name, that second pass can’t recover it.

![The indexer scores compact keys, selects addresses and gathers the corresponding payloads for attention.](figures/dsa-selection.svg)

[DeepSeek-V4](../04-model-generations/03-v4.md) keeps recent tokens in an exact local window. For older context, it uses [two kinds of compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md). Compressed Sparse Attention (CSA) groups four tokens into one entry and chooses which entries to read for each query. Heavily Compressed Attention (HCA) groups 128 tokens into each entry, leaving so few entries that it can read them all.

![A 128-token span gives 32 four-token records in a CSA layer or one 128-token record in an HCA layer.](figures/kv-groups.svg)

When you ask a follow-up about the same log, some of that work can carry over. In [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md), a causal encoder prepares the global state for the decoder, and some layers can reuse stored keys or a previous selection. Even if the server has saved that state, the decoder still needs its own recent window. Rebuilding it can mean replaying the last few tokens of an otherwise cached prompt.

The same path may appear hundreds of times in the log. In DeepSeek-V4.1-Flash, [Engram](../07-engram/02-engram-series-overview.md) can look up a familiar token sequence while earlier layers run. The lookup depends on token IDs, so it can start early. How much of the result to use depends on the surrounding code.

## Which weights process the result?

Once attention has gathered context, the feed-forward layer has to decide what to do with it. In [DeepSeekMoE](../02-architecture/05-deepseek-moe.md), a mixture of experts (MoE) splits that work. Shared experts run on every token, while a router picks a handful of specialists for this particular token.

![DeepSeek-V2 selects six routed experts from 160. DeepSeek-V3 selects eight from 256. Shared experts run separately.](figures/expert-routing.svg)

That’s why [DeepSeek-V3](../02-architecture/01-v3.md) has two parameter counts worth remembering. You need access to all **671B** parameters to serve the model, but a token uses about **37B**. Where those weights live matters too. If most tokens in a batch need experts on the same device, the others can end up waiting for [expert dispatch](../02-architecture/qa/moe-expert-parallel-ep.md). A [routing bias](../02-architecture/03-aux-loss-free-moe-routing.md) helps spread the load.

## How many tokens can one pass produce?

Back in the log, you find the bug. The caller expects a name, but the function returns a user’s ID. To write `return user.name`, the model would normally score and choose one token at a time. With [speculative decoding](../06-inference-systems/04-dspark-speculative-decoding.md), a smaller model drafts several tokens ahead and the larger model checks them in one pass.

Say the draft repeats the bug and suggests `return user.id`. The larger model might accept `return user` and reject the very next token. The decoder keeps that prefix, samples a replacement and discards the rest of the draft. The [sampling derivation](../06-inference-systems/qa/spec-decode-rejection-sampling.md) shows how to choose the replacement so the output follows the larger model’s distribution.

That partial match can still save time. But if the draft keeps going wrong near the start, most of the checking goes to waste. To see whether the patch actually arrives faster, divide the number of tokens the user receives by the total time spent drafting and checking.

## What changed during training?

The larger model could happily accept `return user.id` and leave the bug in place. To teach it which fixes work, we need feedback from outside the decoding loop. [DeepSeek-R1](../03-post-training-and-r1/02-r1.md) started from DeepSeek-V3-Base. Its [training pipeline](../03-post-training-and-r1/05-training-pipeline.md) combined verified solutions with supervised examples and broader alignment signals.

For a coding task, you might sample several fixes for the same bug and run the tests on each one. [Group Relative Policy Optimization (GRPO)](../03-post-training-and-r1/01-rlvr.md) compares each fix’s reward with the group average. Proximal Policy Optimization (PPO) typically uses a learned value function to estimate the baseline instead.

![PPO uses a learned value estimate. GRPO compares sampled solutions for one problem.](figures/advantage.svg)

With [DeepSeek-V3.1 and DeepSeek-V3.1-Terminus](../04-model-generations/01-v3-1.md), an application can ask the same checkpoint for a direct answer or give it time to reason. But the test suite has no opinion about how long the fix should take.

If a passing test is the only reward, fixing the bug on the first try earns the same score as fixing it on the twentieth. You can see what gets lost in the [four-trajectory example](../03-post-training-and-r1/04-optimize.md). To follow those attempts outside the model, look at how [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md) records each tool result and builds the next request.

## Where does the time go?

![Choose a metric for cache size, expert dispatch, draft acceptance or solution length.](figures/deepseek-version-lineage.svg)

Go back to the pause you saw before the patch appeared. To investigate **time to first token**, check how much of the log the server had to process again. If the first token arrived quickly but the rest trickled out, look at **time per output token**. Check how many weights and KV entries each step read and how much of each draft survived. Keep context length and concurrency the same when you compare runs.

You can use the same approach to isolate a few other costs.

- **Hold training compute fixed.** The [DeepSeek LLM scaling curves](../04-model-generations/00-v1.md#reading-an-isoflop-curve) vary parameter count against the number of training tokens.
- **Separate selection from data movement.** [IndexCache](../05-sparse-attention/06-index-share-logic.md) lets layers reuse a previous selection. If F means a fresh selection and S means a shared one, FFFS skips one indexer call in four and FSSS skips three. [ESS](../06-inference-systems/01-ess-latent-cache-offload.md) tackles a different cost, moving the selected records into GPU memory.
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