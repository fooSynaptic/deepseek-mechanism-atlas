# Where do Engram rows live?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The three levels in the pooling design describe placement across devices. They have different meanings from the L1 and L2 caches on a processor.

- **L1, GPU HBM.** Keep the active working set close to the transformer. Every byte reserved here competes with model weights, activations and KV state.
- **L2, host DRAM.** Cache reusable rows near the accelerator and stage transfers to the GPU.
- **L3, pooled CXL memory.** Share capacity across hosts and place infrequently visited rows in the larger pool.

![CXL hardware topology](../diagrams/engram-02b-cxl-hardware-topology.svg)

A lookup can hit the GPU cache, hit local DRAM or require a trip to the pool. Estimate the hit rate and latency at each tier. A high aggregate bandwidth cannot guarantee that the last missing row arrives on time.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

Multi-head hashing produces several addresses for one suffix. These addresses are available before the context gate runs. The original DRAM-offload design exploits that property with two tiers. Pooling adds a third.

![Multi head hash](../diagrams/engram-01d-multi-head-hash.svg)

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [How early can the host prefetch a row?](cxl-prefetch-window-cpu-gpu.md)
- [How do CXL and RDMA reads differ?](cxl-vs-rdma-communication-pattern.md)

## Sources

- [Paper · cxl-2603.10087](../src/cxl-2603.10087.pdf)
