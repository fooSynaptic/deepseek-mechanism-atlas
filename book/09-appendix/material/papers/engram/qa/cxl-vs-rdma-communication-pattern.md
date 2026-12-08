# How do CXL and RDMA reads differ?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

A CXL memory region can be mapped into the host address space. A CPU load issues a memory transaction. The controller, fabric and cache hierarchy determine when it completes. The host still has to make the row available to the GPU.

An RDMA read uses a registered region and a network adapter. Software posts a request, the adapter moves data and a completion signals when the buffer can be consumed. One-sided access saves remote CPU work, but queueing and completion still cost time.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

For many small, scattered rows, measure per-request latency and the cost of batching. For bulk transfers, compare sustained bandwidth and how many requests can stay in flight. A hybrid system can use either path to populate a local cache.