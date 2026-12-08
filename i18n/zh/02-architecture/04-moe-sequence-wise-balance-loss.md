# 序列级负载均衡损失

> [← 图谱首页](../00-introduction/02-guide.md)

两位专家都分到了十个词元。一位每次都刚好过线，另一位每次都遥遥领先。它们对均衡损失的贡献一样吗？DeepSeek-V3 同时考虑实际入选次数和路由器的偏好强度，这十次入选的分量可能大不相同。

![如何避免单条序列过度集中在少数专家上？](figures/moe-bal-loss-pipeline.svg)

$$
\mathcal{L}_{\mathrm{Bal}} = \alpha \sum_{i=1}^{N_r} f_i \, P_i \qquad \text{（式 17）}
$$

## 先数实际入选次数

序列有 $T$ 个词元、$N_r$ 位路由专家，每个词元选 $K_r$ 位。只要入选就记一次，无论领先多少。

$$
f_i = \frac{N_r}{K_r T} \sum_{t=1}^{T} \mathbf{1}\!\left( \text{专家 } i \text{ 在词元 } t \text{ 的得分排进前 }K_r \right)
$$

$$
\text{raw}_i = \frac{\mathrm{count}_i}{K_r T}, \qquad f_i = N_r \cdot \text{raw}_i
$$

归一化之后，负载完全均匀时每位专家的 $f_i$ 都是 1，所有专家加起来是 $N_r$。选人时用到了负载偏置，所以实际名单可能和原始分数排名不同。

## 再看偏好有多强

$$
s_{i,t} = \mathrm{Sigmoid}(\mathbf{u}_t^\top \mathbf{e}_i) \in (0, 1) \qquad \text{（式 15）}
$$

$$
s'_{i,t} = \frac{s_{i,t}}{\displaystyle\sum_{j=1}^{N_r} s_{j,t}}
$$

$$
P_i = \frac{1}{T} \sum_{t=1}^{T} s'_{i,t}
$$

每个词元先在全部专家上归一化，再沿序列求平均，所有 $P_i$ 之和为 1。前面的入选计数来自离散选择，梯度则可以沿这里的连续分数传播。

## 四个词元和四位专家

每个词元选两位。假设 A、B、C、D 分别入选 3、2、2、1 次，归一化负载就是 1.5、1、1、0.5。第一个词元给出的亲和分数依次是 0.90、0.70、0.40、0.30。

$$
s'_{0,1} = \frac{0.90}{2.30} \approx 0.391,\quad
s'_{1,1} \approx 0.304,\quad
s'_{2,1} \approx 0.174,\quad
s'_{3,1} \approx 0.130
$$

四个词元的平均偏好约为 0.355、0.246、0.247、0.153。专家 A 给总和贡献了约 0.532，D 只贡献 0.076。逐项四舍五入会给总和带来少许误差。

$$
\sum_i f_i P_i \approx 1.10
$$

如果负载完全均匀，和就等于 1。系数 $\alpha$ 决定均衡项在语言建模和多词元预测之外占多大分量。

$$
\mathcal{L} = \mathcal{L}_{\mathrm{main}} + \lambda_{\mathrm{MTP}}\mathcal{L}_{\mathrm{MTP}} + \alpha \sum_{i} f_i P_i + \cdots
$$

## 参考资料

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)
