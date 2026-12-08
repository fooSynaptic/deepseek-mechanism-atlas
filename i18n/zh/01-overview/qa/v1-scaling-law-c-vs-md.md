# 为什么缩放曲线用每个词元的浮点运算次数？

> [← 图谱首页](../../00-introduction/02-guide.md)

假设训练预算为 $C$，数据里有 $D$ 个词元。估算稠密 Transformer 的训练量时，常按每个参数、每个词元约 6 次浮点运算来算。前向矩阵乘法大约需要一次乘法和一次加法，反向还要分别计算输入和权重的梯度，大约再用 4 次。模型有 $N$ 个参数时就得到

$$
C \approx 6ND
$$

用 DeepSeek LLM 报告表 3 的第一行试一试。这个模型有 8 层，宽度为 512，词表大小为 102,400，序列长 4,096。下面三种算法分别用到了哪些数字？

$$
\begin{aligned}
6N_1 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 \\
6N_2 &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 6 \cdot n_{\mathrm{vocab}} \cdot d_{\mathrm{model}} \\
M &= 72 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}}^2 + 12 \cdot n_{\mathrm{layer}} \cdot d_{\mathrm{model}} \cdot l_{\mathrm{seq}}
\end{aligned}
$$

先算主干权重。把层数和宽度代入 $6N_1 = 72 \times 8 \times 512^2$，每个词元约需 **1.51 亿次**浮点运算。若加上词表矩阵，还要多算 $6 \times 102{,}400 \times 512$ 次，$6N_2$ 就到了约 **4.66 亿次**。

DeepSeek 拟合曲线时也从第一行出发，但去掉了词表项，改为计入跨位置的注意力打分和加权求和。多出来的 $12 \times 8 \times 512 \times 4{,}096$ 约为 **2.01 亿次**，所以 $M$ 约为每词元 **3.52 亿次**浮点运算。

![三种计算量估算方法的差异](../../04-model-generations/figures/v1/scaling-law/deepseek-table3-model-scale.png)

表格最后两列把两种简算法的结果分别除以 $M$。第一行的 **0.43** 和 **1.32** 意味着，一种只算出了论文估计值的 43%，另一种则高出 32%。这些比值比较的是公式估算结果，不能直接当成 GPU 耗时。

要得到整次训练的预算，把单个词元的开销乘以训练词元总数即可。

$$
\boxed{C = M \cdot D}
$$

等算力曲线上每个点的 $C$ 都相同。单个词元的成本 $M$ 翻倍，能读的词元数 $D$ 就减半。最低点给出这种口径下效果最好的分配方案。拟合公式要的是每词元的浮点运算次数，直接把参数个数代进去，单位就错了。

## 参考资料

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
