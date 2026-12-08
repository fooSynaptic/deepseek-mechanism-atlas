# How DeepSeek models evolved

> [← Atlas](../00-introduction/02-guide.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Read this timeline along two axes. A change to the backbone alters the operations a serving engine must implement. A change to training can produce different behavior on the same backbone. R1 illustrates the second case. Sparse attention in V3.2 illustrates the first.

![Version quick](figures/deepseek-version-quick.svg)

![Version lineage](figures/deepseek-version-lineage.svg)

## V1 and the training budget

The dense 7B and 67B models establish a reference for interpreting later active-parameter counts. An IsoFLOP curve compares model sizes at a fixed compute budget. Each point trades parameters against training tokens. The minimum shows the best observed allocation for that budget.

![Fig4a isoflop](../04-model-generations/figures/v1/scaling-law/deepseek-fig4a-isoflop.png)

The unit of data matters as well. Byte-level BPE merges frequent byte sequences. A different vocabulary changes how many training tokens represent a fixed corpus and how much text fits into a context window.

![BBPE process example](../04-model-generations/figures/v1/bbpe/bbpe-process-example.svg)

## V2 and the cost of remembering a prefix

A decoder needs information from every earlier position. MLA projects the hidden state into a compact latent and keeps a separate positional component. At decode time the engine can absorb projection matrices into other operations and read that latent directly.

![MLA forward flow](../02-architecture/figures/mla-forward-flow.svg)

V2 also divides the feed-forward network into shared and routed experts. A token can use common features and a small selection of specialized paths in the same layer.

## V3 and the cost of moving tokens

V3 expands the expert pool while keeping per-token activation sparse. A correction bias steers traffic away from busy experts. A small sequence-level loss addresses imbalances that remain within an individual example.

![V3 MoE vs V2](../02-architecture/figures/v3-moe-vs-v2.svg)

FP8 training reduces the traffic associated with large matrix multiplications. Group scaling and periodic higher-precision accumulation limit the error. Multi-token prediction adds supervision at future positions and supplies a possible draft path during serving.

## R1 and verifiable feedback

In January 2025, R1 showed how much reasoning behavior could change on the V3 base. R1-Zero trained on rule-based feedback. R1 added supervised stages and broader alignment. GRPO estimates a relative advantage from completions of the same prompt, saving the cost of a separately trained value model.

![GRPO vs PPO](../03-post-training-and-r1/figures/grpo-vs-ppo.svg)

## V3.1, Terminus and V3.2

V3.1 brings direct answers and extended reasoning into one hybrid model. Terminus refines that behavior. Independently, the efficient way to compute attention depends on the workload. A large prefill can favor explicit projections. A single decode query can favor a compact cache.

![MLA mode switch](../02-architecture/figures/v3/mla-mode-switch.svg)

V3.2-Exp introduced a lightweight indexer in September 2025. The December V3.2 release combines sparse attention with further post-training. The indexer scores possible positions. Main attention then computes weights over the selected subset.

![DSA pipeline](../05-sparse-attention/figures/dsa-pipeline.svg)

## V4 and heterogeneous state

V4 combines a local window with compressed views of older history. Some layers select among compressed entries. Others read a more aggressively compressed sequence. A serving engine must track the state and alignment of each representation separately.

![V4 hetero KV](figures/v4/v4-hetero-kv.svg)

V4.1-Flash separates causal encoding from decoding and adds different degrees of cross-layer reuse. For long tool outputs, compare the cost of processing a new prompt with the cost of restoring a saved prefix. DeepSeek Harness determines what the application actually sends on the next turn.

## A visual branch

Visual primitives let the model interleave points or boxes with text. The following figures show how images enter the language model, how the token budget changes with resolution and which evaluations require spatial reasoning.

![2 architecture pipeline](../09-appendix/figures/visual-primitives/fig-2-architecture-pipeline.png)

![1 token efficiency](../09-appendix/figures/visual-primitives/fig-1-token-efficiency.png)

![1 benchmark](../09-appendix/figures/visual-primitives/table-1-benchmark.png)

## Two independent ways to reduce serving work

IndexCache reuses a selected set across layers. In the FFFS example, three layers run their indexer and one reuses a result. That saves one call in four. FSSS would save three calls in four. The attention operation still runs at each layer.

![Index share fffs](../05-sparse-attention/figures/index-share-fffs.svg)

Offload changes where cache entries live. In dense attention a query may need the entire latent history, making transfer expensive. Sparse selection lets an engine fetch a smaller working set, provided the index stays available and the selected rows arrive in time.

![V3 MLA latent KV offload](figures/v3-mla-latent-kv-offload.svg)

![ESS dual cache](../05-sparse-attention/figures/ess-dual-cache.svg)

For an end-to-end comparison, record the context length, batch size, cache hit rate and accepted draft length. Each can change the bottleneck even when the model checkpoint stays fixed.

## Related notes

- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Balancing expert load with a routing bias](../02-architecture/03-aux-loss-free-moe-routing.md)
- [Byte-level BPE and the V1 vocabulary](../04-model-generations/00-v1-bbpe-tokenizer.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [DeepSeek-R1](../03-post-training-and-r1/02-r1.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [DeepSeekMoE](../02-architecture/05-deepseek-moe.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [Engram and conditional memory](../07-engram/02-engram-series-overview.md)
- [Engram reference implementation](../07-engram/01-engram-guide.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [FP8 scaling and accumulation in V3](../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [From dense V1 to sparse V3](04-deepseek-v1-to-v3-lineage.md)
- [Hash routing and FP4 experts](../04-model-generations/06-hash-moe-fp4.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)
- [How DeepSeek-R1 was trained](../03-post-training-and-r1/05-training-pipeline.md)
- [How sliding-window attention fits beside compressed KV](../04-model-generations/qa/v4-swa-sliding-window.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Model and mechanism index](02-versions-guide.md)
- [Multi-head latent attention](../02-architecture/02-mla-latent-attention.md)
- [Muon and matrix updates](../04-model-generations/07-muon-optimizer.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [Reinforcement learning with verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- [Sparse attention reading guide](../05-sparse-attention/01-dsa-guide.md)
- [Speculative decoding and DSpark](../06-inference-systems/04-dspark-speculative-decoding.md)
- [The sequence-level balance loss](../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Thinking with Visual Primitives](../09-appendix/03-thinking-with-visual-primitives-highlights.md)
- [V4 KV layout](../06-inference-systems/05-v4-kv-layout.md)
- [Why the scaling plots use FLOPs per token](qa/v1-scaling-law-c-vs-md.md)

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
- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [Paper · Thinking with Visual Primitives](../09-appendix/papers/Thinking_with_Visual_Primitives.pdf)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [deepseek-ai / DeepGEMM · 200](https://github.com/deepseek-ai/DeepGEMM/pull/200)