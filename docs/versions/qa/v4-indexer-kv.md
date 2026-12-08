# What does the V4 indexer cache hold?

> [← Atlas](../../README.md) · [Release history](../../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An indexer key is a compact vector used to score a candidate block. A main KV entry is the payload used to compute attention. A top-k index is an address into that payload. The three objects have different widths and lifetimes.

For CSA, a query first compares against candidate keys. The selector returns block indices. Core attention then fetches the corresponding compressed entries and combines the global result with local information. Offloading an inactive payload does not remove its key from the search problem.

This also explains the Full, Reindex and Reuse modes in CSA2. A layer can borrow the underlying payload and still issue a new indexer query. Borrowing the resulting indices as well eliminates that ranking pass. The main attention query still belongs to the current layer.

## Related notes

- [Lightning Indexer](../../dsa/lightning-indexer.md)
- [Compressed sparse attention and heavily compressed attention](../csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../dsa-sparse-attention.md)
- [Mechanism questions](README.md)
- [Host-to-device and device-to-host transfers](h2d-d2h-pcie-transfer.md)
- [V4 KV layout](../v4-kv-layout.md)
