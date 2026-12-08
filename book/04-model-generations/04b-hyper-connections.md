# Hyper-connections

> [← Atlas contents](../00-introduction/02-guide.md)

An ordinary residual connection carries one vector forward and adds the result of a sublayer.

$$
x_{l+1} = x_l + F_l(x_l)
$$

Hyper-connections give each token several residual streams. At layer $\ell$, write the state as a collection of $n$ vectors of width $d$.

$$
\mathbf{r}_l = (r_{l,1}, \ldots, r_{l,n}), \quad r_{l,i} \in \mathbb{R}^d
$$

![Hyper connections](figures/mhc/hyper-connections.svg)

## Three mixing operations

**Read.** A pre-mixing map combines the streams into the input $\tilde{x}_\ell$ for a single attention or feed-forward operation. Widening the residual state does not require running that expensive operation once per stream.

$$
y_l = F_l(\tilde{x}_l) \quad (F_l = \text{Attention or FFN/MoE})
$$

**Write.** A post-mixing map determines how much of the new result reaches each output stream. **Carry.** A residual mixing matrix decides which earlier streams contribute directly to each destination.

$$
r_{l+1,j} = H^{\mathrm{post}}_j \cdot y_l + \sum_i H^{\mathrm{comb}}_{ji} \cdot r_{l,i}
$$

The ordinary identity path is a special case. With unconstrained mixing, a signal can instead pass through a long product of learned matrices. Even modest amplification at one layer can compound across depth. This motivates constraining the carry matrix in mHC.

## Sources

- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)