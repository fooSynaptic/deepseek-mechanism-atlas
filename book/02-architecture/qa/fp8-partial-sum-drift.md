# Why partial sums drift

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Consider a single output entry of a matrix multiplication.

$$
Y_{i,j} = \sum_{k=1}^{K} X_{i,k}\, W_{k,j}
$$

The running sum is the value after processing only part of the reduction. Finite precision rounds each update. Once the accumulated value is large, an increment small relative to its spacing may disappear.

$$
\hat{s}_t = \mathrm{round}\bigl(\hat{s}_{t-1} + \mathrm{round}(p_t)\bigr)
$$

$$
\hat{s}_K - s_K \approx \sum_{t=1}^{K} \epsilon_t
$$

The first-order expression shows why a long chain can retain the effects of many small rounding events. Cancellation can leave a tiny final result even when the intermediate products were large.

## Two independent controls

Local activation and weight scales protect the inputs before multiplication. Periodic promotion limits the length of the reduced-precision addition chain. In the V3 kernel, a partial result covering 128 reduction elements is rescaled and accumulated into FP32 registers. The tensor-core accumulator can then begin the next segment.

Promotion preserves subsequent additions more accurately. It cannot recover input information already lost during quantization. To distinguish the errors, compare a higher-precision reference with a run that quantizes inputs but accumulates in FP32 throughout, then change the promotion interval.

## Related notes

- [Mechanism questions](README.md)
- [What does MMA mean in FP8 training?](fp8-mma-term.md)
- [FP8 scaling and accumulation in V3](../06-v3-fp8-dynamic-quantization.md)
