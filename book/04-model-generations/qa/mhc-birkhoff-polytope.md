# The Birkhoff polytope

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A doubly stochastic matrix has nonnegative entries. Each row and each column sums to one.

$$
H_{ij} \ge 0;\quad \sum_j H_{ij}=1\;\forall i;\quad \sum_i H_{ij}=1\;\forall j
$$

The set of all such matrices of size $n$ forms the Birkhoff polytope. Its vertices are permutation matrices. Any point inside can be represented as a convex combination of permutations.

$$
\mathcal{B}_n = \mathrm{conv}\,\{\, P_\pi \mid \pi \in S_n \,\}
$$

## A two-stream example

Take the identity matrix with weight 0.8 and the swap matrix with weight 0.2. Output one gets 80% of stream one and 20% of stream two. Output two gets the complementary mixture. Both original streams contribute a total weight of one.

$$
(X')_i = \sum_{j=1}^{n} H_{ij} X_j, \quad H_{ij}\ge 0,\; \sum_j H_{ij}=1
$$

Row normalization alone would permit both outputs to copy the first stream completely. The column condition rules that out. In mHC, alternating normalizations move a positive matrix toward both constraints. Check the remaining row and column errors after a finite iteration budget.

## Related notes

- [Hyper-connections](../04b-hyper-connections.md)
- [Manifold-constrained hyper-connections](../04-mhc-manifold-hyper-connections.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [How sliding-window attention fits beside compressed KV](v4-swa-sliding-window.md)
