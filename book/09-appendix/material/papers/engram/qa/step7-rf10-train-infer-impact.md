# What changes when a convolution spans ten positions?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A width-four, dilation-three convolution reads four values spread over ten positions. Its temporal span says nothing about a tenfold increase in arithmetic or memory traffic.

$$
\mathrm{RF}_{\mathrm{seq}}:\ 1 \;\rightarrow\; 1+(w-1)d = 10
$$

![Rf change impact](../diagrams/engram-01h-rf-change-impact.svg)

During training, the taps can be evaluated in parallel over the sequence. Gradients from one output reach several earlier gated values. During incremental decoding, a ring buffer retains the preceding nine positions and the operator reads only the required offsets.

![Rf10 train infer](../diagrams/engram-01f-rf10-train-infer.svg)

Without this step, each retrieved value contributes locally before subsequent transformer operations mix positions. To measure its contribution, compare identical lookup tables and gates with and without the convolution, including the decode buffer in the memory budget.

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [Counting the taps of a dilated causal convolution](step7-short-conv-receptive-field.md)
