# How sliding-window attention fits beside compressed KV

> [← Atlas contents](../../00-introduction/02-guide.md)

A local window keeps recent keys and values at token resolution. In the 128-token example, adding a new token evicts the oldest visible token once the window is full. This caps local state per request even when global history grows to a million tokens.

![KV types core attention](../figures/kv-types-core-attention.svg)

## Three inputs to attention

A high indexer score gets a record onto the shortlist. How much will it contribute? The main query decides that when it scores the selected history alongside the exact local records. The indexer can afford a cheaper query and key representation because it only has to rank candidates.

DeepSeek-V3.2 selects individual token positions. In DeepSeek-V4, Compressed Sparse Attention (CSA) selects four-token blocks, and Heavily Compressed Attention (HCA) reads all 128-token blocks. The local window gives the query direct access to recent tokens in either case.

## A prefix hit

Even if the server finds the entire compressed prefix in its cache, it may still need to rebuild the recent window. Saving the full window lets it resume immediately. Saving periodic snapshots lets it replay a shorter suffix. If you save only the compressed history, you’ll read fewer bytes but spend more time reconstructing local state.