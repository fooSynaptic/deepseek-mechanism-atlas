# 主机最早什么时候能预取？

> [← 图谱首页](../../../../../00-introduction/02-guide.md)

解码时，刚采样出的词元会补齐几个长度不同的后缀。显卡开始下一轮前向计算时，主机就可以规范化编号、计算哈希并把读取请求放进队列。至于门控，仍要等对应层的隐藏状态到达。

![查表能赶在记忆层开始之前完成吗？](../diagrams/engram-02c-cxl-cache-access.svg)

先数一数，在第一次用到记忆之前能跑完几层。如果从第 1 层开始编号，第 k 层首次用到记忆，预取窗口可以这样估算。

$$
\text{window} = \sum_{i=1}^{k-1} t_{\mathrm{exec}}^{\mathrm{GPU}}(i)
$$

如果执行记录从 0 开始编号，先数清前面实际执行过的操作，再对照时间戳。

$$
h^{(0)} \xrightarrow{\text{层 0}} h^{(1)} \xrightarrow{\text{层 1}} h^{(2)} \xrightarrow{\text{Engram@2 + Attn + MoE}} \cdots
$$

![同一个短语怎样选中多行记忆？](../diagrams/engram-01d-multi-head-hash.svg)

显卡抵达记忆层的时刻就是截止时间。提前到的行可以先放在缓冲区，迟到一行却会让整层等待。因此要看最后一行何时传完，中转和同步也要算进去。
