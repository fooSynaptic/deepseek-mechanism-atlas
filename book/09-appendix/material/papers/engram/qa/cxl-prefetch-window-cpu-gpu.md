# How early can the host prefetch a row?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

At decode time the last sampled token completes several suffixes. The host can normalize the IDs, hash those suffixes and queue reads while the GPU starts the next forward pass. The gate still needs the hidden state at the destination layer.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

Count the layers completed before the first consumer. Under one-based numbering, a consumer at layer k leaves the following window.

$$
\text{window} = \sum_{i=1}^{k-1} t_{\mathrm{exec}}^{\mathrm{GPU}}(i)
$$

In a zero-based execution trace, count the actual preceding operations before comparing timestamps.

$$
h^{(0)} \xrightarrow{\text{Layer 0}} h^{(1)} \xrightarrow{\text{Layer 1}} h^{(2)} \xrightarrow{\text{Engram@2 + Attn + MoE}} \cdots
$$

![Multi head hash](../diagrams/engram-01d-multi-head-hash.svg)

A row that arrives early waits in a buffer. A late row stalls its consumer. Measure the time of the last required transfer, including staging and synchronization, against the time the GPU reaches that layer.

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [Where do Engram rows live?](cxl-l1-l2-l3-memory-tiers.md)
- [How do CXL and RDMA reads differ?](cxl-vs-rdma-communication-pattern.md)
- [Why evaluate CXL for a short prefetch window?](cxl-why-cxl-not-rdma.md)
