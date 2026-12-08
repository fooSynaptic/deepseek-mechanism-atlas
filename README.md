# DeepSeek Mechanism Atlas

An independent, illustrated guide to DeepSeek models by **fooSynaptic**. Follow a single request through the model, or choose a mechanism to see its equations, memory layout and implementation trade-offs.

**[Read online](https://foosynaptic.github.io/deepseek-mechanism-atlas/)** · [Browse the notes](docs/README.md) · [Explore the MoE experiments](experiments/ds-moe-gshard/README.md)

![From an input sequence through attention and experts to next-token prediction](diagrams/deepseek-version-quick.svg)

## Contents

1. **[How a token moves through DeepSeek](docs/reports/deepseek-version-lineage-20260625.md)**
   Follow a request from the first input byte to the next generated token.
2. **[Architecture](docs/versions/mla-latent-attention.md)**
   How does a model compress its history? How does [expert routing](docs/versions/deepseek-moe.md) change the work per token?
3. **[Training and reasoning](docs/versions/rlvr.md)**
   Trace numerical error in [FP8 training](docs/versions/v3-fp8-dynamic-quantization.md) and the reward signal in [R1](docs/material/papers/deepseek-r1/training-pipeline.md).
4. **[Long contexts](docs/versions/dsa-sparse-attention.md)**
   See how a [lightweight indexer](docs/dsa/lightning-indexer.md) selects positions and how [V4 stores compressed history](docs/versions/v4-kv-layout.md).
5. **[Generation and agents](docs/versions/dspark-speculative-decoding.md)**
   Check a block of draft tokens, then trace a tool call through [DeepSeek Harness](docs/versions/ds-harness.md).
6. **[Conditional memory](docs/material/papers/engram/engram-series-overview.md)**
   Find out when a token sequence can identify a memory row before the GPU needs it.

## Find a model

[V1](docs/versions/v1.md) · [V2](docs/versions/v2.md) · [V3](docs/versions/v3.md) · [R1](docs/versions/r1.md) · [V3.1](docs/versions/v3-1.md) · [V3.2](docs/versions/v3-2.md) · [V4](docs/versions/v4.md) · [V4.1-Flash](docs/versions/v4-1-flash.md)

## Using the atlas

The [reading paths](docs/reports/README.md) connect the technical papers to specific mechanisms. The [contributor guide](docs/WIKI-INDEX.md) covers source files, figures and local builds.

Original notes and diagrams are licensed under [CC BY 4.0](LICENSE). The [MIT license](LICENSE-MIT) covers the maintenance scripts. The [Engram implementation](docs/engram/LICENSE) and third-party papers retain their own licenses.
