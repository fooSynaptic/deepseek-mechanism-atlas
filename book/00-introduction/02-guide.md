# DeepSeek Mechanism Atlas

How did DeepSeek go from dense language models to sparse experts and million-token contexts? [Follow one token through the model](../01-overview/01-deepseek-version-lineage-20260625.md), find a model below or browse the [component index](../01-overview/02-versions-guide.md).

## DeepSeek model family

- [**DeepSeek LLM (V1)** Dense scaling laws](../04-model-generations/00-v1.md)
- [**DeepSeek-V2** Latent attention](../04-model-generations/00-v2.md)
- [**DeepSeek-V3** MoE routing and FP8](../02-architecture/01-v3.md)
- [**DeepSeek-R1** Reasoning with RL](../03-post-training-and-r1/02-r1.md)
- [**DeepSeek-V3.1** Hybrid reasoning](../04-model-generations/01-v3-1.md)
- [**DeepSeek-V3.2** Sparse attention](../04-model-generations/02-v3-2.md)
- [**DeepSeek-V4** Compressed context](../04-model-generations/03-v4.md)
- [**DeepSeek-V4.1-Flash** Causal encoder](../04-model-generations/03b-v4-1-flash.md)

## Testing the DeepSeek LLM (V1) scaling law

If you could double the size of your model without increasing the training budget, would you? Each token would cost more to process, so you’d have to train on fewer of them. The U-shaped curves below show how that trade-off played out across **39 runs at three compute budgets**.

![Held-out loss across three IsoFLOP sweeps with a close-up of the lowest budget](figures/isoflop.svg)

Look at the two sides of the U at **3 × 10¹⁸ FLOPs**. On the gentler side, moving to a larger model on a fixed corpus improved loss by **0.081 bits per byte**. In a separate sweep at the same budget, one step up in size made loss **0.995 bits per byte** worse. The sweeps used different corpus snapshots, so read each change within its own sweep.

[Read the experiment](https://github.com/fooSynaptic/deepseek-mechanism-atlas/tree/main/experiments/v1-isoflop) · [Full report](https://github.com/fooSynaptic/deepseek-mechanism-atlas/blob/15f024349add7b31e41f191e514605daae7695e2/experiments/v1-isoflop/docs/EXPERIMENT_REPORT.md) · [Explore the MoE experiments](https://github.com/fooSynaptic/deepseek-mechanism-atlas/tree/main/experiments/ds-moe-gshard)

## Contents

1. **[How a token moves through DeepSeek](../01-overview/01-deepseek-version-lineage-20260625.md)**
   Follow a request from the first input byte to the next generated token.
2. **[Architecture](../02-architecture/02-mla-latent-attention.md)**
   How does DeepSeek-V2 compress its history? How does [expert routing](../02-architecture/05-deepseek-moe.md) change the work per token?
3. **[Training and reasoning](../03-post-training-and-r1/01-rlvr.md)**
   Trace numerical error in [FP8 training](../02-architecture/06-v3-fp8-dynamic-quantization.md) and the reward signal in [DeepSeek-R1](../03-post-training-and-r1/05-training-pipeline.md).
4. **[Long contexts](../05-sparse-attention/02-dsa-sparse-attention.md)**
   See how a [lightweight indexer](../05-sparse-attention/04-lightning-indexer.md) selects positions and how [DeepSeek-V4 stores compressed history](../06-inference-systems/05-v4-kv-layout.md).
5. **[Generation and agents](../06-inference-systems/04-dspark-speculative-decoding.md)**
   Check a block of draft tokens, then trace a tool call through [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md).
6. **[Engram conditional memory](../07-engram/02-engram-series-overview.md)**
   Find out when a token sequence can identify a memory row before the GPU needs it.

## Further reading

The [reading paths](../01-overview/03-reports-guide.md) bring together paper analyses, worked examples and measurements. The [component index](../01-overview/02-versions-guide.md) groups these notes by function.