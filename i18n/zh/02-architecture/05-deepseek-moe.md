# DeepSeekMoE 混合专家

> [← 图谱首页](../00-introduction/02-guide.md)

假设每个词元只够运行两个常规专家。把专家拆成更窄的前馈网络，路由器就能在差不多的计算预算内组合出更多搭配。至于经常重复的变换，可以留给专门的共享路径。

![DeepSeekMoE 怎样拆分和共享专家？](figures/v2/deepseek-moe-fig2-illustration.png)

## 共享专家和路由专家怎样合并？

设 $u_t$ 是前馈子层的输入。残差路径会加上全部 $N_s$ 个共享专家的输出，以及从 $N_r$ 个路由专家中选出的那部分输出的加权和。

$$
h_t' = u_t + \sum_{i=1}^{N_s} \mathrm{FFN}_i^{(s)}(u_t) + \sum_{i=1}^{N_r} g_{i,t}\,\mathrm{FFN}_i^{(r)}(u_t)
$$

$$
g_{i,t} = \begin{cases}
s_{i,t}, & s_{i,t} \in \mathrm{TopK}\big(\{s_{j,t}\}_{j=1}^{N_r},\, K_r\big) \\
0, & \text{其他情况}
\end{cases}, \quad s_{i,t} = \mathrm{Softmax}_i(u_t^\top e_i)
$$

每个词元都经过共享专家，通用变换就有机会在这里学会，不必让多个专门专家各学一次。路由专家里则只有入选的那几个执行前馈计算。

## 对比两代模型

在 DeepSeek-V2 的每个混合专家（MoE）层里，一个词元经过两个共享专家和从 160 个路由专家中挑出的 6 个。DeepSeek-V3 改成一个共享专家加 256 选 8。路由均衡规则也变了，比较时要分别看谁入选，以及入选后得到多少权重。

## 词元要去哪些设备？

[逐帧看词元怎样走完两次 AllToAll](qa/moe-expert-parallel-ep.md)。图中有四台设备，可以挑一个词元跟着它去找专家，再看结果怎样回到原位。

直接取分数最高的 k 个专家，可能要把一个词元发到很多设备。DeepSeek-V2 先限制可用的设备数，再从合适的组里挑专家。论文实验中，允许访问 3 台设备时效果就接近无限制路由。实际服务能省多少时间，还取决于专家放在哪儿、网络如何连接和一次发多少词元。

## 参考资料

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)
