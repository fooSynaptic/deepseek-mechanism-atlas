# HiSparse 怎样管理活跃的键值记录？

> [← 图谱首页](../00-introduction/02-guide.md)

压缩稀疏注意力（CSA）把一百万个词元压成 25 万条记录。每次查询只读其中一小部分，HiSparse 就能把暂时用不到的记录放在主机内存里。重度压缩注意力（HCA）的序列短得多，每次都会读完。

![128 个历史词元的两种存法](../01-overview/figures/v4/v4-hetero-kv.svg)

## 走过一步解码

1. 索引器先给候选块打分。扫描需要的信息应放在随时可读的位置。
2. 在加速器的活跃池里查找入选的 CSA 记录。命中的当场用，缺少的从主机取回。
3. 等记录齐了再计算注意力。保留下一步可能用到的记录，也要给新记录腾出空间。

能这样移动的是暂时不用的压缩记录。滑动窗口和还未填满的尾部块各有自己的更新规则。

## 容量增大意味着什么？

部署说明里提到，相同显存预算能容纳约三倍的键值（KV）状态。用户会更快收到回答吗？如果相邻查询很少复用同一块，GPU 可能把大量时间花在等传输上。除了容量，还要看命中率、传输字节数、批次占用和生成每个词元的时间。

DeepSeek-V3.2 的 ESS 思路相近，但它一次搬一条多头潜在注意力（MLA）向量。用到 DeepSeek-V4 上，还需要双池分配器，并能把选中的位置对应到压缩块。

## 参考资料

- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
