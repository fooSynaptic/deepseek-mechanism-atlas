# DeepSeek 机制图谱

从稠密网络到稀疏专家，再到百万词元的上下文，DeepSeek 一路做了哪些取舍？可以[跟着一个词元走完模型](../01-overview/01-deepseek-version-lineage-20260625.md)，也可以按下方的型号阅读，或直接查[组件索引](../01-overview/02-versions-guide.md)。

## DeepSeek 模型家族

- [**DeepSeek LLM（V1）** 稠密模型的缩放规律](../04-model-generations/00-v1.md)
- [**DeepSeek-V2** 潜在注意力](../04-model-generations/00-v2.md)
- [**DeepSeek-V3** 专家路由与 FP8](../02-architecture/01-v3.md)
- [**DeepSeek-R1** 用强化学习训练推理能力](../03-post-training-and-r1/02-r1.md)
- [**DeepSeek-V3.1** 混合推理](../04-model-generations/01-v3-1.md)
- [**DeepSeek-V3.2** 稀疏注意力](../04-model-generations/02-v3-2.md)
- [**DeepSeek-V4** 上下文压缩](../04-model-generations/03-v4.md)
- [**DeepSeek-V4.1-Flash** 因果编码器](../04-model-generations/03b-v4-1-flash.md)

## 实测 DeepSeek LLM（V1）的缩放规律

训练预算不变，有机会把模型做大一倍，你会选吗？模型越大，读一个词元就越贵，能读完的文本也越少。下面这组 U 形曲线来自**三档算力预算下的 39 次训练**，可以看出模型从多大开始得不偿失。

![缓坡与陡坡](figures/isoflop.svg)

先看 **3 × 10¹⁸ FLOPs** 这一档。在坡度较缓的一侧，用同一份语料快照增大模型，每字节损失降低了 **0.081 比特**。在另一组同预算的实验里，模型只增大一档，每字节损失就上升了 **0.995 比特**。两组实验用了不同的语料快照，读图时应在各组内部比较。

[实验设计](https://github.com/fooSynaptic/deepseek-mechanism-atlas/tree/main/experiments/v1-isoflop) · [完整报告](https://github.com/fooSynaptic/deepseek-mechanism-atlas/blob/15f024349add7b31e41f191e514605daae7695e2/experiments/v1-isoflop/docs/EXPERIMENT_REPORT.md) · [混合专家实验](https://github.com/fooSynaptic/deepseek-mechanism-atlas/tree/main/experiments/ds-moe-gshard)

## 目录

1. **[跟着一个词元走完 DeepSeek](../01-overview/01-deepseek-version-lineage-20260625.md)**
   从输入的第一个字节，一直追踪到模型生成下一个词元。
2. **[模型架构](../02-architecture/02-mla-latent-attention.md)**
   DeepSeek-V2 如何压缩历史？[专家路由](../02-architecture/05-deepseek-moe.md)怎样改变单个词元的计算量？
3. **[训练与推理能力](../03-post-training-and-r1/01-rlvr.md)**
   追踪 [FP8 训练](../02-architecture/06-v3-fp8-dynamic-quantization.md)里的数值误差，以及 [DeepSeek-R1](../03-post-training-and-r1/05-training-pipeline.md) 如何从解题结果获得反馈。
4. **[长上下文](../05-sparse-attention/02-dsa-sparse-attention.md)**
   看[轻量索引器](../05-sparse-attention/04-lightning-indexer.md)如何选位置，以及 [DeepSeek-V4 如何存放压缩后的历史](../06-inference-systems/05-v4-kv-layout.md)。
5. **[生成与智能体](../06-inference-systems/04-dspark-speculative-decoding.md)**
   先验证一整段草稿，再跟着 [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md) 看一次工具调用。
6. **[Engram 条件记忆](../07-engram/02-engram-series-overview.md)**
   为什么 GPU 还没用到一条记忆，主机就已经知道该读哪一行？

## 延伸阅读

[专题阅读](../01-overview/03-reports-guide.md)把论文、算例和测量结果串在一起。想单独了解某项操作，可以查[组件索引](../01-overview/02-versions-guide.md)。
