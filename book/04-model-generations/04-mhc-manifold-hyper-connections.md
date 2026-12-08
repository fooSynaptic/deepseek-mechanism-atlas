# Manifold-constrained hyper-connections

> [← Atlas contents](../00-introduction/02-guide.md)

In a deep stack of hyper-connections the residual path is itself a product of matrices. The mHC paper reports signal amplification on the order of 3,000× for an unconstrained configuration. DeepSeek-V4 uses a constrained residual mixer to keep the direct path stable while retaining multiple streams.

![Mhc doubly stochastic matrix](figures/mhc/mhc-doubly-stochastic-matrix.svg)

## What the constraint buys

$$
H_{ij} \ge 0 \quad \forall i,j; \qquad
\sum_{j=1}^{n} H_{ij} = 1 \;\; \forall i; \qquad
\sum_{i=1}^{n} H_{ij} = 1 \;\; \forall j
$$

Read across a row to see how one destination mixes the source streams. Now read down a column to see where one source ends up. When both sums equal one and all entries are nonnegative, the matrix is doubly stochastic. The set of all such matrices is the Birkhoff polytope.

$$
\mathcal{B}_n = \mathrm{conv}\,\{\, P_\pi \mid \pi \in S_n \,\}
$$

$$
(X')_i = \sum_{j=1}^{n} H_{ij} X_j, \qquad H_{ij} \ge 0,\; \sum_j H_{ij} = 1
$$

Each output is a weighted average of the inputs, so the carry path can’t amplify it beyond the largest input norm. The column constraint also stops every destination from copying the same source. You can still swap two streams outright. Even after many layers, the product of these doubly stochastic mixers remains doubly stochastic.

$$
\|(X')_i\| \le \sum_j H_{ij} \|X_j\| \le \max_j \|X_j\|
$$

## From logits to a usable mixer

Start with unconstrained logits, make the entries positive, then alternate row and column normalization. Finite Sinkhorn–Knopp iterations approximate the target. Check both sets of sums, since the last normalization can perturb the other one.

$$
K \leftarrow \mathrm{diag}(r)^{-1} K \mathrm{diag}(c)^{-1}
$$

$$
\mathrm{out}_j = \mathrm{post\_mix}_j \cdot x + \sum_i \mathrm{comb\_mix}_{ij} \cdot \mathrm{residual}_i
$$

The result constrains the direct transport of residual streams. The attention and feed-forward branches can still add new information. The paper reports about 6.7% training overhead at expansion factor four after system optimizations. The expansion factor, number of normalization rounds and kernel implementation all matter to that figure.

## Sources

- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)