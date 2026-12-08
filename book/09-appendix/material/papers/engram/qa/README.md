# Questions about Engram

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The hardware questions follow a row from its address on the host to its arrival on the GPU. The model questions follow that row through a context gate and a short causal convolution.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

![Forward dataflow](../diagrams/engram-01c-forward-dataflow.svg)

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Where do Engram rows live?](cxl-l1-l2-l3-memory-tiers.md)
- [How early can the host prefetch a row?](cxl-prefetch-window-cpu-gpu.md)
- [How do CXL and RDMA reads differ?](cxl-vs-rdma-communication-pattern.md)
- [Why evaluate CXL for a short prefetch window?](cxl-why-cxl-not-rdma.md)
- [Why gate a row after retrieving it?](step6-context-gating-rationale.md)
- [What changes when a convolution spans ten positions?](step7-rf10-train-infer-impact.md)
- [Counting the taps of a dilated causal convolution](step7-short-conv-receptive-field.md)
