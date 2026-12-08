# DeepSeek component index

> [← Atlas contents](../00-introduction/02-guide.md)

## Model families

[DeepSeek LLM (V1)](../04-model-generations/00-v1.md) · [DeepSeek-V2](../04-model-generations/00-v2.md) · [DeepSeek-V3](../02-architecture/01-v3.md) · [DeepSeek-R1](../03-post-training-and-r1/02-r1.md) · [DeepSeek-V3.1 and DeepSeek-V3.1-Terminus](../04-model-generations/01-v3-1.md) · [DeepSeek-V3.2](../04-model-generations/02-v3-2.md) · [DeepSeek-V4](../04-model-generations/03-v4.md) · [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)

## Reading by operation

- **Training** · [FP8](../02-architecture/06-v3-fp8-dynamic-quantization.md) · [Muon](../04-model-generations/07-muon-optimizer.md) · [Verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- **Routing** · [DeepSeekMoE](../02-architecture/05-deepseek-moe.md) · [Load balancing](../02-architecture/03-aux-loss-free-moe-routing.md) · [Hash routing](../04-model-generations/06-hash-moe-fp4.md)
- **Attention** · [Multi-Head Latent Attention (MLA)](../02-architecture/02-mla-latent-attention.md) · [DeepSeek Sparse Attention (DSA)](../05-sparse-attention/02-dsa-sparse-attention.md)
- **Compressed attention** · [Compressed Sparse Attention (CSA) and Heavily Compressed Attention (HCA)](../04-model-generations/05-csa-hca-mixed-attention.md)
- **Serving** · [Key–value (KV) layout](../06-inference-systems/05-v4-kv-layout.md) · [Offload](../06-inference-systems/01-ess-latent-cache-offload.md) · [DSpark](../06-inference-systems/04-dspark-speculative-decoding.md) · [Harness](../10-agent-runtime/01-ds-harness.md)
- **Conditional memory** · [Engram](../07-engram/02-engram-series-overview.md)