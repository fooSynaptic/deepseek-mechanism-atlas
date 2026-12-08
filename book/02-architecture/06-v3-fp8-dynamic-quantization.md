# FP8 scaling and accumulation in DeepSeek-V3

> [← Atlas contents](../00-introduction/02-guide.md)

Two errors show up in a long matrix product. First, an outlier can set the scale for many small values. Second, a long sequence of low-precision additions can lose small increments. DeepSeek-V3 addresses the first with local scales and the second with periodic higher-precision accumulation.

![Each activation tile and weight block has its own scale. Partial sums accumulate in FP32 every 128 elements.](figures/v3/v3-fp8-dynamic-quant.svg)

## Follow a tile

An activation group spans 1 × 128 values. A weight block spans 128 × 128. Choose scales for the groups, quantize their values and run the matrix multiply on tensor cores. Each partial product has to recover its own activation and weight scales. A single output-wide multiplier would mix incompatible units.

## Bound the reduction length

At a reduction interval of $N_c=128$, promote partial results and accumulate them in FP32. CUDA cores handle the higher-precision arithmetic while tensor cores continue the low-precision work. Count the elements along the reduction dimension when comparing implementations. A hardware instruction can consume several of those elements.

This is a training-kernel decision. It changes neither the number of routed experts nor the MLA cache format. In particular, the precision of a deployed KV cache is a separate configuration.

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)