# DeepSeek Mechanism Atlas

An independent guide to DeepSeek architecture, training and inference. Follow a token through latent attention and sparse experts, then test the trade-offs in the scaling and routing experiments.

**[Read online](https://foosynaptic.github.io/deepseek-mechanism-atlas/)** · [Chinese edition](https://foosynaptic.github.io/deepseek-mechanism-atlas/index.zh.html) · [Browse the notes](docs/README.md) · [Explore the scaling experiment](experiments/v1-isoflop/README.md)

## Testing the DeepSeek LLM (V1) scaling law

If you could double the size of your model without increasing the training budget, would you? Each token would cost more to process, so you’d have to train on fewer of them. The U-shaped curves below show how that trade-off played out across **39 runs at three compute budgets**.

![Held-out loss across three IsoFLOP sweeps with a close-up of the lowest budget](experiments/v1-isoflop/isoflop.svg)

Look at the two sides of the U at **3 × 10¹⁸ FLOPs**. On the gentler side, moving to a larger model on a fixed corpus improved loss by **0.081 bits per byte**. In a separate sweep at the same budget, one step up in size made loss **0.995 bits per byte** worse. The sweeps used different corpus snapshots, so read each change within its own sweep.

[Read the experiment](experiments/v1-isoflop/README.md) · [Full report](https://github.com/fooSynaptic/deepseek-mechanism-atlas/blob/15f024349add7b31e41f191e514605daae7695e2/experiments/v1-isoflop/docs/EXPERIMENT_REPORT.md) · [Explore the MoE experiments](experiments/ds-moe-gshard/README.md)

## Contents

[Browse the component index](https://foosynaptic.github.io/deepseek-mechanism-atlas/01-overview/02-versions-guide.html)

1. **[How a token moves through DeepSeek](docs/reports/deepseek-version-lineage-20260625.md)**
   Follow a request from the first input byte to the next generated token.
2. **[Architecture](docs/versions/mla-latent-attention.md)**
   How does DeepSeek-V2 compress its history? How does [expert routing](docs/versions/deepseek-moe.md) change the work per token?
3. **[Training and reasoning](docs/versions/rlvr.md)**
   Trace numerical error in [FP8 training](docs/versions/v3-fp8-dynamic-quantization.md) and the reward signal in [DeepSeek-R1](docs/material/papers/deepseek-r1/training-pipeline.md).
4. **[Long contexts](docs/versions/dsa-sparse-attention.md)**
   See how a [lightweight indexer](docs/dsa/lightning-indexer.md) selects positions and how [DeepSeek-V4 stores compressed history](docs/versions/v4-kv-layout.md).
5. **[Generation and agents](docs/versions/dspark-speculative-decoding.md)**
   Check a block of draft tokens, then trace a tool call through [DeepSeek Harness](docs/versions/ds-harness.md).
6. **[Engram conditional memory](docs/material/papers/engram/engram-series-overview.md)**
   Find out when a token sequence can identify a memory row before the GPU needs it.

## DeepSeek model family

[DeepSeek LLM (V1)](docs/versions/v1.md) · [DeepSeek-V2](docs/versions/v2.md) · [DeepSeek-V3](docs/versions/v3.md) · [DeepSeek-R1](docs/versions/r1.md) · [DeepSeek-V3.1](docs/versions/v3-1.md) · [DeepSeek-V3.2](docs/versions/v3-2.md) · [DeepSeek-V4](docs/versions/v4.md) · [DeepSeek-V4.1-Flash](docs/versions/v4-1-flash.md)

## Using the atlas

The [reading paths](docs/reports/README.md) connect the technical papers to specific mechanisms. The [contributor guide](docs/WIKI-INDEX.md) covers source files, figures and local builds.

Original notes and diagrams are licensed under [CC BY 4.0](LICENSE). The [MIT license](LICENSE-MIT) covers the maintenance scripts. The [Engram implementation](docs/engram/LICENSE) and third-party papers retain their own licenses.
