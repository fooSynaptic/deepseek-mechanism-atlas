# Engram and conditional memory

> [← Atlas contents](../00-introduction/02-guide.md)

Think of a phrase you’ve seen thousands of times. Why spend several transformer layers reconstructing it every time it appears? Engram uses the token IDs to look up a stored vector for the phrase. The model can start fetching that vector while earlier layers run, then use the surrounding context to decide how much of it to keep.

![Series lineage](../09-appendix/material/papers/engram/diagrams/engram-00-series-lineage.svg)

## How much capacity should go to memory?

Every parameter you put in the lookup table leaves one fewer for the experts. Where’s the best split? In the reported runs, validation loss traced a U as the split changed. The lowest losses came with roughly 75–80% of the sparse parameter budget in experts and the rest in memory. In the 10B comparison, loss fell from 1.7248 to 1.7109.

![Sparsity allocation](../09-appendix/material/papers/engram/diagrams/engram-01-sparsity-allocation.svg)

The paper reports gains of 3.4 points on MMLU, 4.0 on CMMLU, 5.0 on BBH, 3.7 on ARC-Challenge, 3.0 on HumanEval and 2.4 on MATH. In a long-context retrieval test, the score rose from 84.2 to 97.0. These comparisons use the paper's matched baselines.

![Backbone placement](../09-appendix/material/papers/engram/diagrams/engram-01b-backbone-placement.svg)

## From token IDs to the residual stream

Before looking up a phrase, Engram normalizes variants of the same text. Unicode normalization and case handling cut the effective vocabulary by roughly 23% in the reported setup. The model then uses those canonical IDs to form short sequences ending at the current token.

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

Take the word “bank” in a sentence about a river. A lookup based on the last few tokens might return a vector associated with money. The current hidden state has seen more of the sentence, so it acts as a query. After normalizing the query and key to control their scale, the gate uses a sigmoid to turn down a poor match.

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

How much of that extra trip shows up in decoding time? On Qwen3-4B, throughput fell about 1.2%, from 5,683.7 tokens/s with local DRAM to 5,614.4 with CXL. Moving the first memory layer or changing the batch size changes how much time the GPU has to cover the read.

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

A gate can be wide open for a rare phrase and barely move the overall average. Even a small change on common phrases can dominate the curve. To tell which pattern you’re seeing, break the average down by layer and by how often the phrase occurs.

![Gate evolution](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig3-gate-evolution.png)

![Alpha bucket](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table6-alpha-bucket.png)

![Gate mismatch](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig4-gate-mismatch.png)

![Layer alpha reversal](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig5-layer-alpha-reversal.png)

## A visual analogue

Tiny-Engram uses rare trigger tokens to retrieve information for personalized generation in Stable Diffusion and diffusion transformers. Here a trigger is deliberately assigned to a concept. In language modeling the same short suffix may appear in many contexts, which makes the context gate especially important.

![Tiny engram vision](../09-appendix/material/papers/engram/diagrams/engram-04-tiny-engram-vision.svg)

## Sources

- [Engram and conditional memory](../09-appendix/material/papers/engram/src/engram-2601.07372.pdf)
- [Memory pooling with CXL](../09-appendix/material/papers/engram/src/cxl-2603.10087.pdf)
- [Hot and cold tiers in Engram-Nine](../09-appendix/material/papers/engram/src/hot-tier-2601.16531.pdf)
- [Tiny-Engram for visual generation](../09-appendix/material/papers/engram/src/tiny-engram-2605.20309.pdf)