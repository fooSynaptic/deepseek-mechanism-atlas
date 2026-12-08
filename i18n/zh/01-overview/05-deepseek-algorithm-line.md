# 沿着算法读

> [← 图谱首页](../00-introduction/02-guide.md)

先拿 [DeepSeek LLM](../04-model-generations/00-v1.md) 的稠密架构做参照。读到 [DeepSeek-V2](../04-model-generations/00-v2.md) 时，留意两处变化。低秩投影减少了缓存量，门控则让每个词元只调用一部分专家。前者省存储，后者控制计算量。

读 [DeepSeek-V3](../02-architecture/01-v3.md) 时，先分清预测下一个词元的主目标和训练时附加的多步预测。再看 [DeepSeek-R1](../03-post-training-and-r1/02-r1.md) 如何在同一套主干上用不同的奖励改变模型行为。

上下文越来越长，同一个查询会怎么处理？[DeepSeek-V3.2](../04-model-generations/02-v3-2.md) 先给历史位置排序，再读取选中的完整向量。[DeepSeek-V4](../04-model-generations/03-v4.md) 把多个位置压缩成一条记录。[DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md) 还允许后续层复用部分结果。每一步都可以追问，留下了哪些键、读了哪些位置、哪些分数还要重算？

## 参考资料

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
