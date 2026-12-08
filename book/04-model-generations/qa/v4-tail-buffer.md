# What is a tail buffer?

> [← Atlas contents](../../00-introduction/02-guide.md)

Consider a request with 131 tokens. Compressed Sparse Attention (CSA) has finished 32 four-token blocks. Heavily Compressed Attention (HCA) has finished one 128-token block. The last three tokens start a new block in each layer. The engine keeps them in a tail buffer until each block is complete.

![Compressed and local KV records in DeepSeek-V4](../../01-overview/figures/v4/v4-hetero-kv.svg)

## A record changes ownership

During prefill or decode, append the next token to the request's tail. Once the block reaches its required width, compress it, append the completed entry to the classical pool and begin a new tail. CSA can have one to three pending tokens. HCA can have up to 127.

A tail and a sliding window may cover some of the same positions. The window exists to supply recent exact attention. The tail exists to finish a compression block. They expire for different reasons.

When a prefix branches, each request must advance its own partial state. Completed immutable entries can still share storage, which is why the tail belongs with request state.