# FP8 scaling and accumulation in DeepSeek-V3

> [← Atlas contents](../00-introduction/02-guide.md)

Two errors show up in a long matrix product. First, an outlier can set the scale for many small values. Second, a long sequence of low-precision additions can lose small increments. DeepSeek-V3 addresses the first with local scales and the second with periodic higher-precision accumulation.

![Each activation tile and weight block has its own scale. Partial sums accumulate in FP32 every 128 elements.](figures/v3/v3-fp8-dynamic-quant.svg)

## Follow a tile

Imagine one activation is much larger than the rest. If every value shared its scale, many small values would lose precision. DeepSeek-V3 gives each 1 × 128 activation group and each 128 × 128 weight block its own scale. After the tensor cores multiply the quantized values, each partial product needs its own pair of scales restored before the results can be added.

## Bound the reduction length

At a reduction interval of $N_c=128$, promote partial results and accumulate them in FP32. CUDA cores handle the higher-precision arithmetic while tensor cores continue the low-precision work. Count the elements along the reduction dimension when comparing implementations. A hardware instruction can consume several of those elements.

This choice tells you how DeepSeek-V3 trained its matrix multiplications. To work out how much memory you need to serve it, check the deployed key–value cache precision separately. The training format also leaves expert selection unchanged.

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)