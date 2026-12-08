# Counting the taps of a dilated causal convolution

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A causal filter of width w and dilation d samples the current value and w − 1 earlier values.

$$
t,\; t-d,\; t-2d,\; \ldots,\; t-(w-1)d
$$

![Rf change impact](../diagrams/engram-01h-rf-change-impact.svg)

The distance between the oldest and newest sample is measured in gaps. Add one to count both endpoints.

$$
\boxed{\mathrm{RF}_{\mathrm{seq}} = 1 + (w-1)\,d}
$$

![Rf one position](../diagrams/engram-01g-rf-one-position.svg)

For width four and dilation three, the taps lie at offsets 0, 3, 6 and 9. The intervening positions remain available to later time steps even though this output skips them.

$$
\underbrace{t-9}_{\text{tap 0}}\;\cdots\; \underbrace{t-6}_{\text{tap 1}}\;\cdots\; \underbrace{t-3}_{\text{tap 2}}\;\cdots\; \underbrace{t}_{\text{tap 3}}
\quad\Rightarrow\quad \mathrm{RF}_{\mathrm{seq}} = t - (t-9) + 1 = 10
$$

![Residual step78](../diagrams/engram-01e-residual-step78.svg)

The operator works on gated memory vectors. Each vector can itself represent several input tokens, so distinguish the convolution's span from the full token history that can influence its output.

$$
Y = \mathrm{SiLU}(\mathrm{Conv1D}(\mathrm{RMSNorm}(\tilde{V}))) + \tilde{V}
$$

![Rf10 train infer](../diagrams/engram-01f-rf10-train-infer.svg)

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [Why gate a row after retrieving it?](step6-context-gating-rationale.md)
- [What changes when a convolution spans ten positions?](step7-rf10-train-infer-impact.md)
