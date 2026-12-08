# What is a tail buffer?

> [← Atlas contents](../../00-introduction/02-guide.md)

Pause a request at token 131. Compressed Sparse Attention (CSA) has written 32 four-token blocks, and Heavily Compressed Attention (HCA) has written one 128-token block. Where do tokens 129 through 131 go? Neither compressor has enough tokens to write another entry yet, so each keeps those three in a tail buffer.

![Compressed and local KV records in DeepSeek-V4](../../01-overview/figures/v4/v4-hetero-kv.svg)

## A record changes ownership

When token 132 arrives, CSA can compress the four waiting tokens, append the result to the classical pool and clear its tail. HCA now has just four of the 128 tokens it needs. The same rule applies during prefill and decoding, leaving at most three pending tokens for CSA and 127 for HCA.

Token 129 may still be in the sliding window even after CSA has cleared its tail. The window keeps recent tokens available for exact attention until they age out. The tail only needs to keep them until their block is complete.

When a prefix branches, each request must advance its own partial state. Completed immutable entries can still share storage, which is why the tail belongs with request state.