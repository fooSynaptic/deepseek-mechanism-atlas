# From dense V1 to sparse V3

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

V1 provides a dense reference. Its 7B and 67B models were trained on roughly two trillion tokens with a 4K context. As the context grows, storing and reading keys and values becomes an increasingly important serving cost.

![V1 V3 MLA evolution](../../diagrams/v1-v3-mla-evolution.svg)

V2 pairs multi-head latent attention with fine-grained experts. The 236B model activates about 21B parameters per token and supports a 128K context. MLA reduces the state carried forward for each position. Expert routing reduces the amount of feed-forward computation per token.

V3 grows to 671B parameters with about 37B active. Each token selects eight of 256 routed experts in addition to the shared path. The training system also has to keep experts busy, exchange tokens across devices and control numerical error in FP8.

![V1 V3 capability timeline](../../diagrams/v1-v3-capability-timeline.svg)

The parameter counts describe different resources. Plan memory for the weights the deployment must hold, arithmetic for the active paths and KV storage for the number of live tokens across requests.

## Related notes

- [DeepSeek LLM reading notes](deepseek-llm-v1-highlights.md)
- [The expert routing path](deepseek-moe-line.md)
- [Balancing expert load with a routing bias](../versions/aux-loss-free-moe-routing.md)
- [DeepSeekMoE](../versions/deepseek-moe.md)
- [Multi-head latent attention](../versions/mla-latent-attention.md)
- [DeepSeek-R1](../versions/r1.md)
- [Byte-level BPE and the V1 vocabulary](../versions/v1-bbpe-tokenizer.md)
- [DeepSeek LLM (V1)](../versions/v1.md)
- [DeepSeek-V2](../versions/v2.md)
- [DeepSeek-V3.1 and Terminus](../versions/v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../versions/v3-2.md)
- [DeepSeek-V3](../versions/v3.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
