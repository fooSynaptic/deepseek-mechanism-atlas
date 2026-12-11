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

The shared experts see every token, so they can learn transformations that many specialists would otherwise have to learn separately. Among the routed experts, only those the router picks actually run.

## An example across releases

In DeepSeek-V2, each token goes through two shared experts and six of the 160 routed experts per mixture-of-experts (MoE) layer. DeepSeek-V3 changes the split to one shared expert and eight of 256 routed experts. It also changes how the router balances load, so it’s worth checking both which experts win and how much weight each winner receives.

## Where the tokens travel

[Follow a token through two AllToAll exchanges](qa/moe-expert-parallel-ep.md). Step through a four-device example and change which token you track.

An unrestricted top-k can send a token to many devices. DeepSeek-V2 limits the number of destination devices and then selects experts within the eligible groups. The reported quality approached unrestricted routing once the device allowance reached three in that experiment. The effect on a serving system depends on placement, network topology and token volume.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)