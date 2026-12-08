# DeepSeekMoE

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Suppose a token can spend the compute of two conventional experts. Dividing each expert into smaller feed-forward networks lets the router construct many more combinations at a similar arithmetic cost. A second design choice gives frequently shared transformations a dedicated path.

![MoE fig2 illustration](figures/v2/deepseek-moe-fig2-illustration.png)

## Shared and routed outputs

Let $u_t$ be the input to the feed-forward sublayer. Its residual receives the outputs of all $N_s$ shared experts and a weighted subset of the $N_r$ routed experts.

$$
h_t' = u_t + \sum_{i=1}^{N_s} \mathrm{FFN}_i^{(s)}(u_t) + \sum_{i=1}^{N_r} g_{i,t}\,\mathrm{FFN}_i^{(r)}(u_t)
$$

$$
g_{i,t} = \begin{cases}
s_{i,t}, & s_{i,t} \in \mathrm{TopK}\big(\{s_{j,t}\}_{j=1}^{N_r},\, K_r\big) \\
0, & \text{otherwise}
\end{cases}, \quad s_{i,t} = \mathrm{Softmax}_i(u_t^\top e_i)
$$

Only the winning routed experts perform their feed-forward work. The shared experts always run. This gives them an incentive to absorb common structure instead of asking several specialized experts to learn the same transformation.

## An example across releases

V2 uses 160 routed experts and two shared experts per MoE layer. Each token activates six routed experts. V3 increases the pool to 256, activates eight and retains a shared expert. V3 also changes the router's affinity and balancing rules. The selected set and the weights applied to the selected outputs deserve separate inspection.

## Where the tokens travel

An unrestricted top-k can send a token to many devices. V2 limits the number of destination devices and then selects experts within the eligible groups. The reported quality approached unrestricted routing once the device allowance reached three in that experiment. The effect on a serving system depends on placement, network topology and token volume.

## Related notes

- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [From dense V1 to sparse V3](../01-overview/04-deepseek-v1-to-v3-lineage.md)
- [Balancing expert load with a routing bias](03-aux-loss-free-moe-routing.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [Hash routing and FP4 experts](../04-model-generations/06-hash-moe-fp4.md)
- [The sequence-level balance loss](04-moe-sequence-wise-balance-loss.md)
- [Is the expert centroid a gate weight?](qa/moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](qa/moe-expert-parallel-ep.md)
- [Fine-grained expert segmentation](qa/moe-fine-grained-segmentation.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3](01-v3.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)