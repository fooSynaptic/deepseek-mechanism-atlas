# 跟着一个词元走完 DeepSeek

> [← 图谱首页](../00-introduction/02-guide.md)

你把一大段测试日志贴给编程智能体，让它修一个没通过的测试。等了几秒，补丁才一小段一小段地出现。第一个字出来前，模型在忙什么？日志明明已经读过了，为什么它的长度还会影响后面每一步？

![生成一个词元要经过哪些步骤？](figures/deepseek-version-quick.svg)

## 上下文窗口能装下多少内容？

先看一条在调用栈里重复了几百次的文件路径。它每出现一次就占几个位置，具体占多少取决于分词器。[字节对编码（Byte-pair encoding，BPE）](../04-model-generations/00-v1-bbpe-tokenizer.md)从单个字节开始，逐步合并高频组合。哪怕每次只多用一个词元，整份日志也会多出几百个位置，服务器得为每个位置保留状态。

以最早的 [DeepSeek LLM](../04-model-generations/00-v1.md) 为例。7B 和 67B 模型使用稠密的 Transformer 块，每个词元都经过同一组前馈权重。在标准多头注意力中，每个头都要为每个位置保留一对键和值。67B 模型让多组查询共用八个键值头（Key–Value，KV），已经省下了一部分空间。

## 注意力需要留下什么？

日志读完后，模型可以直接复用已经算好的键和值，每生成一个新词元就不用把整份日志再跑一遍。代价是每层都要有自己的缓存，同时处理的请求越多，要保存的位置也越多。

[DeepSeek-V2](../04-model-generations/00-v2.md) 缩小了每条缓存记录。[多头潜在注意力（Multi-Head Latent Attention，MLA）](../02-architecture/02-mla-latent-attention.md)用一个 512 维向量把键和值一起编码，另外保存一个 64 维的位置键。这样**每层每个位置只存 576 个数**。查询只在当前步有用，算完就可以丢掉。

![当前步结束后，哪些数据要留下？](figures/mla-cache.svg)

每条记录小了，生成一个词元时却仍可能要读遍整份日志。能不能跳过大部分读取？

## 哪些位置值得细看？

假设第一段调用栈给出了出错的函数名，随后一千行都在重复同一个警告。在 [DeepSeek-V3.2](../04-model-generations/02-v3-2.md) 里，[闪电索引器（Lightning Indexer）](../05-sparse-attention/04-lightning-indexer.md)先扫一遍小巧的索引键，挑出值得细看的位置。主注意力再取出对应的潜在向量，自己计算权重。要是第一遍漏掉了函数名，第二遍就没机会再看那个位置了。

![先用小索引选位置，再读取完整向量](figures/dsa-selection.svg)

[DeepSeek-V4](../04-model-generations/03-v4.md) 用局部窗口逐个保留最近的词元，更早的内容交给[两种压缩注意力](../04-model-generations/05-csa-hca-mixed-attention.md)。压缩稀疏注意力（Compressed Sparse Attention，CSA）每 4 个词元写成一条记录，再按查询挑选。重度压缩注意力（Heavily Compressed Attention，HCA）每 128 个词元才写一条，记录少到可以全部读完。

![两类注意力层如何存储同样的 128 个词元？](figures/kv-groups.svg)

如果你接着追问同一份日志，之前的工作有一部分可以复用。[DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md) 的因果编码器为解码器准备全局状态，部分层还能共用已经存好的键或前一层的筛选结果。即使这些都命中了缓存，解码器仍需要自己的近期窗口，可能得把前缀末尾的一小段重新跑一遍。

同一条路径在日志里出现几百次，每次都要从头理解吗？DeepSeek-V4.1-Flash 的 [Engram 条件记忆](../07-engram/02-engram-series-overview.md)只看词元编号就能提前查表，前几层还在计算时，读取已经开始了。等上下文就绪，模型再决定这次该用多少查到的内容。

## 哪些权重会参与这一步？

注意力把上下文汇集到当前位置后，前馈层接手处理。[DeepSeekMoE](../02-architecture/05-deepseek-moe.md) 采用混合专家（Mixture of Experts，MoE）架构。共享专家每次都运行，路由器再为当前词元挑几位合适的专门专家。

![扩大专家池，每次只调用一小部分](figures/expert-routing.svg)

这就解释了 [DeepSeek-V3](../02-architecture/01-v3.md) 为什么有两个参数量。部署时需要能访问全部 **671B** 参数，每个词元实际只用约 **37B**。如果大量词元都要去同一台设备找专家，其他设备可能得等[专家分发](../02-architecture/qa/moe-expert-parallel-ep.md)完成。[路由偏置](../02-architecture/03-aux-loss-free-moe-routing.md)能帮忙分摊这些工作。

## 跑一次模型能写出几个词元？

终于找到问题了。调用方要的是用户名，函数却返回了用户编号。要写出 `return user.name`，模型通常每次只打分、选出一个词元，再运行一次。[推测解码](../06-inference-systems/04-dspark-speculative-decoding.md)让小模型先往前多写几个词元，再由大模型一次检查整段。

假设小模型照着旧代码写了 `return user.id`。大模型可能接受 `return user`，却拒绝紧接着的那个词元。解码器便保留已经通过的前缀，在第一个被拒绝的位置重新采样，丢掉后面的草稿。[采样推导](../06-inference-systems/qa/spec-decode-rejection-sampling.md)解释了怎样选这个替代词元，才能保持大模型原本的输出分布。

只猜对一部分也可能省时间。但如果草稿总在开头就出错，后面大部分验证工作就白做了。想知道用户能否更早拿到补丁，可以用实际交付的词元数除以起草和验证的总时间。

## 训练改变了什么？

大模型也可能接受 `return user.id`，让原来的错误留在代码里。要让模型学会哪种改法有效，就得引入解码过程之外的反馈。[DeepSeek-R1](../03-post-training-and-r1/02-r1.md) 从 DeepSeek-V3-Base 起步，在[训练流程](../03-post-training-and-r1/05-training-pipeline.md)中结合了可验证的解答、监督样本和更广泛的对齐信号。

例如，同一个错误可以让模型写出多份补丁，逐份运行测试。[组相对策略优化（Group Relative Policy Optimization，GRPO）](../03-post-training-and-r1/01-rlvr.md)把每份补丁的奖励与组内均值比较。近端策略优化（Proximal Policy Optimization，PPO）通常用学到的价值函数来估计基线。

![基线从哪里来？](figures/advantage.svg)

使用 [DeepSeek-V3.1 和 DeepSeek-V3.1-Terminus](../04-model-generations/01-v3-1.md) 时，应用可以让同一个检查点直接作答，也可以给它更多时间推理。可测试套件本身不知道，这次修复值得花多少时间。

如果只奖励最终通过测试，第一次就修好和试了二十次才修好得分相同。[四条轨迹的例子](../03-post-training-and-r1/04-optimize.md)展示了这个分数丢掉了哪些信息。要还原每次尝试，可以看 [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md) 如何记录工具结果并组织下一次请求。

## 时间花在哪里？

![一次请求很慢，先问四个问题](figures/deepseek-version-lineage.svg)

回到开头那几秒等待。排查**首个词元的延迟**，先看服务器重新处理了多少日志。如果开头很快，后面却越写越慢，就看**每个输出词元的耗时**。每步读了多少权重和 KV 记录？草稿有多少通过了验证？对比实验时要保持上下文长度和并发数一致。

还可以沿着下面三条线索继续查。

- **固定训练预算。** [DeepSeek LLM 缩放曲线](../04-model-generations/00-v1.md#reading-an-isoflop-curve)展示了参数规模和训练词元数之间的取舍。
- **分开统计筛选和搬运。** [IndexCache](../05-sparse-attention/06-index-share-logic.md) 让后续层复用筛选结果。F 表示重新选，S 表示沿用。FFFS 每四层省一次索引计算，FSSS 省三次。[ESS](../06-inference-systems/01-ess-latent-cache-offload.md) 解决的是另一笔开销，即把选中的记录搬进显存。
- **换一种输入。** [视觉基元](../09-appendix/03-thinking-with-visual-primitives-highlights.md)展示了图像块怎样变成模型词元，再写入压缩缓存。

## 参考资料

- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [deepseek-ai / DeepSeek-V3.2-Exp · DeepSeek_V3_2.pdf](https://github.com/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/DeepSeek_V3_2.pdf)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
- [deepseek-ai / DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)
- [deepseek-ai / DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [论文 · Thinking with Visual Primitives](../09-appendix/papers/Thinking_with_Visual_Primitives.pdf)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [deepseek-ai / DeepGEMM · 200](https://github.com/deepseek-ai/DeepGEMM/pull/200)
