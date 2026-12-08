# Fine-grained expert segmentation

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Take 16 experts and activate two per token. Split each expert into four narrower networks and activate eight of the resulting 64. Ignoring routing and communication overhead, the amount of active intermediate width stays roughly constant.

$$
K \times d_{\mathrm{ffn}}
\;\approx\;
mK \times \frac{d_{\mathrm{ffn}}}{m}
$$

![MoE fine grained segmentation](../figures/v2/moe-fine-grained-segmentation.png)

The router can now combine pieces of different specializations. Once it has chosen the set, the layer computes a weighted sum of the selected transformations.

$$
\sum_{i \in \mathcal{S}_t} g_{i,t}\,\mathrm{FFN}_i(u_t),
\quad |\mathcal{S}_t| = K
$$

## How many choices does the router have?

$$
\boxed{\;\#\text{sets} = \binom{N}{K}\;}
$$

$$
\frac{\binom{mN}{mK}}{\binom{N}{K}} = \frac{(mN)!\,K!\,(N-K)!}{(mK)!\,(mN-mK)!\,N!}
$$

![MoE fine grained combinatorics](../figures/v2/moe-fine-grained-combinatorics.png)

There are 120 unordered pairs among 16 experts. There are 4,426,165,368 unordered groups of eight among 64. That is about 37 million times as many possible sets at roughly equal active width.

This counts discrete sets. It says nothing about how frequently training visits them or whether they learn distinct functions. Shared experts, device limits and correlated routes reduce the effective range. Narrower matrix products and more destinations can also make the same FLOP count slower in practice.

## Related notes

- [Balancing expert load with a routing bias](../03-aux-loss-free-moe-routing.md)
- [DeepSeekMoE](../05-deepseek-moe.md)
- [Mechanism questions](README.md)
- [Is the expert centroid a gate weight?](moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](moe-expert-parallel-ep.md)

## Sources

- [arXiv 2401.06066](https://arxiv.org/abs/2401.06066)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
