# DeepSeekMoE

> [← Atlas contents](../00-introduction/02-guide.md)

Suppose a token can spend the compute of two conventional experts. Dividing each expert into smaller feed-forward networks lets the router construct many more combinations at a similar arithmetic cost. A second design choice gives frequently shared transformations a dedicated path.

![Shared and routed experts](figures/v2/deepseek-moe-fig2-illustration.png)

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

DeepSeek-V2 uses 160 routed experts and two shared experts per MoE layer. Each token activates six routed experts. DeepSeek-V3 increases the pool to 256, activates eight and retains a shared expert. It also changes the router's affinity and balancing rules. The selected set and the weights applied to the selected outputs deserve separate inspection.

## Where the tokens travel

An unrestricted top-k can send a token to many devices. DeepSeek-V2 limits the number of destination devices and then selects experts within the eligible groups. The reported quality approached unrestricted routing once the device allowance reached three in that experiment. The effect on a serving system depends on placement, network topology and token volume.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)