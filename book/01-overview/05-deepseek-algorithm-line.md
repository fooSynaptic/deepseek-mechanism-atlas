# The algorithm path

> [← Atlas contents](../00-introduction/02-guide.md)

Start with [DeepSeek LLM](../04-model-generations/00-v1.md) to establish the dense baseline. In [DeepSeek-V2](../04-model-generations/00-v2.md), trace the low-rank projection that reduces cached state and the gate that activates a fraction of the available experts. These changes address different costs.

In [DeepSeek-V3](../02-architecture/01-v3.md), separate the auxiliary predictions used during training from the main next-token objective. Then follow [DeepSeek-R1](../03-post-training-and-r1/02-r1.md) to see how a different reward changes the behavior of the same backbone.

[DeepSeek-V3.2](../04-model-generations/02-v3-2.md) ranks candidate positions before attention. [DeepSeek-V4](../04-model-generations/03-v4.md) also compresses those positions. [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md) lets different layers reuse parts of that computation. For each release, ask which keys were stored, which positions were read and which scores were recomputed.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)