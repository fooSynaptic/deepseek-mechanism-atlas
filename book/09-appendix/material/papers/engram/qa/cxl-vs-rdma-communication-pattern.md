# How do CXL and RDMA reads differ?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A CXL memory region can be mapped into the host address space. A CPU load issues a memory transaction. The controller, fabric and cache hierarchy determine when it completes. The host still has to make the row available to the GPU.

An RDMA read uses a registered region and a network adapter. Software posts a request, the adapter moves data and a completion signals when the buffer can be consumed. One-sided access saves remote CPU work, but queueing and completion still cost time.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

For many small, scattered rows, measure per-request latency and the cost of batching. For bulk transfers, compare sustained bandwidth and how many requests can stay in flight. A hybrid system can use either path to populate a local cache.

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [Where do Engram rows live?](cxl-l1-l2-l3-memory-tiers.md)
- [How early can the host prefetch a row?](cxl-prefetch-window-cpu-gpu.md)
- [Why evaluate CXL for a short prefetch window?](cxl-why-cxl-not-rdma.md)
