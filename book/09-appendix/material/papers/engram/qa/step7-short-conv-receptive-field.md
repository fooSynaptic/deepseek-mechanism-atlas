# Counting the taps of a dilated causal convolution

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

A causal filter of width w and dilation d samples the current value and w − 1 earlier values.

$$
t,\; t-d,\; t-2d,\; \ldots,\; t-(w-1)d
$$

![Rf change impact](../diagrams/engram-01h-rf-change-impact.svg)

Try counting from position 0 through position 9. There are nine gaps between them, but ten positions once you include both endpoints. That’s where the extra one in the formula comes from.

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