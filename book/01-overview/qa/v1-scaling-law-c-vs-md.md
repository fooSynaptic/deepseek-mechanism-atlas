# Why the scaling plots use FLOPs per token

> [← Atlas contents](../../00-introduction/02-guide.md)

Start with a training budget $C$ and a dataset of $D$ tokens. For a dense transformer, a common shortcut is to budget about six floating-point operations per weight per token. A matrix multiply takes roughly two operations per weight in the forward pass, then about four more to compute gradients for the inputs and weights. For $N$ parameters, that gives

$$
C \approx 6ND
$$

Now try that shortcut on the first row of Table 3 in the DeepSeek LLM report. The model has 8 layers, a width of 512 and a vocabulary of 102,400. It processes sequences of 4,096 tokens. Which of those numbers affect the cost estimate?

$$
\begin{aligned}
6N_1 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 \\
6N_2 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 6 \cdot n_{\mathrm{vocab}} \cdot d_{\mathrm{model}} \\
M &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 12 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}} \cdot l_{\mathrm{seq}}
\end{aligned}
$$

Start with the transformer weights. Plugging in the layer count and width gives $6N_1 = 72 \times 8 \times 512^2$, or about **151 million FLOPs per token**. Counting the vocabulary matrix adds $6 \times 102{,}400 \times 512$, bringing $6N_2$ to about **466 million**.

For the scaling curves, DeepSeek takes a different route from that same starting point. It leaves out the vocabulary matrix and counts the attention scores and weighted sums across positions. That adds $12 \times 8 \times 512 \times 4{,}096$, or about **201 million** operations per token. The resulting estimate is $M \approx 352$ million FLOPs per token.

![The first row gives the ratios of both parameter-based estimates to the paper’s measure of training work.](../../04-model-generations/figures/v1/scaling-law/deepseek-table3-model-scale.png)

The last two columns divide the shortcuts by $M$. The first row reads **0.43** and **1.32**, so one shortcut gives only 43% of the paper’s estimate while the other overshoots it by 32%. These are comparisons between formulas. They don’t measure GPU time.

To turn the per-token estimate into a budget for the whole run, multiply by the number of training tokens.

$$
\boxed{C = M \cdot D}
$$

On an IsoFLOP curve, you get the same total budget $C$ at every point. Spend twice as much on each token ($M$) and you can afford only half as many tokens ($D$). The minimum tells you which split worked best under that accounting convention. If a fit expects FLOPs per token, putting a parameter count into it will give you the wrong prediction.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)