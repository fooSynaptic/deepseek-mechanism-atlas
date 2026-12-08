# Muon 怎样更新矩阵？

> [← 图谱首页](../00-introduction/02-guide.md)

许多优化器拿到梯度的一小片就能更新了，Muon 为什么得看到整张矩阵？它先用动量确定方向，再通过近似极分解重塑奇异值。第二步要用到跨行、跨列的信息。

![哪些参数由 Muon 更新？](figures/v4/muon-optimizer.svg)

## 一次更新怎么走？

$$
G_t=\nabla_W\mathcal{L}_t,\quad
M_t=\mu M_{t-1}+G_t,\quad
O'_t=\mathrm{HybridNewtonSchulz}(\mu M_t+G_t),\quad
O_t=O'_t\cdot\sqrt{\max(n,m)}\cdot\gamma,\quad
W_t=W_{t-1}(1-\eta\lambda)-\eta O_t
$$

这里采用 DeepSeek-V4 的配置，动量系数为 0.95。迭代作用在动量修正过的梯度上，更新幅度再按矩阵形状和 $\gamma=0.18$ 调整，权重衰减为 0.1。交给 AdamW 的参数单独更新，使用 $\beta_1=0.9$、$\beta_2=0.95$ 和 $\varepsilon=10^{-20}$。

## 混合 Newton–Schulz 迭代

$$
M_k=aM_{k-1}+b(M_{k-1}M_{k-1}^\top)M_{k-1}+c(M_{k-1}M_{k-1}^\top)^2M_{k-1}
$$

迭代前先归一化输入，选择能得到较小 Gram 矩阵的乘法方向。前几步用多项式把奇异值推向 1，最后两步用系数 $(2,-1.5,0.5)$ 细调。做有限次迭代得到的是正交化方向的近似值。

## 怎么切分到多台设备？

把完整矩阵分给各个进程，再按工作量分桶，为归约分散操作（reduce-scatter）补齐长度。报告中的实现把填充比例控制在 10% 以内。和 AdamW 比较实际耗时时，重排矩阵和填充的成本都得算进去。

## 参考资料

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [arXiv 2502.16982](https://arxiv.org/abs/2502.16982)
