# DeepSeek-V4 的磁盘前缀缓存

> [← 图谱首页](../00-introduction/02-guide.md)

两个人读同一份百万词元的文档，最后问了不同的问题。服务器可以复用第一份请求已经压好的块。难点在于，两份提示从某个位置开始分叉时，怎样把那个位置附近的精确窗口找回来？

DeepSeek-V4 有两种块大小。压缩稀疏注意力（CSA）每 4 个词元写一条，重度压缩注意力（HCA）每 128 个词元写一条。

![128 个历史词元的两种存法](../01-overview/figures/v4/v4-hetero-kv.svg)

## 哪些内容值得存到磁盘？

CSA 和 HCA 记录一旦完成就不再改动，而且体积小。压缩比为 128∶1 时，一百万个词元在一个 HCA 层只需约八千条记录。没填满的尾部还会变化，位置和重建所需的信息应由请求保存。

这里讨论的配置中，精确局部状态可能占用约为压缩表示八倍的空间。如果每个可能的边界都保存一份，光写窗口就可能占掉大部分存储流量。

## 三种窗口保存策略

**完整保存（Full）** 把恢复所需的全部滑动窗口状态都写下来，命中后立即继续。方便的代价是每个边界读写的字节最多。

**定期快照** 每隔 $K$ 个词元存一份。命中时取最近可用的快照，重算中间差的那一段。$K$ 越大，写得越少，恢复时算得越多。

**只存压缩历史（Zero）** 需要时再重建局部窗口。128 个词元的窗口经过 61 层，大致是 $128\times61=7{,}808$ 次词元与层的组合计算。同一批 128 个词元要在多层重复处理。

一段前缀很长又经常复用时，要比较少读磁盘省下的时间和重算花掉的时间。别漏掉排队延迟，也别假设写下去的每段前缀都会被再次用到。

## 参考资料

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem#prefix-caching-becomes-a-storage-policy)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
