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

A row describes how a destination combines source streams. A column accounts for how one source is distributed. A nonnegative matrix satisfying both conditions is doubly stochastic. The feasible set is the Birkhoff polytope.

$$
\mathcal{B}_n = \mathrm{conv}\,\{\, P_\pi \mid \pi \in S_n \,\}
$$

$$
(X')_i = \sum_{j=1}^{n} H_{ij} X_j, \qquad H_{ij} \ge 0,\; \sum_j H_{ij} = 1
$$

Every output on the carry path is a convex combination. The row condition bounds the size of each mixture, and the column condition prevents the mixer from copying all its mass into a favored source. A permutation is allowed. Repeated application of such mixers also preserves the constraint.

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