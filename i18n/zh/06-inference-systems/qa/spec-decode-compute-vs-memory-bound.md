# 推测解码受限于访存还是计算？

> [← 图谱首页](../../00-introduction/02-guide.md)

一次检查四个候选，算术量即使接近四倍，耗时也可能远低于四次独立解码。小批量时 GPU 常在等权重从高带宽内存（HBM）送到。一起验证几个位置，就能让同一块权重连续服务多行输入。

## 起草也有必须串行的部分

自回归草稿每产生一个词元，都要先把它转成嵌入才能继续。网络虽小，反复启动内核和读取内存仍会花时间。

$$
\hat{x}_{t+1} \to \text{草稿前向计算}_1 \to \hat{x}_{t+2} \to \text{草稿前向计算}_2 \to \cdots \to \hat{x}_{t+K}
$$

并行主干一次就能为整块生成特征。

$$
E = \{e_{t+1}, \ldots, e_{t+K}\} = \mathrm{DFlashBackbone}(h_t^p)
$$

但同一轮内，后面的位置看不到前面刚猜出来的内容。DSpark 在昂贵的并行计算之后增加一个小型串行模块来补上这条依赖。它的算术量和访存方式都和每步重跑整个草稿主干不同。

## 怎样估计划算的分界点？

$$
S_{\uparrow} = \frac{\bigl(\mathbb{E}[N_{\mathrm{acc}}] + 1\bigr)\,\tau_p}{K\,\tau_q + \tau_p}
$$

分子是目标模型独自生成预期通过的前缀、再多生成一个词元所需的时间。分母加总起草和验证的时间。批量已经很满时，要逐个块长实测验证耗时。目标模型越接近算力上限，把整块验证近似成普通一步就越不可靠。

## 参考资料

- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
