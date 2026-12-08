# Muon and matrix updates

> [← Atlas contents](../00-introduction/02-guide.md)

Muon acts on a gradient matrix as a matrix. Momentum supplies a direction and an approximate polar decomposition reshapes its singular values. This is why the optimizer needs access to a complete matrix even when training normally shards optimizer state by element.

![Muon optimizer](figures/v4/muon-optimizer.svg)

## One update

$$
G_t=\nabla_W\mathcal{L}_t,\quad
M_t=\mu M_{t-1}+G_t,\quad
O'_t=\mathrm{HybridNewtonSchulz}(\mu M_t+G_t),\quad
O_t=O'_t\cdot\sqrt{\max(n,m)}\cdot\gamma,\quad
W_t=W_{t-1}(1-\eta\lambda)-\eta O_t
$$

The momentum coefficient is 0.95 in the DeepSeek-V4 settings described here. The iteration operates on the momentum-adjusted gradient. Rescaling by the matrix shape and $\gamma=0.18$ sets the update magnitude. Weight decay is 0.1. Parameters assigned to AdamW follow a separate update with $\beta_1=0.9$, $\beta_2=0.95$ and $\varepsilon=10^{-20}$.

## Hybrid Newton–Schulz iteration

$$
M_k=aM_{k-1}+b(M_{k-1}M_{k-1}^\top)M_{k-1}+c(M_{k-1}M_{k-1}^\top)^2M_{k-1}
$$

Normalize the input before iterating and use the orientation that forms the smaller Gram matrix. Early polynomial steps drive the singular values toward one. The final two steps use coefficients $(2,-1.5,0.5)$ to refine the result. A finite iteration is an approximation to the orthogonalized direction.

## Sharding constraint

Elementwise updates can operate on arbitrary fragments. The matrix products above cannot. Assign complete matrices to ranks, arrange them into balanced buckets and pad buckets for reduce-scatter. The implementation described in the report keeps padding below 10%. Include both redistribution and padding when comparing the optimizer's wall time with AdamW.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [arXiv 2502.16982](https://arxiv.org/abs/2502.16982)