# 读酱紫君的 DSpark 解析

> [← 图谱首页](../00-introduction/02-guide.md)

## 加速从哪里来？

先假设每一步串行执行。一轮要付出 K 次起草和 1 次目标模型验证的时间，换来通过验证的前缀，再加上目标模型给出的一个词元。下面的估算假设整块验证和目标模型单步解码的耗时接近。

$$
S_{\uparrow} = \frac{\bigl(\mathbb{E}[N_{\mathrm{acc}}] + 1\bigr)\,\tau_p}{K\,\tau_q + \tau_p}
$$

## 主干并行准备，预测头逐个采样

DSpark 并行准备未来几个位置的特征，再让一个小型预测头根据刚刚采出的词元生成下一个候选。这样，必须串行执行的工作只占一小部分，相邻预测之间也保留了依赖关系。

$$
E = \{e_{t+1}, \ldots, e_{t+K}\} = \mathrm{DFlashBackbone}(h_t^p)
$$

$$
\tilde{e}_{t+i} = g_\theta\bigl(e_{t+i},\, \mathrm{Embed}(\hat{x}_{t+i-1})\bigr), \quad
\hat{q}_i = \mathrm{softmax}(W_{\mathrm{lm}}\tilde{e}_{t+i})
$$

![哪些预测可以一起算？](../06-inference-systems/figures/dspark-semi-ar-draft.svg)

## 一轮值得验证几个词元？

假设第三个候选被拒绝，第四个看起来再合适，也是在错误前提下生成的。如果批次有延迟上限，调度器可以把这个位置让给另一个请求，前提是它的草稿更有希望通过前几步。

$$
\max_{L_1,\ldots,L_B} \sum_{j=1}^{B}\sum_{i=1}^{L_j} \tilde{c}_{t+i}^{(j)}
\quad \text{s.t.}\quad
\mathrm{Latency}\bigl(\mathrm{BatchConfig}(L_1,\ldots,L_B)\bigr) \le \mathrm{SLA}
$$

![目标模型应该检查多长的草稿？](../06-inference-systems/figures/dspark-confidence-scheduler.svg)

主干如果已经算完整块草稿，缩短验证长度就省不了多少起草时间。哪怕只验证一个词元，起草和检查也各得做一次。测性能时，把这两段分开计时。

## 多词元预测（MTP）怎样利用中间词元？

预测模块把前一级隐藏状态和下一个词元的嵌入合在一起。训练时，这个词元来自参考序列。起草时，它来自上一步刚生成的候选。

$$
h_t^{\prime(k)} = M_k\bigl[\,\mathrm{RMSNorm}(h_t^{(k-1)})\ ;\ \mathrm{RMSNorm}(\mathrm{Emb}(x_{t+k}))\,\bigr], \quad
h_t^{(k)} = \mathrm{TRM}_k(h_t^{\prime(k)}), \quad
P(x_{t+k+1}) = \mathrm{softmax}\bigl(\mathrm{OutHead}(h_t^{(k)})\bigr)
$$

![预测块怎样融合两路输入？](../06-inference-systems/figures/mtp-fusion-scheme.svg)

![上一步的候选怎样送入下一步？](../06-inference-systems/figures/mtp-draft-chain-depth.svg)

联合训练时，每多预测一步，都会把该步的损失按权重加到总目标里。

$$
\mathcal{L}_{\mathrm{total}} = \mathcal{L}_{\mathrm{main}} + \sum_{k=1}^{M} \lambda_k \mathcal{L}_{\mathrm{MTP}}^{(k)}
$$

![同一个模块，下一词元从哪里来？](../06-inference-systems/figures/mtp-speculative.svg)

## 训练到底改变了哪个模型？

如果冻结目标模型、单独训练外部草稿模型，改变的只有候选分布。只要投机采样实现正确，最终输出就应当服从原来的目标分布。联合训练会同时更新主干和多词元预测头，连要复现的目标分布也可能随之改变。

![谁决定最终输出哪些词元？](figures/dspark-draft-target-parallel.svg)

## 参考资料

- [www.zhihu.com · GalAster](https://www.zhihu.com/people/GalAster)
- [www.zhihu.com · 2054537823915619954](https://www.zhihu.com/question/2054255700407055156/answer/2054537823915619954)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
