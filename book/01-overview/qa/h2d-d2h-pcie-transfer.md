# Host-to-device and device-to-host transfers

> [← Atlas contents](../../00-introduction/02-guide.md)

Follow a cached record between two workers. The prefill worker may copy it off the accelerator into host memory, a device-to-host (D2H) transfer. When the decode worker needs that record for attention, it may copy it back onto an accelerator, a host-to-device (H2D) transfer.

![H2d pipeline serial](../../06-inference-systems/figures/h2d-pipeline-serial.svg)

## A serial dependency

If attention waits for the indexer, then a copy, then the gather, all three latencies lie on the critical path. An asynchronous API lets the CPU continue submitting work. The GPU still has to wait for the required bytes unless there is independent computation to overlap with the copy.

## Small records change the result

A bandwidth number measured with one large contiguous buffer is a poor predictor of thousands of scattered 656-byte requests. Pinned memory, batching, GPU-driven address generation and reuse in an accelerator pool all change the effective rate. Measure useful bytes per second and the uncovered wait after overlap in each direction.

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)