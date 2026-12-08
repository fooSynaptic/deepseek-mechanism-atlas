# DeepSeek Mechanism Atlas

What does it cost to generate one more token? The answer depends on how the model stores context, selects experts and checks its predictions. This independent guide by **fooSynaptic** follows those operations across DeepSeek models.

## Contents

1. **[How a token moves through DeepSeek](../01-overview/01-deepseek-version-lineage-20260625.md)**
   Follow a request from the first input byte to the next generated token.
2. **[Architecture](../02-architecture/02-mla-latent-attention.md)**
   How does a model compress its history? How does [expert routing](../02-architecture/05-deepseek-moe.md) change the work per token?
3. **[Training and reasoning](../03-post-training-and-r1/01-rlvr.md)**
   Trace numerical error in [FP8 training](../02-architecture/06-v3-fp8-dynamic-quantization.md) and the reward signal in [R1](../03-post-training-and-r1/05-training-pipeline.md).
4. **[Long contexts](../05-sparse-attention/02-dsa-sparse-attention.md)**
   See how a [lightweight indexer](../05-sparse-attention/04-lightning-indexer.md) selects positions and how [V4 stores compressed history](../06-inference-systems/05-v4-kv-layout.md).
5. **[Generation and agents](../06-inference-systems/04-dspark-speculative-decoding.md)**
   Check a block of draft tokens, then trace a tool call through [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md).
6. **[Conditional memory](../07-engram/02-engram-series-overview.md)**
   Find out when a token sequence can identify a memory row before the GPU needs it.

## Find a model

[V1](../04-model-generations/00-v1.md) · [V2](../04-model-generations/00-v2.md) · [V3](../02-architecture/01-v3.md) · [R1](../03-post-training-and-r1/02-r1.md) · [V3.1](../04-model-generations/01-v3-1.md) · [V3.2](../04-model-generations/02-v3-2.md) · [V4](../04-model-generations/03-v4.md) · [V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)

## Further reading

The [reading paths](../01-overview/03-reports-guide.md) bring together paper analyses, worked examples and measurements. The [model index](../01-overview/02-versions-guide.md) connects each family to its central mechanisms.