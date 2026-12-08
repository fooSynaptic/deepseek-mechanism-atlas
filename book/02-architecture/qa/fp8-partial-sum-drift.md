# Why partial sums drift

> [← Atlas contents](../../00-introduction/02-guide.md)

Consider a single output entry of a matrix multiplication.

$$
Y_{i,j} = \sum_{k=1}^{K} X_{i,k}\, W_{k,j}
$$

Imagine adding a small product to a running total that’s already large. The hardware has to round the new total to a value it can represent. If the product is too small to move the total to the next representable value, the stored sum may stay exactly where it was.

$$
\hat{s}_t = \mathrm{round}\bigl(\hat{s}_{t-1} + \mathrm{round}(p_t)\bigr)
$$

$$
\hat{s}_K - s_K \approx \sum_{t=1}^{K} \epsilon_t
$$

The first-order expression shows why a long chain can retain the effects of many small rounding events. Cancellation can leave a tiny final result even when the intermediate products were large.

## Two independent controls

Local activation and weight scales protect the inputs before multiplication. Periodic promotion limits the length of the reduced-precision addition chain. In the DeepSeek-V3 kernel, a partial result covering 128 reduction elements is rescaled and accumulated into FP32 registers. The tensor-core accumulator can then begin the next segment.

Promotion preserves subsequent additions more accurately. It cannot recover input information already lost during quantization. To distinguish the errors, compare a higher-precision reference with a run that quantizes inputs but accumulates in FP32 throughout, then change the promotion interval.