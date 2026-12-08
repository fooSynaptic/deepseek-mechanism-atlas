# Speculative decoding and DSpark

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A decoder may stream most of its target weights through memory to emit a single token. If a cheaper predictor can propose several plausible continuations, the target can check them in one causal pass. The return on that work depends on the length of the accepted prefix.

## One round

The draft distribution $q$ proposes $K$ tokens. For each position, the target distribution $p$ conditions on the prefix up to that position. Compare the proposals in order, stopping at the first rejection. Sample a correction from the residual distribution there. If all proposals survive, take a bonus target token. The rejection-sampling derivation explains why this preserves the target distribution.

![MTP speculative](figures/mtp-speculative.svg)

## What supplies the draft?

An independent small model is the simplest baseline. GPT-2 small (124M) and XL (1.5B) share a vocabulary. In the atlas's separate vLLM example, a 0.6B draft paired with Qwen3-4B delivered about 2.4–2.9× under the measured settings. This is a local reference point, separate from the V4 production measurements.

Native multi-token prediction trains auxiliary modules with the main model. Each depth combines the previous hidden representation with an intermediate token embedding. The output head can be shared. At training time the intermediate tokens come from the data. During drafting they come from earlier proposals.

$$
\mathcal{L} = \mathcal{L}_{\mathrm{main}} + \lambda \sum_{k=1}^{D} \mathcal{L}_{\mathrm{MTP}}^{(k)}
$$

![MTP fusion scheme](figures/mtp-fusion-scheme.svg)

The main objective and the weighted future-token losses train together. MTP-1 provides a low-cost single-step baseline. A longer chain buys more chances to accept tokens but also adds dependent operations.

## A cost model

$$
S_{\uparrow} = \frac{\bigl(\mathbb{E}[N_{\mathrm{acc}}] + 1\bigr)\,\tau_p}{K\,\tau_q + \tau_p}
$$

Here $\tau_p$ is the cost of a target step, $\tau_q$ the cost of one serial draft step and $N_{\mathrm{acc}}$ the accepted count. The approximation treats block verification as one target step. In a real engine, replace that term with the measured cost at the chosen batch and block length.

## Why a shallow sequential head helps

An autoregressive draft can condition each proposal on the last one but has a long critical path. A parallel draft such as DFlash produces an entire block in one pass. The first prediction sees the correct prefix. Later predictions lack the tokens that were just proposed inside the same block. Simply deepening a parallel backbone cannot supply that missing dependency.

![DSpark speculative](figures/dspark-speculative.svg)

DSpark computes the expensive features in parallel. A light Markov or recurrent head then injects earlier proposals into later positions. This preserves a short sequential path while giving the suffix a chance to adjust to the actual draft.

![DSpark semi ar draft](figures/dspark-semi-ar-draft.svg)

## Choose the verification length under load

A high confidence at position six has little value if the first five positions rarely survive together. Estimate conditional acceptance, calibrate it on held-out samples and accumulate the prefix survival probabilities. Compare the expected accepted length with the hardware's measured verification curve.

![DSpark confidence scheduler](figures/dspark-confidence-scheduler.svg)

With spare capacity it may pay to verify four to six candidates. With many concurrent streams, assigning those slots to other requests may improve total throughput. A scheduler should score that opportunity cost for each request.

## Offline and online measurements

The Qwen3-4B offline comparison in the source reports improvements of 30.9% over Eagle3 and 16.3% over DFlash on its stated metric. The V4 deployment comparison asks a different question. How much aggregate traffic can the service sustain while meeting a per-user generation-rate target?

For V4-Flash, the reported gain over MTP-1 was 51% at an 80-token/s target and 661% at 120 tokens/s. For V4-Pro the corresponding gains were 52% at 35 tokens/s and 406% at 50 tokens/s. The largest ratios occur near the baseline's service limit. Applying them to a lightly loaded single request would misstate the result.

## What to log

Record draft time, verification time, accepted length by position, cache rollback work, batch occupancy and the distribution of user-visible token rates. A fast draft with poorly calibrated suffixes can consume more target capacity than it saves. Compare the same sampler, workload and target checkpoint before attributing a difference to the draft model.

## Related notes

- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Speculative decoding measurements](03-spec-decode-draft-acceleration-20260604.md)
- [Reading Jiangzijun on DSpark](../08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [ESS and latent-cache offload](01-ess-latent-cache-offload.md)
- [Reading the ESS experiments](02-ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Where does an SM fit in a GPU?](qa/gpu-sm-term.md)
- [How multi-token prediction fuses intermediate tokens](qa/mtp-fusion-scheme.md)
- [Is speculative decoding limited by memory or arithmetic?](qa/spec-decode-compute-vs-memory-bound.md)
- [Why speculative sampling preserves the target distribution](qa/spec-decode-rejection-sampling.md)
- [FP8 scaling and accumulation in V3](../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [HiSparse and the active KV set](06-v4-hisparse.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)
- [Verifying a draft in one batch](08-batch-verification.md)

## Sources

- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
- [deepseek-ai / DeepSeek-V4-Pro-DSpark](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-DSpark)
- [arXiv 2412.19437](https://arxiv.org/pdf/2412.19437)
- [arXiv 2211.17002](https://arxiv.org/abs/2211.17002)
- [arXiv 2202.01318](https://arxiv.org/abs/2202.01318)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.zhihu.com · 2054537823915619954](https://www.zhihu.com/question/2054255700407055156/answer/2054537823915619954)