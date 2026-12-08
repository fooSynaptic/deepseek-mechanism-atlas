# From dense V1 to sparse V3

> [← Atlas contents](../00-introduction/02-guide.md)

V1 provides a dense reference. Its 7B and 67B models were trained on roughly two trillion tokens with a 4K context. As the context grows, storing and reading keys and values becomes an increasingly important serving cost.

![V1 V3 MLA evolution](figures/v1-v3-mla-evolution.svg)

V2 pairs multi-head latent attention with fine-grained experts. The 236B model activates about 21B parameters per token and supports a 128K context. MLA reduces the state carried forward for each position. Expert routing reduces the amount of feed-forward computation per token.

V3 grows to 671B parameters with about 37B active. Each token selects eight of 256 routed experts in addition to the shared path. The training system also has to keep experts busy, exchange tokens across devices and control numerical error in FP8.

![V1 V3 capability timeline](figures/v1-v3-capability-timeline.svg)

The parameter counts describe different resources. Plan memory for the weights the deployment must hold, arithmetic for the active paths and KV storage for the number of live tokens across requests.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)