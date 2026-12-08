# How sliding-window attention fits beside compressed KV

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A local window keeps recent keys and values at token resolution. In the 128-token example, adding a new token evicts the oldest visible token once the window is full. This caps local state per request even when global history grows to a million tokens.

![KV types core attention](../../04-model-generations/figures/kv-types-core-attention.svg)

## Three inputs to attention

The main query scores the exact local records and the relevant compressed history. The indexer has a different query and key space because it only has to rank candidates cheaply. A high indexer score admits a record for consideration. The main score determines its contribution.

A V3.2 selector works on token positions. A V4 CSA selector works on compressed blocks. HCA reads a shorter dense sequence. None of those mechanisms alone guarantees exact access to the recent suffix.

## A prefix hit

A matched compressed prefix can still lack the local window needed at its end. Full persistence restores it directly. Periodic snapshots shorten replay. A minimal store reconstructs the window. The right choice depends on the bytes read from storage and the time needed to rebuild the suffix.

## Related notes

- [A technical reading of V3, R1 and V3.2](../../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](../../04-model-generations/05-csa-hca-mixed-attention.md)
- [Manifold-constrained hyper-connections](../../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [The Birkhoff polytope](../../04-model-generations/qa/mhc-birkhoff-polytope.md)
- [Why KV blocks align at 128 tokens](v4-kv-dual-pool-alignment.md)
- [DeepSeek-V4.1-Flash](../../04-model-generations/03b-v4-1-flash.md)
- [Disk prefix caching in V4](../07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../06-v4-hisparse.md)
- [V4 KV layout](../05-v4-kv-layout.md)
