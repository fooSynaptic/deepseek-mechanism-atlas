# Host-to-device and device-to-host transfers

> [← Atlas](../../README.md) · [Release history](../../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

H2D moves bytes from host memory toward the accelerator. D2H moves them back. In a disaggregated serving system a prefill worker may export state while a decode worker fetches the entries needed for its next attention operation.

![H2d pipeline serial](../figures/h2d-pipeline-serial.svg)

## A serial dependency

If attention waits for the indexer, then a copy, then the gather, all three latencies lie on the critical path. An asynchronous API lets the CPU continue submitting work. The GPU still has to wait for the required bytes unless there is independent computation to overlap with the copy.

## Small records change the result

A bandwidth number measured with one large contiguous buffer is a poor predictor of thousands of scattered 656-byte requests. Pinned memory, batching, GPU-driven address generation and reuse in an accelerator pool all change the effective rate. Measure useful bytes per second and the uncovered wait after overlap in each direction.

## Related notes

- [ESS and latent-cache offload](../ess-latent-cache-offload.md)
- [Reading the ESS experiments](../ess-paper-highlights.md)
- [Mechanism questions](README.md)
- [What does the V4 indexer cache hold?](v4-indexer-kv.md)

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
