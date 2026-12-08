# 压缩稀疏注意力与重度压缩注意力

> [← 图谱首页](../00-introduction/02-guide.md)

缓存里的一条记录代表多长的文本？多头潜在注意力（MLA）给每个位置的键值降维，DeepSeek-V3.2 的稀疏注意力（DSA）仍能按单个位置挑选。DeepSeek-V4 把相邻词元压成一条记录，既改变了注意力的工作量，也改变了服务器每次搬运的数据代表多少历史。

## 同一段历史的两种粒度

**压缩稀疏注意力（Compressed Sparse Attention，CSA）** 每 4 个连续词元存一条。可学习的索引器给这些记录排序，只把前 k 名送给注意力。一百万个词元在筛选前约有 25 万条候选。

**重度压缩注意力（Heavily Compressed Attention，HCA）** 每 128 个词元存一条。同样的前缀约有 7,813 条记录，可以把压缩序列全部读完。这里说的稠密读取，指的是覆盖了全部压缩记录。

![在哪一步压缩？](figures/csa-hca-evolution-chain.svg)

光标上面两行刚定义的变量，你会希望模型记住准确拼写。更早的一个章节也许只保留大意就够。两条路径都会为此保留精确的局部滑动窗口。压缩比告诉你多少旧位置共用一条记录，整个请求加速多少仍要实测。

![128 个历史词元的两种存法](../01-overview/figures/v4/v4-hetero-kv.svg)

## 一个块何时才算完成？

请求随时可能停在一个块的中间。没填满的部分跟着请求保存，凑足词元再压缩，写入可共享缓存。两种压缩流要在共同的边界上对齐，局部窗口却是每一步都要移动，两者需要不同的管理方式。

## 参考资料

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [collections / deepseek-ai](https://huggingface.co/collections/deepseek-ai/deepseek-v4)
