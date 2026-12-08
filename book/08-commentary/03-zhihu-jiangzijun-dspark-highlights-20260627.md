# Reading Jiangzijun on DSpark

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

## What buys a speedup?

In a simple serial model, each round pays for K draft steps and one target verification. The return is the accepted prefix plus one token from the target. This estimate assumes that verification costs roughly one target step.

$$
S_{\uparrow} = \frac{\bigl(\mathbb{E}[N_{\mathrm{acc}}] + 1\bigr)\,\tau_p}{K\,\tau_q + \tau_p}
$$

## A parallel backbone and a sequential head

DSpark prepares features for several future positions in parallel. A small head then conditions each proposal on the token sampled immediately before it. This limits the sequential work while retaining a dependency that independent predictions lose.

$$
E = \{e_{t+1}, \ldots, e_{t+K}\} = \mathrm{DFlashBackbone}(h_t^p)
$$

$$
\tilde{e}_{t+i} = g_\theta\bigl(e_{t+i},\, \mathrm{Embed}(\hat{x}_{t+i-1})\bigr), \quad
\hat{q}_i = \mathrm{softmax}(W_{\mathrm{lm}}\tilde{e}_{t+i})
$$

![DSpark semi ar draft](../06-inference-systems/figures/dspark-semi-ar-draft.svg)

## Choosing a verification length

Under a batch latency limit, an engine can allocate more verification slots to requests whose next proposals are likely to survive. The scheduler must respect the prefix constraint. A correct proposal after the first rejection cannot extend the accepted prefix.

$$
\max_{L_1,\ldots,L_B} \sum_{j=1}^{B}\sum_{i=1}^{L_j} \tilde{c}_{t+i}^{(j)}
\quad \text{s.t.}\quad
\mathrm{Latency}\bigl(\mathrm{BatchConfig}(L_1,\ldots,L_B)\bigr) \le \mathrm{SLA}
$$

![DSpark confidence scheduler](../06-inference-systems/figures/dspark-confidence-scheduler.svg)

Truncating verification may save little draft work if the backbone already produced the full block. A verification length of one still incurs a draft and a check. Measure the two stages separately.

## How MTP incorporates an intermediate token

A prediction module combines the preceding hidden state and the next token embedding. During training, that token comes from the reference sequence. During drafting, the preceding proposal supplies it.

$$
h_t^{\prime(k)} = M_k\bigl[\,\mathrm{RMSNorm}(h_t^{(k-1)})\ ;\ \mathrm{RMSNorm}(\mathrm{Emb}(x_{t+k}))\,\bigr], \quad
h_t^{(k)} = \mathrm{TRM}_k(h_t^{\prime(k)}), \quad
P(x_{t+k+1}) = \mathrm{softmax}\bigl(\mathrm{OutHead}(h_t^{(k)})\bigr)
$$

![MTP fusion scheme](../06-inference-systems/figures/mtp-fusion-scheme.svg)

![MTP draft chain depth](../06-inference-systems/figures/mtp-draft-chain-depth.svg)

Joint training adds a weighted loss at each prediction depth.

$$
\mathcal{L}_{\mathrm{total}} = \mathcal{L}_{\mathrm{main}} + \sum_{k=1}^{M} \lambda_k \mathcal{L}_{\mathrm{MTP}}^{(k)}
$$

![MTP speculative](../06-inference-systems/figures/mtp-speculative.svg)

## Which model changes?

Training an external draft against a frozen target changes the proposal distribution. Correct speculative sampling preserves the target distribution. Jointly training the base model and its MTP heads changes the target too. These setups answer different experimental questions.

![DSpark draft target parallel](figures/dspark-draft-target-parallel.svg)

## Related notes

- [Technical reports and reading paths](../01-overview/03-reports-guide.md)
- [Speculative decoding and DSpark](../06-inference-systems/04-dspark-speculative-decoding.md)
- [Where does an SM fit in a GPU?](../06-inference-systems/qa/gpu-sm-term.md)
- [How multi-token prediction fuses intermediate tokens](../06-inference-systems/qa/mtp-fusion-scheme.md)
- [Is speculative decoding limited by memory or arithmetic?](../06-inference-systems/qa/spec-decode-compute-vs-memory-bound.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)

## Sources

- [www.zhihu.com · GalAster](https://www.zhihu.com/people/GalAster)
- [www.zhihu.com · 2054537823915619954](https://www.zhihu.com/question/2054255700407055156/answer/2054537823915619954)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)