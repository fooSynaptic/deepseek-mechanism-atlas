# DeepSeek-V4 的键值缓存布局

> [← 图谱首页](../00-introduction/02-guide.md)

两个请求先读同一个文件，末尾分别问了不同的问题。哪些键值（KV）缓存能共享？已经压成块的内容不会再变，但每个新词元都会推进局部窗口，也会续写尚未填满的块。把这些会变的状态单独放，就能让两个请求共用文件的历史记录。

两种层写完一个块的速度不同。128 个词元里，压缩稀疏注意力（CSA）写出 32 条记录，重度压缩注意力（HCA）只写 1 条。

![128 个历史词元的两种存法](../01-overview/figures/v4/v4-hetero-kv.svg)

## 常规 KV 缓存

已经完成的 CSA 和 HCA 记录进入常规池。每到 128 个词元的边界，两种层恰好都写完了一个块。用这个边界分配，管理器就能按同一段文本追踪各层的所有权和引用次数。

索引器还要靠小巧的键来挑选 CSA 位置。筛选用的键和主注意力读取的内容有不同的访问规律。估算常驻内存时两份都要算。

## 状态缓存

每个请求有自己的局部窗口和未完成块，也就是尾部。两个问题一旦分叉，尾部就可能不同。窗口每前进一步就淘汰一个旧位置，尾部则要等压缩器写出完整记录才会清空。

## 从数据布局到服务策略

DeepSeek-V3 和 DeepSeek-V3.1 用一条多头潜在注意力（MLA）向量流就够了。DeepSeek-V3.2 另存可遍历的索引键，避免逐条读取大向量。到了 DeepSeek-V4，还得考虑两种块大小和每一步都在变化的状态。

弄清缓存里有什么，才能决定放到哪里。HiSparse 负责管理暂时用不到的四词元记录。磁盘前缀缓存则决定请求之间哪些状态值得留下，哪些用到时再算。

## 参考资料

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
