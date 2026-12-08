# Hyper-connections

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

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

## Related notes

- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](05-csa-hca-mixed-attention.md)
- [Manifold-constrained hyper-connections](04-mhc-manifold-hyper-connections.md)
- [The Birkhoff polytope](qa/mhc-birkhoff-polytope.md)
- [DeepSeek-V4](03-v4.md)

## Sources

- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)