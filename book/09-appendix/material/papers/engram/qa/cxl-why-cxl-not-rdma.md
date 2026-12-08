# Why evaluate CXL for a short prefetch window?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

Imagine a lookup that finishes just after the GPU reaches the first memory layer. Every microsecond it runs late adds a microsecond to decoding. How much time did the lookup have?

$$
L_{\mathrm{pool}}(N_{\mathrm{token}}, S_{\mathrm{layer}}) < \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

For the Qwen3-32B example, dividing a 3.6 ms step by 64 layers gives roughly 56 microseconds per layer. With one preceding layer, that is the approximate budget for a pool miss. Real layers vary, so use a trace to check the estimate.

$$
L_{\mathrm{pool}} < t_{\mathrm{exec}}(1) + \cdots + t_{\mathrm{exec}}(k-1) = \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

The workload includes scattered reads of roughly 320 bytes. Posting and retiring many independent network operations can consume a substantial part of the window. The evaluated CXL path supports direct host loads and can overlap many of them. RDMA remains useful for transfers large enough to amortize its fixed costs. Compare tail latency at the intended concurrency before choosing a transport.