# DeepSeek-V4.1-Flash

> [← 图谱首页](../00-introduction/02-guide.md)

编程智能体读了几千个词元的测试输出，可能只为写一行命令。下一轮开始时，它得把多少日志重读一遍？跟着日志走过模型、显存和持久化存储，就能看清时间花在哪里。

DeepSeek-V4.1-Flash 读日志和写命令的开销不同。它共有 552B 参数，其中 196B 用于条件记忆。**每个输入词元约激活 8B 参数，每个生成词元约激活 16B**。上一代 DeepSeek-V4-Flash 是 284B 中激活 13B。两者都支持最长百万词元的上下文。

在 DeepSeek-V4 中，每个压缩稀疏注意力层（Compressed Sparse Attention，CSA）都会建立自己的全局缓存。DeepSeek-V4.1-Flash 将它扩展为 CSA2，允许层与层之间共享缓存记录，还可以沿用之前选中的位置。

![哪些层重建全局缓存？](figures/csa-vs-csa2.svg)

## 编码器为什么能替解码器准备键？

40 层 Transformer 中的前 20 层组成因果编码器，每个词元只能看见自己和之前的内容。各解码层都能从编码器最后一层的隐藏状态投影出全局键和值。这样，整份日志的全局状态只用跑完前半个网络就能备好。真正生成命令时仍要经过解码器。

局部滑动窗口注意力（Sliding Window Attention，SWA）需要每层自己的隐藏状态来生成局部键值。开始解码前，运行时得在前缀末尾恢复这部分状态。输入很长时，节省的工作量接近一半，但两种做法的成本都仍随输入长度增长。

![哪些层要处理整个前缀？](figures/ced-inference-process.svg)

## 读取压缩历史的三种方式

三种 CSA2 模式都要计算当前层的主查询和局部注意力。区别在于从上一层借用了哪些结果。

- **Full（完整计算）** 写入压缩后的主键值（KV），据此投影索引键，再为候选位置打分，选出新的一组前 k 名。
- **Reindex（重新索引）** 保留最近一个 Full 层的主 KV 和索引键，用新查询重新选位置。
- **Reuse（复用）** 连入选位置也沿用。当前层仍会用自己的主查询计算注意力权重。

![一次查询读取两类历史](figures/kv-types-core-attention.svg)

解码器先后筛两遍。第一个 Full 层选 2,048 个块，每块 8 个位置，共 16,384 个候选。后面的 Reindex 层从中再挑 512 条。哪怕对话继续变长，深层打分器要处理的候选数量也有上限。

![下一层可以复用什么？](figures/csa2-inference-process.svg)

这些数据占多少显存？主 KV 采用 E2M1 格式的 FP4，每 16 个通道配一个 E4M3 缩放因子。加上跨层共享，全局 KV 在高带宽内存里约占**每词元 890 字节**，是 DeepSeek-V4-Flash 的四分之一。这个数字不含若干工作缓冲区。融合后的 Reuse 路径在预填充时约调用 15 个内核，解码时约 11 个。

## 重算多长的前缀，能省下多少存储？

下一轮开始时，服务器从持久化存储加载压缩的全局状态。近期窗口状态暂时留在主机内存池中，池的大小约为整机内存的十分之一。要是没命中，就重跑前缀末尾一小段，恢复解码器的局部状态。

这也解释了为什么会看到两个节省比例。允许按需重算后，持久化存储只需 DeepSeek-V4-Flash 的**八分之一**。前面说的**四分之一**指的是显存中的全局 KV。

## 训练与评估

预训练时，图像就已经通过 DeepSeek-ViT 和多层感知机（MLP）接入语言模型。在混合专家（MoE）层，每个词元经过一个共享专家和 384 个路由专家中的 6 个。文本和图像分别维护负载均衡偏置。

模型有时还没看清一个短语在这句话里的意思，就已经认出了它的写法。[Engram 条件记忆](../07-engram/02-engram-series-overview.md)根据一小段词元编号查表，等上下文就绪后，门控再决定用多少查到的内容。这样，前几层还在计算时，读取就能先开始。

主干用融合算子一次完成[流形约束超连接（mHC）](04-mhc-manifold-hyper-connections.md)的计算。[DSpark](../06-inference-systems/04-dspark-speculative-decoding.md) 则在预训练之后加入。

报告中的语料共 45 万亿个词元。稀疏训练的窗口从 64K 开始，在约 34 万亿个词元时扩到 1M。评估 Instruct 时要记录推理投入档位（1–100）。测代码能力还得看工具环境，即使检查点相同，DeepSeek Harness 的 Minimal 和 Standard 模式也会给模型不同的操作权限。

## 参考资料

- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [www.alphaxiv.org · 2609.DeepSeek V4 1 flash.pdf](https://www.alphaxiv.org/abs/2609.deepseek-v4-1-flash.pdf)
