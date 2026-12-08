# Fine-grained expert segmentation

> [← Atlas contents](../../00-introduction/02-guide.md)

Take 16 experts and activate two per token. Split each expert into four narrower networks and activate eight of the resulting 64. Ignoring routing and communication overhead, the amount of active intermediate width stays roughly constant.

$$
K \times d_{\mathrm{ffn}}
\;\approx\;
mK \times \frac{d_{\mathrm{ffn}}}{m}
$$

![Splitting an expert into narrower units](../figures/v2/moe-fine-grained-segmentation.png)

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

![How segmentation changes the number of routes](../figures/v2/moe-fine-grained-combinatorics.png)

With 16 experts you can pick a pair in 120 ways. With 64 narrower experts you can pick eight in 4,426,165,368 ways. That’s about 37 million times as many possible sets for roughly the same active width.

This counts discrete sets. It says nothing about how frequently training visits them or whether they learn distinct functions. Shared experts, device limits and correlated routes reduce the effective range. Narrower matrix products and more destinations can also make the same FLOP count slower in practice.

## Sources

- [arXiv 2401.06066](https://arxiv.org/abs/2401.06066)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)