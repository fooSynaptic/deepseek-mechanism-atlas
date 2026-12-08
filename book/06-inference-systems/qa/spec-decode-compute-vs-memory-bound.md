# Is speculative decoding limited by memory or arithmetic?

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A small decode batch may spend much of its time moving model weights from HBM. Verifying several candidate positions together reuses a weight tile across more rows. The extra arithmetic can fit into a pass that previously waited on memory.

## The draft has its own critical path

An autoregressive draft produces a token, embeds it and runs the next step. Even a small network can pay repeated launch and memory costs.

$$
\hat{x}_{t+1} \to \text{draft forward}_1 \to \hat{x}_{t+2} \to \text{draft forward}_2 \to \cdots \to \hat{x}_{t+K}
$$

A parallel backbone computes features for a block in one pass.

$$
E = \{e_{t+1}, \ldots, e_{t+K}\} = \mathrm{DFlashBackbone}(h_t^p)
$$

Later positions cannot see earlier guesses in that pass. DSpark adds a small sequential module to supply that dependency after the expensive parallel computation. Its arithmetic and memory behavior differ from repeatedly running the whole draft backbone.

## Estimate the break-even point

$$
S_{\uparrow} = \frac{\bigl(\mathbb{E}[N_{\mathrm{acc}}] + 1\bigr)\,\tau_p}{K\,\tau_q + \tau_p}
$$

The numerator is the time the target would spend emitting the expected accepted prefix plus one token. The denominator accounts for drafting and verification. Measure verification as a function of block size in a saturated batch. The assumption that verification costs one ordinary step becomes weaker as the target approaches its compute limit.

## Related notes

- [Reading Jiangzijun on DSpark](../../08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Speculative decoding and DSpark](../04-dspark-speculative-decoding.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Where does an SM fit in a GPU?](gpu-sm-term.md)
- [Why speculative sampling preserves the target distribution](spec-decode-rejection-sampling.md)

## Sources

- [deepseek-ai / DeepSpec · DSpark_paper.pdf](https://github.com/deepseek-ai/DeepSpec/blob/main/DSpark_paper.pdf)
