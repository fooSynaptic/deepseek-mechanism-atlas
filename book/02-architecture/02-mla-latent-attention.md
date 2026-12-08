# Multi-head latent attention

> [← Atlas contents](../00-introduction/02-guide.md)

How does DeepSeek-V2 get down to **576 cached scalars per position per layer**? For comparison, ordinary multi-head attention (MHA) with 128 independent heads and 128 content channels would store $2 \times 128 \times 128 = 32{,}768$ scalars for keys and values alone. Multi-Head Latent Attention (MLA) lets all the heads share a joint latent and a rotary key. Let’s count what actually stays in memory.

![MLA forward flow](figures/mla-forward-flow.svg)

## Follow one token through the projections

The model starts with a hidden state $h_t$ of width 5,120 and projects it down to a 1,536-dimensional query latent $c_t^Q$. Two independent matrices then read that same vector.

- $W^{UQ}$ has shape $16{,}384 \times 1{,}536$. Its output reshapes to 128 heads of width 128.
- $W^{QR}$ has shape $8{,}192 \times 1{,}536$. Its output reshapes to 128 rotary queries of width 64 before the position transform.

It’s easy to read the first shape as a recipe for slicing the 1,536 numbers into heads. Both projections actually see all 1,536 inputs. The first produces 128 heads with 128 content channels each. The second adds 64 rotary channels per head, bringing the width of each query to $128+64=192$.

## What gets written to the cache?

For keys and values, the model projects $h_t$ down to a single vector $c_t^{KV}=W^{DKV}h_t$ of width 512. Both up-projections use it. A separate branch turns $h_t$ into one 64-dimensional rotary key $k_t^R$. The heads share that key even though each has its own rotary **query**.

Once the step ends, we can discard the query latent. Keeping only $[c_t^{KV},k_t^R]$ leaves $512+64=576$ scalars. That makes the content-only MHA example $32{,}768/576 \approx 56.9$ times as large. If you compare against DeepSeek LLM 67B instead, start from its grouped-query cache, which already shares keys and values across heads.

## One weighted sum per head

$$
o_{t,i} = \sum_{j=1}^{t} \mathrm{Softmax}_j\left( \frac{q_{t,i}^\top k_{j,i}}{\sqrt{d_h^C + d_h^R}} \right) v_{j,i}^C
$$

The rotary term helps decide how much each earlier token counts, but only the content values go into the weighted sum. Once each head has its result, the model concatenates them and applies the output projection.

$$
u_t = W^O\, [o_{t,1};\ldots;o_{t,n_h}]
$$

## Why implementations differ

At prefill, many query positions can amortize expansion of the latent into content keys and values. During decoding, associativity lets the implementation fold the key up-projection into the query and move the value up-projection after the weighted sum. A benchmark should distinguish the persistent cache layout from the temporary tensors a particular kernel materializes.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)