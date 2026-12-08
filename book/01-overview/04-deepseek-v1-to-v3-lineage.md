# From DeepSeek LLM to DeepSeek-V3

> [← Atlas contents](../00-introduction/02-guide.md)

DeepSeek LLM provides a dense reference. Its 7B and 67B models were trained on roughly two trillion tokens with a 4K context. As the context grows, storing and reading keys and values becomes an increasingly important serving cost.

![From grouped-query attention in DeepSeek LLM to latent attention in DeepSeek-V3](figures/v1-v3-mla-evolution.svg)

DeepSeek-V2 pairs multi-head latent attention with fine-grained experts. The 236B model activates about 21B parameters per token and supports a 128K context. MLA reduces the state carried forward for each position. Expert routing reduces the amount of feed-forward computation per token.

DeepSeek-V3 grows to 671B parameters with about 37B active. Each token selects eight of 256 routed experts in addition to the shared path. The training system also has to keep experts busy, exchange tokens across devices and control numerical error in FP8.

![Model sizes and active parameters from DeepSeek LLM to DeepSeek-V3](figures/v1-v3-capability-timeline.svg)

When you size a server, use the full parameter count to budget for weights and the active count to estimate arithmetic per token. For the key–value cache, what matters is how many tokens you keep across all live requests.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)