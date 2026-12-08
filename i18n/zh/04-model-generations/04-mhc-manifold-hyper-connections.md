# 流形约束超连接

> [← 图谱首页](../00-introduction/02-guide.md)

把很多层超连接叠起来，残差路径本身就是一串矩阵的乘积。流形约束超连接（Manifold-Constrained Hyper-Connections，mHC）论文报告，某个不加约束的配置把信号放大到了约 3,000 倍。DeepSeek-V4 约束了残差混合矩阵，既保留多条流，也让直连路径更稳定。

![每一行、每一列的和都等于 1](figures/mhc/mhc-doubly-stochastic-matrix.svg)

## 约束能保证什么？

$$
H_{ij} \ge 0 \quad \forall i,j; \qquad
\sum_{j=1}^{n} H_{ij} = 1 \;\; \forall i; \qquad
\sum_{i=1}^{n} H_{ij} = 1 \;\; \forall j
$$

沿一行读，可以看出某个目的地按什么比例混合各条输入流。沿一列读，则能看到同一条输入分给了哪些输出。元素非负、每行每列之和均为 1 的矩阵叫双随机矩阵。所有这样的矩阵组成伯克霍夫多面体。

$$
\mathcal{B}_n = \mathrm{conv}\,\{\, P_\pi \mid \pi \in S_n \,\}
$$

$$
(X')_i = \sum_{j=1}^{n} H_{ij} X_j, \qquad H_{ij} \ge 0,\; \sum_j H_{ij} = 1
$$

每个输出都是输入的加权平均，所以这条传递路径上的输出范数不会超过最大的输入范数。列和约束还防止所有输出一齐照搬同一条输入。两条流可以完全互换，多层双随机矩阵相乘也仍然满足这组约束。

$$
\|(X')_i\| \le \sum_j H_{ij} \|X_j\| \le \max_j \|X_j\|
$$

## 从原始分数到混合矩阵

先把无约束的分数变成正数，再交替归一化各行和各列。有限轮 Sinkhorn–Knopp 迭代只能逼近目标。最后一次归一化可能又改变另一边的和，所以两边的误差都要查。

$$
K \leftarrow \mathrm{diag}(r)^{-1} K \mathrm{diag}(c)^{-1}
$$

$$
\mathrm{out}_j = \mathrm{post\_mix}_j \cdot x + \sum_i \mathrm{comb\_mix}_{ij} \cdot \mathrm{residual}_i
$$

约束作用在残差直接传递的路径上，注意力和前馈分支仍可加入新信息。论文中，扩展倍数为 4 且经过系统优化时，训练开销约增加 6.7%。改变扩展倍数、归一化轮数或内核实现都会影响这个数字。

## 参考资料

- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
