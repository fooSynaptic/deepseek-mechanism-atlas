# DeepSeek-V4.1-Flash

> [← Atlas contents](../00-introduction/02-guide.md)

Ask a coding agent to run a failing test and it may read thousands of tokens of output just to write a one-line command. When the next turn starts, how much of that log does it have to process again? Follow the log through the model, GPU memory and persistent storage to see where the time goes.

DeepSeek-V4.1-Flash spends different amounts of work reading the log and writing the command. Of its 552B parameters, which include 196B of conditional memory, it activates about **8B per input token** and **16B per generated token**. DeepSeek-V4-Flash used 13B active parameters out of 284B. Both target contexts of up to one million tokens.

In DeepSeek-V4, each Compressed Sparse Attention (CSA) layer builds its own global cache. DeepSeek-V4.1-Flash extends that design with CSA2, which lets layers share cached entries and reuse a previous selection.

![How CSA and CSA2 differ in the work each layer repeats](figures/csa-vs-csa2.svg)

## Why the encoder can prepare decoder keys

The first 20 of the transformer’s 40 layers form a causal encoder, so each token sees only its prefix. The decoder layers can all derive their global keys and values from the encoder’s final hidden state. That means the model can prepare global state for the entire log after running just the first half of the network. It still runs the decoder to generate the command.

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

How much memory does that leave on the GPU? The main key–value (KV) cache uses E2M1 FP4 with one E4M3 scale per 16 channels. With sharing, global KV takes about **890 bytes per token** in high-bandwidth memory, a quarter of the DeepSeek-V4-Flash figure. That count excludes several working buffers. The reported fused Reuse paths use about 15 kernels in prefill and 11 in decoding.

## Bounded replay and persistent storage

On the next turn, the server can reload the compressed global state from persistent storage. It keeps the recent sliding-window state briefly in a host DRAM pool sized at roughly a tenth of machine memory. If that state is gone, replaying a short suffix rebuilds it.

That replay helps explain why you’ll see two different savings quoted. The persistent store uses roughly **one eighth** of the space DeepSeek-V4-Flash needed. The **one quarter** above refers to global KV on the GPU.

## Training and evaluation

Images enter the language model through DeepSeek-ViT and a multilayer perceptron (MLP) from the start of pretraining. When a token reaches a mixture-of-experts (MoE) layer, it goes to one shared expert and six of 384 routed experts. The router keeps separate balancing biases for text and images.

The model can also recognize familiar phrases before it has worked out what they mean here. [Engram](../07-engram/02-engram-series-overview.md) looks up a memory row using a short sequence of token IDs. Once the surrounding context is available, a gate decides how much of that row to use. This lets the memory read start while earlier layers are still running.

The backbone uses a fused, single-pass implementation of [manifold-constrained hyper-connections (mHC)](04-mhc-manifold-hyper-connections.md). [DSpark](../06-inference-systems/04-dspark-speculative-decoding.md) comes in after pretraining.

The reported corpus spans 45T tokens. The sparse-training window starts at 64K and grows to 1M around the 34T-token mark. For Instruct, record the reasoning effort (1–100) alongside results. Coding evaluations also depend on the harness and the tools it exposes. A run with DSH Minimal and one with Standard offer different action spaces even when the checkpoint is identical.

## Sources

- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [www.alphaxiv.org · 2609.DeepSeek V4 1 flash.pdf](https://www.alphaxiv.org/abs/2609.deepseek-v4-1-flash.pdf)