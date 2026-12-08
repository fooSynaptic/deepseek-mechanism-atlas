# 查到记忆以后，为什么还要过一道门？

> [← 图谱首页](../../../../../00-introduction/02-guide.md)

两段话都以 “the bank” 结尾，一段讲河岸，另一段讲贷款。前五步只能看见短短的后缀，两次就可能查到同一行。即使后缀不同，也可能碰巧落入同一个哈希桶。

$$
e_t = \Big\Vert_{n,k} E_{n,k}[\varphi_{n,k}(g_{t,n})]
$$

![同一条记忆怎样适应不同上下文？](../diagrams/engram-01c-forward-dataflow.svg)

隐藏状态已经看过更长的上文。门控把它和记忆投影得到的键做比较，再用 sigmoid 的输出缩放取回的值，最后才交给局部卷积。

$$
\alpha_t = \sigma\left(\frac{\mathrm{RMSNorm}(h_t)^{\top} \mathrm{RMSNorm}(k_t)}{\sqrt{d}}\right), \quad \tilde{v}_t = \alpha_t \cdot v_t
$$

这样就能把两件事分开做。地址可以提前算好，至于该用多少记忆，等隐藏状态到了再决定。

$$
\alpha_t = f\bigl(h_t,\; k_t(e_t(g_{t,\cdot}))\bigr)
$$

去掉门控，无关的记忆和碰撞带来的错误内容也会原样写入。做消融时，可以把高频、低频和刻意构造的歧义后缀分开，同时观察任务损失和门值。
