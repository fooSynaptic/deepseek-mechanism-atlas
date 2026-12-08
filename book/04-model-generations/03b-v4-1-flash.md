# DeepSeek-V4.1-Flash

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A long agent session can read thousands of tokens of tool output to write a short command. Three costs matter on a cache miss. How many layers must process the input? How many bytes must stay in accelerator memory? What has to survive on the host or SSD for the next turn?

V4.1-Flash changes all three. Its multimodal backbone has 552B parameters and incorporates 196B of conditional memory. The reported active parameter counts are about **8B per input token** and **16B per generated token**. V4-Flash used 13B active parameters out of 284B. Both models target contexts up to one million tokens.

![CSA vs CSA2](figures/csa-vs-csa2.svg)

## Why the encoder can prepare decoder keys

The first 20 layers of the 40-layer transformer form a causal encoder. A token sees only its prefix. Each decoder layer can project global keys and values from the encoder's final hidden state. Consequently, preparing global state for a long prompt requires the first half of the backbone. Generation still runs through the decoder.

Local sliding-window attention (SWA) is different. Every layer derives local keys and values from its own hidden states. The runtime must recover that state near the end of the prefix before it can decode. The saving approaches half the layer work on long inputs. Both passes still scale with input length.

![Ced inference process](figures/ced-inference-process.svg)

## Three ways to read compressed history

The main query and local attention run in all three CSA2 modes. What changes is the work that the current layer borrows from an earlier one.

- **Full** writes compressed main KV, projects indexer keys from that representation, scores candidate positions and chooses a new top-k set.
- **Reindex** keeps the most recent Full layer's main KV and indexer keys. A new indexer query can change the selection.
- **Reuse** keeps the selection too. The current main query still computes its own attention weights.

![KV types core attention](figures/kv-types-core-attention.svg)

The decoder narrows the search in two passes. Its first Full layer selects 2,048 blocks of eight positions, giving a pool of 16,384 candidates. Subsequent Reindex layers select 512 entries within that pool. The deeper scorer can therefore operate on a bounded set even as the history grows.

![CSA2 inference process](figures/csa2-inference-process.svg)

Main KV uses E2M1 FP4 with one E4M3 scale per 16 channels. Combined with sharing, the reported global footprint is about **890 bytes per token**, a quarter of the V4-Flash figure. This measures global KV in HBM. It excludes several working buffers. The reported fused Reuse paths take about 15 kernels during prefill and 11 during decoding.

## Bounded replay and persistent storage

The long-lived store retains compressed global state. Local SWA entries live briefly in a host DRAM pool sized at roughly a tenth of machine memory. On a miss, the runtime replays a bounded suffix to reconstruct the decoder's local state. This trades reconstruction work for a persistent footprint of roughly one eighth of V4-Flash's. The one-quarter and one-eighth ratios refer to different storage tiers.

## Training and evaluation

DeepSeek-ViT and an MLP connect image inputs to the language model from pretraining onward. Each MoE layer has one shared expert and 384 routed experts, six active per token. Routing tracks balancing biases separately for text and images. Other changes include Engram lookups and fused single-pass mHC. DSpark enters after pretraining.

The reported corpus spans 45T tokens. The sparse-training window starts at 64K and grows to 1M around the 34T-token mark. For Instruct, record the reasoning effort (1–100) alongside results. Coding evaluations also depend on the harness and the tools it exposes. A run with DSH Minimal and one with Standard offer different action spaces even when the checkpoint is identical.

## Related notes

- [Engram reference implementation](../07-engram/01-engram-guide.md)
- [Thinking with Visual Primitives](../09-appendix/03-thinking-with-visual-primitives-highlights.md)
- [Model and mechanism index](../01-overview/02-versions-guide.md)
- [Balancing expert load with a routing bias](../02-architecture/03-aux-loss-free-moe-routing.md)
- [Compressed sparse attention and heavily compressed attention](05-csa-hca-mixed-attention.md)
- [DeepSeekMoE](../02-architecture/05-deepseek-moe.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [Speculative decoding and DSpark](../06-inference-systems/04-dspark-speculative-decoding.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Manifold-constrained hyper-connections](04-mhc-manifold-hyper-connections.md)
- [How sliding-window attention fits beside compressed KV](qa/v4-swa-sliding-window.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)
- [DeepSeek-V4](03-v4.md)

## Sources

- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [www.alphaxiv.org · 2609.DeepSeek V4 1 flash.pdf](https://www.alphaxiv.org/abs/2609.deepseek-v4-1-flash.pdf)