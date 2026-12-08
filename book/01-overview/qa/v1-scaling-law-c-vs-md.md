# Why the scaling plots use FLOPs per token

> [← Atlas contents](../../00-introduction/02-guide.md)

The familiar estimate for dense transformer training multiplies parameter count $N$ by the number of tokens $D$ and a factor for forward and backward matrix products.

$$
C \approx 6ND
$$

That shortcut is useful when parameter-dependent products dominate. Sequence-dependent attention work, vocabulary projections and the convention for counting embeddings can shift the estimate. The DeepSeek LLM report compares several conventions on the same models.

$$
\begin{aligned}
6N_1 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 \\
6N_2 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 6 \cdot n_{\mathrm{vocab}} \cdot d_{\mathrm{model}} \\
M &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 12 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}} \cdot l_{\mathrm{seq}}
\end{aligned}
$$

![Three measures of model cost](../../04-model-generations/figures/v1/scaling-law/deepseek-table3-model-scale.png)

Define $M$ as the estimated training FLOPs per token under the convention used for the run. The total budget is then

$$
\boxed{C = M \cdot D}
$$

On an IsoFLOP curve, you get the same total budget $C$ at every point. Spend twice as much on each token ($M$) and you can afford only half as many tokens ($D$). The minimum tells you which split worked best under that accounting convention. If a fit expects FLOPs per token, putting a parameter count into it will give you the wrong prediction.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)