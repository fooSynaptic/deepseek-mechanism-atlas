# Hash routing and FP4 experts

> [← Atlas contents](../00-introduction/02-guide.md)

To follow a token through a DeepSeek-V4 expert layer, ask which experts it visits and how many bytes the GPU has to read for each one. In early layers, a deterministic lookup answers the first question. Storing routed weights at lower precision changes the answer to the second.

![Hash MoE routing](figures/v4/hash-moe-routing.svg)

## Why use the token ID?

Near the embedding layer, the representation still reflects token identity strongly. A fixed mapping from token ID to expert indices avoids repeatedly learning or computing a context-dependent choice there. The same token can still produce different outputs because the selected experts receive its current hidden state. Deeper layers use learned routing as contextual differences become more informative.

## Why quantize the experts?

The expert pool contains many more parameters than a single token activates. Reducing the bytes per weight helps fit the pool in memory and reduces traffic for selected experts. Quantization-aware training exposes the model to errors from the intended low-precision representation. Scale metadata, packing and supported kernels determine the realized savings.

![Hash MoE evolution chain](figures/hash-moe-evolution-chain.svg)

The mechanism applies to both Pro and Flash. A token's expert assignment, the number of active parameters and the precision of the stored matrix are three distinct quantities. FP4 expert weights and the later FP4 main KV cache also belong to different tensors.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [collections / deepseek-ai](https://huggingface.co/collections/deepseek-ai/deepseek-v4)