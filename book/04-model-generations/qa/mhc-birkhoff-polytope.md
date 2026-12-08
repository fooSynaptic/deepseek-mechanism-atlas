# The Birkhoff polytope

> [← Atlas contents](../../00-introduction/02-guide.md)

A doubly stochastic matrix has nonnegative entries. Each row and each column sums to one.

$$
H_{ij} \ge 0;\quad \sum_j H_{ij}=1\;\forall i;\quad \sum_i H_{ij}=1\;\forall j
$$

The set of all such matrices of size $n$ forms the Birkhoff polytope. Its vertices are permutation matrices. Any point inside can be represented as a convex combination of permutations.

$$
\mathcal{B}_n = \mathrm{conv}\,\{\, P_\pi \mid \pi \in S_n \,\}
$$

## A two-stream example

Picture two streams. You’d like each to keep most of its own signal and pick up a little information from the other. Weight the identity matrix by 0.8 and the swap matrix by 0.2. Each output now gets 80% of its own stream and 20% of the other, and each source contributes a total weight of one.

$$
(X')_i = \sum_{j=1}^{n} H_{ij} X_j, \quad H_{ij}\ge 0,\; \sum_j H_{ij}=1
$$

Row normalization alone would permit both outputs to copy the first stream completely. The column condition rules that out. In mHC, alternating normalizations move a positive matrix toward both constraints. Check the remaining row and column errors after a finite iteration budget.