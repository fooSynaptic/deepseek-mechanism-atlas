# What is a tail buffer?

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

At a sequence length of 131, the last three tokens have not filled the next four-token CSA block. They also form the beginning of the next 128-token HCA block. The engine must keep their uncompressed information until each compressor can emit its next entry.

![V4 hetero KV](../../01-overview/figures/v4/v4-hetero-kv.svg)

## A record changes ownership

During prefill or decode, append the next token to the request's tail. Once the block reaches its required width, compress it, append the completed entry to the classical pool and begin a new tail. CSA can have one to three pending tokens. HCA can have up to 127.

A tail and a sliding window may cover some of the same positions. The window exists to supply recent exact attention. The tail exists to finish a compression block. They expire for different reasons.

When a prefix branches, each request must advance its own partial state. Completed immutable entries can still share storage, which is why the tail belongs with request state.

## Related notes

- [Compressed sparse attention and heavily compressed attention](../05-csa-hca-mixed-attention.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Why KV blocks align at 128 tokens](v4-kv-dual-pool-alignment.md)
- [Disk prefix caching in V4](../../06-inference-systems/07-v4-disk-prefix-cache.md)
- [V4 KV layout](../../06-inference-systems/05-v4-kv-layout.md)
