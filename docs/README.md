# DeepSeek Mechanism Atlas

What does it cost to generate one more token? The answer depends on how the model stores context, selects experts and checks its predictions. This independent guide by **fooSynaptic** follows those operations across DeepSeek models.

## Contents

1. **[How a token moves through DeepSeek](reports/deepseek-version-lineage-20260625.md)**
   Follow a request from the first input byte to the next generated token.
2. **[Architecture](versions/mla-latent-attention.md)**
   How does a model compress its history? How does [expert routing](versions/deepseek-moe.md) change the work per token?
3. **[Training and reasoning](versions/rlvr.md)**
   Trace numerical error in [FP8 training](versions/v3-fp8-dynamic-quantization.md) and the reward signal in [R1](material/papers/deepseek-r1/training-pipeline.md).
4. **[Long contexts](versions/dsa-sparse-attention.md)**
   See how a [lightweight indexer](dsa/lightning-indexer.md) selects positions and how [V4 stores compressed history](versions/v4-kv-layout.md).
5. **[Generation and agents](versions/dspark-speculative-decoding.md)**
   Check a block of draft tokens, then trace a tool call through [DeepSeek Harness](versions/ds-harness.md).
6. **[Conditional memory](material/papers/engram/engram-series-overview.md)**
   Find out when a token sequence can identify a memory row before the GPU needs it.

## Find a model

[V1](versions/v1.md) · [V2](versions/v2.md) · [V3](versions/v3.md) · [R1](versions/r1.md) · [V3.1](versions/v3-1.md) · [V3.2](versions/v3-2.md) · [V4](versions/v4.md) · [V4.1-Flash](versions/v4-1-flash.md)

## Further reading

The [reading paths](reports/README.md) bring together paper analyses, worked examples and measurements. The [model index](versions/README.md) connects each family to its central mechanisms.
