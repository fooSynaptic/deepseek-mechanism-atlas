# Engram and conditional memory

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Some text fragments recur so often that a model can benefit from storing a representation of the fragment directly. Engram computes a memory address from token IDs. The surrounding hidden state then determines how strongly to use what came back. This separation makes it possible to fetch rows while earlier transformer layers are still running.

![Series lineage](../09-appendix/material/papers/engram/diagrams/engram-00-series-lineage.svg)

## How much capacity should go to memory?

Under a fixed parameter budget, a larger table leaves fewer parameters for experts. The reported validation loss follows a U-shaped curve. In the configurations tested, the best region assigns roughly 75–80% of the sparse budget to experts and the remainder to memory. In the 10B comparison, loss fell from 1.7248 to 1.7109.

![Sparsity allocation](../09-appendix/material/papers/engram/diagrams/engram-01-sparsity-allocation.svg)

The paper reports gains of 3.4 points on MMLU, 4.0 on CMMLU, 5.0 on BBH, 3.7 on ARC-Challenge, 3.0 on HumanEval and 2.4 on MATH. In a long-context retrieval test, the score rose from 84.2 to 97.0. These comparisons use the paper's matched baselines.

![Backbone placement](../09-appendix/material/papers/engram/diagrams/engram-01b-backbone-placement.svg)

## From token IDs to the residual stream

Normalize surface variants before forming the lookup key. Unicode normalization and case handling reduce the effective vocabulary by roughly 23% in the reported setup. Form each suffix ending at the current token from the canonical IDs.

$$
g_{t,n} = (x^{\prime}_{t-n+1}, \ldots, x^{\prime}_t)
$$

![Forward dataflow](../09-appendix/material/papers/engram/diagrams/engram-01c-forward-dataflow.svg)

Several independent hash functions map the same suffix to rows in different tables. Two suffixes that collide in one head can still be distinguished by another.

$$
z_{t,n,k} = \varphi_{n,k}(g_{t,n}), \quad e_{t,n,k} = E_{n,k}[z_{t,n,k}]
$$

![Multi head hash](../09-appendix/material/papers/engram/diagrams/engram-01d-multi-head-hash.svg)

Concatenate the rows across orders and heads, then project the combined vector into a key and a value.

$$
e_t = \mathop{\Big\Vert}\limits_{n=2}^{N} \mathop{\Big\Vert}\limits_{k=1}^{K} e_{t,n,k} \in \mathbb{R}^{d_{\mathrm{mem}}}
$$

$$
k_t = W_K e_t, \quad v_t = W_V e_t
$$

The current hidden state acts as a query. Normalizing the query and key controls their scale, and a sigmoid attenuates memory that fits the local spelling but conflicts with the wider context.

$$
\alpha_t = \sigma\left(\frac{\mathrm{RMSNorm}(h_t)^{\top} \mathrm{RMSNorm}(k_t)}{\sqrt{d}}\right), \quad \tilde{v}_t = \alpha_t \cdot v_t
$$

A short causal convolution mixes neighboring gated values. The residual path keeps the current value available even if the convolution contributes little.

$$
Y = \mathrm{SiLU}\left(\mathrm{Conv1D}(\mathrm{RMSNorm}(\tilde{V}))\right) + \tilde{V}
$$

$$
H^{(\ell)} \leftarrow H^{(\ell)} + Y
$$

![Residual step78](../09-appendix/material/papers/engram/diagrams/engram-01e-residual-step78.svg)

With multiple residual streams, a shared lookup can feed different gates. Each stream can use a different fraction of the same retrieved information.

$$
\alpha_t^{(m)} = \sigma\left(\frac{\mathrm{RMSNorm}(h_t^{(m)})^{\top} \mathrm{RMSNorm}(W_K^{(m)} e_t)}{\sqrt{d}}\right)
$$

## Can the memory live outside the GPU?

The hash depends on token IDs, so the host can issue the read before the hidden state reaches the Engram layer. The time available to hide that read is the execution time of the intervening layers.

$$
L_{\mathrm{pool}}(N_{\mathrm{token}}, S_{\mathrm{layer}}) < \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

![CXL pooling](../09-appendix/material/papers/engram/diagrams/engram-02-cxl-pooling.svg)

A CXL pool lets several hosts address a larger shared memory resource. The prototype combines eight nodes and 256 GB memory cards in a 4 TB pool with 512 GB/s aggregate bandwidth. A single request still pays the latency of the particular path it uses.

![CXL hardware topology](../09-appendix/material/papers/engram/diagrams/engram-02b-cxl-hardware-topology.svg)

The useful comparison is end-to-end decoding. On Qwen3-4B the reported throughput was 5,683.7 tokens/s with local DRAM and 5,614.4 with CXL, a drop of about 1.2%. A different layer placement or batch size changes the overlap budget.

![CXL cache access](../09-appendix/material/papers/engram/diagrams/engram-02c-cxl-cache-access.svg)

## What happens if frequent keys never collide?

Engram-Nine reserves explicit rows for frequent keys and hashes the long tail. Its ablations vary the size of the protected set. Read the loss curves together with the gate statistics to see whether training continues to favor the hot tier.

![Hot cold tier](../09-appendix/material/papers/engram/diagrams/engram-03-hot-cold-tier.svg)

![Two tier architecture](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig1-two-tier-architecture.png)

![Val loss summary](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table3-val-loss-summary.png)

The relative use of the hot and cold tiers reverses during training. The collision-free variants show the reversal around iterations 2,000–2,750, compared with about 3,000 for the hashed comparison. One possible explanation is that collisions regularize the table. Timing alone cannot establish that mechanism.

![Hot cold flip](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig2-hot-cold-flip.png)

![Flip timing](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table4-flip-timing.png)

![Nhot ablation](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table5-nhot-ablation.png)

Average gate values can conceal differences by frequency bucket and layer. A high gate on a rare key can have little effect on the token-weighted average. Conversely, a small shift on frequent keys can dominate the overall curve.

![Gate evolution](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig3-gate-evolution.png)

![Alpha bucket](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table6-alpha-bucket.png)

![Gate mismatch](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig4-gate-mismatch.png)

![Layer alpha reversal](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig5-layer-alpha-reversal.png)

## A visual analogue

Tiny-Engram uses rare trigger tokens to retrieve information for personalized generation in Stable Diffusion and diffusion transformers. Here a trigger is deliberately assigned to a concept. In language modeling the same short suffix may appear in many contexts, which makes the context gate especially important.

![Tiny engram vision](../09-appendix/material/papers/engram/diagrams/engram-04-tiny-engram-vision.svg)

## Related notes

- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [Engram reference implementation](01-engram-guide.md)
- [Questions about Engram](../09-appendix/material/papers/engram/qa/README.md)
- [Where do Engram rows live?](../09-appendix/material/papers/engram/qa/cxl-l1-l2-l3-memory-tiers.md)
- [How early can the host prefetch a row?](../09-appendix/material/papers/engram/qa/cxl-prefetch-window-cpu-gpu.md)
- [How do CXL and RDMA reads differ?](../09-appendix/material/papers/engram/qa/cxl-vs-rdma-communication-pattern.md)
- [Why evaluate CXL for a short prefetch window?](../09-appendix/material/papers/engram/qa/cxl-why-cxl-not-rdma.md)
- [Why gate a row after retrieving it?](../09-appendix/material/papers/engram/qa/step6-context-gating-rationale.md)
- [What changes when a convolution spans ten positions?](../09-appendix/material/papers/engram/qa/step7-rf10-train-infer-impact.md)
- [Counting the taps of a dilated causal convolution](../09-appendix/material/papers/engram/qa/step7-short-conv-receptive-field.md)

## Sources

- [Engram and conditional memory](../09-appendix/material/papers/engram/src/engram-2601.07372.pdf)
- [Memory pooling with CXL](../09-appendix/material/papers/engram/src/cxl-2603.10087.pdf)
- [Hot and cold tiers in Engram-Nine](../09-appendix/material/papers/engram/src/hot-tier-2601.16531.pdf)
- [Tiny-Engram for visual generation](../09-appendix/material/papers/engram/src/tiny-engram-2605.20309.pdf)