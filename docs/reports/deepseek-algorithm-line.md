# The algorithm path

> [← Atlas contents](../README.md)

Start with [DeepSeek LLM](../versions/v1.md) to establish the dense baseline. In [DeepSeek-V2](../versions/v2.md), trace the low-rank projection that reduces cached state and the gate that activates a fraction of the available experts. These changes address different costs.

In [DeepSeek-V3](../versions/v3.md), separate the auxiliary predictions used during training from the main next-token objective. Then follow [DeepSeek-R1](../versions/r1.md) to see how a different reward changes the behavior of the same backbone.

[DeepSeek-V3.2](../versions/v3-2.md) ranks candidate positions before attention. [DeepSeek-V4](../versions/v4.md) also compresses those positions. [DeepSeek-V4.1-Flash](../versions/v4-1-flash.md) lets different layers reuse parts of that computation. For each release, ask which keys were stored, which positions were read and which scores were recomputed.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
