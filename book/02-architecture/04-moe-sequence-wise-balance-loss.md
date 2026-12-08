# The sequence-level balance loss

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An expert can receive many assignments because it barely wins a series of close contests. Another can receive the same number with much stronger router scores. The V3 sequence loss combines the assignment count with the router's continuous preference.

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

## Related notes

- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [Balancing expert load with a routing bias](03-aux-loss-free-moe-routing.md)
- [DeepSeekMoE](05-deepseek-moe.md)
- [Hash routing and FP4 experts](../04-model-generations/06-hash-moe-fp4.md)
- [Why hash routing is concentrated in early layers](qa/hash-moe-shallow-vs-deep.md)
- [Is the expert centroid a gate weight?](qa/moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](qa/moe-expert-parallel-ep.md)
- [FP8 scaling and accumulation in V3](06-v3-fp8-dynamic-quantization.md)
- [DeepSeek-V3](01-v3.md)

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)