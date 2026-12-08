# What does the V4 indexer cache hold?

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An indexer key is a compact vector used to score a candidate block. A main KV entry is the payload used to compute attention. A top-k index is an address into that payload. The three objects have different widths and lifetimes.

For CSA, a query first compares against candidate keys. The selector returns block indices. Core attention then fetches the corresponding compressed entries and combines the global result with local information. Offloading an inactive payload does not remove its key from the search problem.

This also explains the Full, Reindex and Reuse modes in CSA2. A layer can borrow the underlying payload and still issue a new indexer query. Borrowing the resulting indices as well eliminates that ranking pass. The main attention query still belongs to the current layer.

## Related notes

- [Lightning Indexer](../../05-sparse-attention/04-lightning-indexer.md)
- [Compressed sparse attention and heavily compressed attention](../05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../../05-sparse-attention/02-dsa-sparse-attention.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Host-to-device and device-to-host transfers](../../06-inference-systems/qa/h2d-d2h-pcie-transfer.md)
- [V4 KV layout](../../06-inference-systems/05-v4-kv-layout.md)
