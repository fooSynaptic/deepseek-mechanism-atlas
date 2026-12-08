# 多词元预测怎样接入中间词元？

> [← 图谱首页](../../00-introduction/02-guide.md)

主模型刚读到位置 $t$，现在想预测 $t+2$。中间的 $t+1$ 从哪里来？多词元预测（MTP）的每一级都会把上一步的隐藏状态和这个中间词元的嵌入合起来。

![预测块怎样融合两路输入？](../figures/mtp-fusion-scheme.svg)

## 再往前预测一级

先分别归一化前一级隐藏状态和中间词元嵌入，拼接后再投影回隐藏层宽度，交给一个 Transformer 块处理。

$$
h_t^{\prime(k)} = M_k\bigl[\,\mathrm{RMSNorm}(h_t^{(k-1)})\ ;\ \mathrm{RMSNorm}(\mathrm{Emb}(x_{t+k}))\,\bigr]
$$

$$
h_t^{(k)} = \mathrm{TRM}_k(h_t^{\prime(k)}), \qquad
P(x_{t+k+1}\mid x_{1:t}) = \mathrm{softmax}\bigl(\mathrm{OutHead}(h_t^{(k)})\bigr)
$$

共享输出头读取新状态。训练时，每个深度都贡献一项预测未来词元的损失。

$$
\mathcal{L}_{\mathrm{total}} = \mathcal{L}_{\mathrm{main}} + \sum_{k=1}^{M} \lambda_k \mathcal{L}_{\mathrm{MTP}}^{(k)}
$$

![上一步的候选怎样送入下一步？](../figures/mtp-draft-chain-depth.svg)

## 训练和生成时的输入有何不同？

训练时直接从目标序列取中间词元。生成草稿时，得先把上一级的候选转成嵌入。所以即使主干只运行了一次，越靠后的猜测也要经过越长的一串小模块。

![同一个模块，下一词元从哪里来？](../figures/mtp-speculative.svg)

目标模型一起验证这些候选。若前面某个词元被拒绝，依赖它的后续草稿都得丢掉。值得多写几步，取决于起草成本和每个位置能保留到最后的概率。

## 参考资料

- [arXiv 2412.19437](https://arxiv.org/pdf/2412.19437)
