# Where do Engram rows live?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

The three levels in the pooling design describe placement across devices. They have different meanings from the L1 and L2 caches on a processor.

- **L1, GPU HBM.** Keep the active working set close to the transformer. Every byte reserved here competes with model weights, activations and KV state.
- **L2, host DRAM.** Cache reusable rows near the accelerator and stage transfers to the GPU.
- **L3, pooled CXL memory.** Share capacity across hosts and place infrequently visited rows in the larger pool.

![CXL hardware topology](../diagrams/engram-02b-cxl-hardware-topology.svg)

Imagine the GPU needs eight rows and seven are already on the device. If the eighth has to come from the pool, that last lookup can hold up the whole step. To estimate the delay, you need each tier’s hit rate and latency as well as the pool’s aggregate bandwidth.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

Multi-head hashing produces several addresses for one suffix. These addresses are available before the context gate runs. The original DRAM-offload design exploits that property with two tiers. Pooling adds a third.

![Multi head hash](../diagrams/engram-01d-multi-head-hash.svg)

## Sources

- [Paper · cxl-2603.10087](../src/cxl-2603.10087.pdf)