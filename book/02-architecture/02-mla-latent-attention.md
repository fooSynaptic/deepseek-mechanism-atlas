# Multi-head latent attention

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A decoder repeatedly reads old keys and values. In DeepSeek-V2, 128 independent heads with 128 content channels would keep $2 \times 128 \times 128 = 32{,}768$ scalars per position and layer. MLA keeps **576** in the configuration below. Count the joint latent once and the rotary key once.

![MLA forward flow](figures/mla-forward-flow.svg)

## Follow one token through the projections

The input $h_t$ has width 5,120. A down-projection produces a 1,536-dimensional query latent $c_t^Q$. Two independent matrices read the entire latent.

- $W^{UQ}$ has shape $16{,}384 \times 1{,}536$. Its output reshapes to 128 heads of width 128.
- $W^{QR}$ has shape $8{,}192 \times 1{,}536$. Its output reshapes to 128 rotary queries of width 64 before the position transform.

The two occurrences of 128 in the first shape represent head count and content width. They happen to agree. Neither follows from dividing 1,536 into slices. The full width of one query is $128+64=192$.

## What gets written to the cache?

The joint down-projection $c_t^{KV}=W^{DKV}h_t$ has width 512. The key and value up-projections read the same latent. The positional branch projects $h_t$ directly into a single 64-dimensional rotary key $k_t^R$. Every head reads that key. Each head has its own rotary **query**.

The query latent disappears after the step. The persistent state is $[c_t^{KV},k_t^R]$. Relative to the content-only MHA example, the ratio is $32{,}768/576 \approx 56.9$. The comparison with V1's grouped-query architecture has a different denominator.

## One weighted sum per head

$$
o_{t,i} = \sum_{j=1}^{t} \mathrm{Softmax}_j\left( \frac{q_{t,i}^\top k_{j,i}}{\sqrt{d_h^C + d_h^R}} \right) v_{j,i}^C
$$

The rotary term affects the score. Only the content value enters the sum. Concatenate the head outputs and apply the output projection.

$$
u_t = W^O\, [o_{t,1};\ldots;o_{t,n_h}]
$$

## Why implementations differ

At prefill, many query positions can amortize expansion of the latent into content keys and values. During decoding, associativity lets the implementation fold the key up-projection into the query and move the value up-projection after the weighted sum. A benchmark should distinguish the persistent cache layout from the temporary tensors a particular kernel materializes.

## Related notes

- [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [From dense V1 to sparse V3](../01-overview/04-deepseek-v1-to-v3-lineage.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V3](01-v3.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)