# Why the scaling plots use FLOPs per token

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The familiar estimate for dense transformer training multiplies parameter count $N$ by the number of tokens $D$ and a factor for forward and backward matrix products.

$$
C \approx 6ND
$$

That shortcut is useful when parameter-dependent products dominate. Sequence-dependent attention work, vocabulary projections and the convention for counting embeddings can shift the estimate. The V1 report compares several conventions on the same models.

$$
\begin{aligned}
6N_1 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 \\
6N_2 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 6 \cdot n_{\mathrm{vocab}} \cdot d_{\mathrm{model}} \\
M &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 12 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}} \cdot l_{\mathrm{seq}}
\end{aligned}
$$

![Table3 model scale](../../04-model-generations/figures/v1/scaling-law/deepseek-table3-model-scale.png)

Define $M$ as the estimated training FLOPs per token under the convention used for the run. The total budget is then

$$
\boxed{C = M \cdot D}
$$

An IsoFLOP curve fixes $C$. Increasing $M$ forces $D$ down. The minimum gives an allocation under the chosen cost model. Substituting parameter count directly into a fit calibrated in FLOPs per token changes its units and its predictions.

## Related notes

- [Mechanism questions](README.md)
- [DeepSeek LLM (V1)](../../04-model-generations/00-v1.md)

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
