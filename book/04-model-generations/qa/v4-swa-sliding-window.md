# How sliding-window attention fits beside compressed KV

> [← Atlas contents](../../00-introduction/02-guide.md)

A local window keeps recent keys and values at token resolution. In the 128-token example, adding a new token evicts the oldest visible token once the window is full. This caps local state per request even when global history grows to a million tokens.

![KV types core attention](../figures/kv-types-core-attention.svg)

## Three inputs to attention

The main query scores the exact local records and the relevant compressed history. The indexer has a different query and key space because it only has to rank candidates cheaply. A high indexer score admits a record for consideration. The main score determines its contribution.

DeepSeek-V3.2 selects individual token positions. In DeepSeek-V4, Compressed Sparse Attention (CSA) selects four-token blocks, and Heavily Compressed Attention (HCA) reads all 128-token blocks. The local window gives the query direct access to recent tokens in either case.

## A prefix hit

A matched compressed prefix can still lack the local window needed at its end. Full persistence restores it directly. Periodic snapshots shorten replay. A minimal store reconstructs the window. The right choice depends on the bytes read from storage and the time needed to rebuild the suffix.