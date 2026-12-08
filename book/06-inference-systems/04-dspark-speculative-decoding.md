# Speculative decoding and DSpark

> [← Atlas contents](../00-introduction/02-guide.md)

Running two models to generate a single answer sounds slower. At small batch sizes, the target model can spend much of each step reading its weights just to produce one token. If a cheaper model drafts several tokens ahead, the target can check them together while those weights are available. The payoff depends on how far into the draft the target gets before it disagrees.

## One round

Let the draft model propose $K$ tokens from its distribution $q$. The target scores each position under $p$ using the prefix leading up to it. Although it can compute those scores together, the decoder has to check the proposals in order.

Suppose the first two pass and the third fails. Keep the first two and sample a replacement for the third from the residual distribution. Everything after it assumed the rejected token was correct, so the decoder discards the rest. If all $K$ pass, the target gets to supply a bonus token. The rejection-sampling derivation shows why both paths preserve the target distribution.

![MTP speculative](figures/mtp-speculative.svg)

## What supplies the draft?

The simplest way to try this is to pair two models that share a vocabulary, such as GPT-2 small (124M) and XL (1.5B). In the atlas’s local vLLM run, pairing a 0.6B draft with Qwen3-4B gave about 2.4–2.9× speedup. Keep that setup in mind when you get to the DeepSeek-V4 numbers below. Those measurements ask how much traffic a production service can handle.

You can also train the draft modules alongside the main model. In multi-token prediction (MTP), each module combines the preceding hidden state with the embedding of the token in between. During training that token comes from the dataset. During drafting the previous module has to supply it. The modules can share the output head.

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

To see the trade-off, try drafting a function call. If you generate tokens one at a time, each guess can use the function name you just picked. DFlash proposes the whole block in parallel. When the network guesses the arguments, it can’t see which function name it just proposed, no matter how many layers you give it.

![DSpark speculative](figures/dspark-speculative.svg)

DSpark does the expensive feature computation in parallel, then lets a small Markov or recurrent head pass earlier guesses to later positions. In the function-call example, the head can adjust the arguments once it knows which name it proposed.

![DSpark semi ar draft](figures/dspark-semi-ar-draft.svg)

## Choose the verification length under load

How often does the sixth guess actually get used? Even a confident prediction there buys little if one of the first five usually fails. Estimate each position’s chance of acceptance given that all earlier ones passed, then check those estimates on held-out samples. Adding the prefix survival probabilities gives the expected number of accepted tokens. Compare that with the time your hardware takes to check each block length.

![DSpark confidence scheduler](figures/dspark-confidence-scheduler.svg)

On an idle server it may pay to check four to six candidates. When requests are queueing, the same slots could help another user start receiving tokens. That’s the choice the scheduler faces every time it extends a draft.

## Offline and online measurements

The Qwen3-4B offline comparison in the source reports improvements of 30.9% over Eagle3 and 16.3% over DFlash on its stated metric. The DeepSeek-V4 deployment comparison asks a different question. How much aggregate traffic can the service sustain while meeting a per-user generation-rate target?

For DeepSeek-V4-Flash, raising the per-user target from 80 to 120 tokens/s changes the reported throughput gain over MTP-1 from 51% to 661%. For DeepSeek-V4-Pro the gains are 52% at 35 tokens/s and 406% at 50 tokens/s.

Why do the percentages jump so much? Near its service limit, the baseline can admit very few requests while still meeting the higher target. Beating that baseline by a large factor tells you little about how fast one person’s answer will stream on an idle server.

## What to log

Record draft time, verification time, accepted length by position, cache rollback work, batch occupancy and the distribution of user-visible token rates. A fast draft with poorly calibrated suffixes can consume more target capacity than it saves. Compare the same sampler, workload and target checkpoint before attributing a difference to the draft model.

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