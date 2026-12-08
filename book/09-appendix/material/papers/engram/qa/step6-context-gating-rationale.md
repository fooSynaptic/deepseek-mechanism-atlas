# Why gate a row after retrieving it?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The first five steps depend on a short suffix. The same suffix can occur in unrelated passages, and two suffixes can share a hash bucket. The lookup alone cannot resolve either ambiguity.

$$
e_t = \Big\Vert_{n,k} E_{n,k}[\varphi_{n,k}(g_{t,n})]
$$

![Forward dataflow](../diagrams/engram-01c-forward-dataflow.svg)

The gate compares a projected memory key with the hidden state, which already reflects a wider context. A sigmoid scales the retrieved value before the local convolution.

$$
\alpha_t = \sigma\left(\frac{\mathrm{RMSNorm}(h_t)^{\top} \mathrm{RMSNorm}(k_t)}{\sqrt{d}}\right), \quad \tilde{v}_t = \alpha_t \cdot v_t
$$

The address can therefore be computed early while the decision to use the row waits for the hidden state.

$$
\alpha_t = f\bigl(h_t,\; k_t(e_t(g_{t,\cdot}))\bigr)
$$

Removing the gate would inject even an irrelevant or colliding row at full strength. A useful ablation tracks both task loss and gate values for frequent, rare and deliberately ambiguous suffixes.

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [Counting the taps of a dilated causal convolution](step7-short-conv-receptive-field.md)
