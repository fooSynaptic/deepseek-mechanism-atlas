# The sequence-level balance loss

> [← Atlas contents](../00-introduction/02-guide.md)

Two experts each win ten tokens. One barely makes the cut every time, while the other wins by a wide margin. Should they contribute equally to the balancing loss? DeepSeek-V3 uses both the number of assignments and the strength of the router’s preference, so those ten wins can carry very different weights.

![MoE bal loss pipeline](figures/moe-bal-loss-pipeline.svg)

$$
\mathcal{L}_{\mathrm{Bal}} = \alpha \sum_{i=1}^{N_r} f_i \, P_i \qquad \text{（Eq. 17）}
$$

## Count the hard choices

There are $T$ tokens, $N_r$ routed experts and $K_r$ selections per token. Count a win once, irrespective of the winning score.

$$
f_i = \frac{N_r}{K_r T} \sum_{t=1}^{T} \mathbf{1}\!\left( \text{expert } i \text{ for token } t \text{ is among the top-}K_r \right)
$$

$$
\text{raw}_i = \frac{\mathrm{count}_i}{K_r T}, \qquad f_i = N_r \cdot \text{raw}_i
$$

The normalizing factor makes a uniformly loaded expert's $f_i$ equal to one. The sum across experts is $N_r$. The selection uses the load bias, so the observed counts can differ from the ranking of the raw scores.

## Measure the soft preference

$$
s_{i,t} = \mathrm{Sigmoid}(\mathbf{u}_t^\top \mathbf{e}_i) \in (0, 1) \qquad \text{（Eq. 15）}
$$

$$
s'_{i,t} = \frac{s_{i,t}}{\displaystyle\sum_{j=1}^{N_r} s_{j,t}}
$$

$$
P_i = \frac{1}{T} \sum_{t=1}^{T} s'_{i,t}
$$

Normalize across the full expert pool at each token before averaging across the sequence. The resulting $P_i$ sum to one. Gradients can flow through these continuous affinities even though the assignment counts come from a discrete top-k.

## Four tokens and four experts

Take two selections per token. Suppose A, B, C and D receive 3, 2, 2 and 1 assignments. Their normalized loads are 1.5, 1, 1 and 0.5. For the first token, the affinities are 0.90, 0.70, 0.40 and 0.30.

$$
s'_{0,1} = \frac{0.90}{2.30} \approx 0.391,\quad
s'_{1,1} \approx 0.304,\quad
s'_{2,1} \approx 0.174,\quad
s'_{3,1} \approx 0.130
$$

Across the four tokens the mean preferences are approximately 0.355, 0.246, 0.247 and 0.153. Expert A contributes about 0.532 to the sum, D only 0.076. The small discrepancy in the rounded totals comes from rounding each score independently.

$$
\sum_i f_i P_i \approx 1.10
$$

At uniform load the sum would be one. The coefficient $\alpha$ controls how much the imbalance competes with language modeling and multi-token prediction.

$$
\mathcal{L} = \mathcal{L}_{\mathrm{main}} + \lambda_{\mathrm{MTP}}\mathcal{L}_{\mathrm{MTP}} + \alpha \sum_{i} f_i P_i + \cdots
$$

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)