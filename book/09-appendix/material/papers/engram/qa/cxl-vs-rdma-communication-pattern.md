# How do CXL and RDMA reads differ?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

With Compute Express Link (CXL), the host can map pooled memory into its address space and read a row with an ordinary CPU load. How long that load takes depends on the controller, fabric and caches. The host still needs to get the row to the GPU.

With Remote Direct Memory Access (RDMA), software asks a network adapter to read from a registered region. The adapter transfers the bytes and signals when the buffer is ready. One-sided reads spare the remote CPU, though the local side still pays for queueing requests and processing completions.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

For many small, scattered rows, measure per-request latency and the cost of batching. For bulk transfers, compare sustained bandwidth and how many requests can stay in flight. A hybrid system can use either path to populate a local cache.