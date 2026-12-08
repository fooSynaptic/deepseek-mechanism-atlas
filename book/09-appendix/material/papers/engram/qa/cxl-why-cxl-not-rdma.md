# Why evaluate CXL for a short prefetch window?

> [← Atlas](../../../../../00-introduction/02-guide.md) · [Release history](../../../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The design has a deadline. Once the GPU reaches the first memory layer, any outstanding fetch adds directly to decode latency.

$$
L_{\mathrm{pool}}(N_{\mathrm{token}}, S_{\mathrm{layer}}) < \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

For the Qwen3-32B example, dividing a 3.6 ms step by 64 layers gives roughly 56 microseconds per layer. With one preceding layer, that is the approximate budget for a pool miss. Real layers vary, so use a trace to check the estimate.

$$
L_{\mathrm{pool}} < t_{\mathrm{exec}}(1) + \cdots + t_{\mathrm{exec}}(k-1) = \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

The workload includes scattered reads of roughly 320 bytes. Posting and retiring many independent network operations can consume a substantial part of the window. The evaluated CXL path supports direct host loads and can overlap many of them. RDMA remains useful for transfers large enough to amortize its fixed costs. Compare tail latency at the intended concurrency before choosing a transport.

## Related notes

- [Engram and conditional memory](../../../../../07-engram/02-engram-series-overview.md)
- [Questions about Engram](README.md)
- [How early can the host prefetch a row?](cxl-prefetch-window-cpu-gpu.md)
- [How do CXL and RDMA reads differ?](cxl-vs-rdma-communication-pattern.md)
