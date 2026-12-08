# What changes when a convolution spans ten positions?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

How can a convolution cover ten positions with only four reads? With width four and dilation three, it uses the current value and the values three, six and nine steps back. The gaps widen the span without adding any taps.

$$
\mathrm{RF}_{\mathrm{seq}}:\ 1 \;\rightarrow\; 1+(w-1)d = 10
$$

![Rf change impact](../diagrams/engram-01h-rf-change-impact.svg)

During training, the taps can be evaluated in parallel over the sequence. Gradients from one output reach several earlier gated values. During incremental decoding, a ring buffer retains the preceding nine positions and the operator reads only the required offsets.

![Rf10 train infer](../diagrams/engram-01f-rf10-train-infer.svg)

Without this step, each retrieved value contributes locally before subsequent transformer operations mix positions. To measure its contribution, compare identical lookup tables and gates with and without the convolution, including the decode buffer in the memory budget.