# Why KV blocks align at 128 tokens

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A compressor emits an entry after a complete run of consecutive positions.

$$
\text{KV for } m \text{ consecutive tokens} \;\xrightarrow{\;\text{compress}\;}\; 1 \text{ entry}
$$

CSA emits one entry per four tokens. HCA emits one per 128. Their smallest common boundary is

$$
\mathrm{lcm}(m,m') = \mathrm{lcm}(4,128) = 128
$$

At that boundary, 32 C4 entries and one HCA entry cover exactly the same input interval in their respective layers. A prefix allocator can move or share that span without splitting either representation.

$$
L = 128 \cdot q + r,\quad 0 \le r < 128
$$

## Follow a 130-token request

The first 128 tokens make a complete common span. Positions 129 and 130 are pending in both compression paths. At position 132 the first new C4 entry is ready, while HCA still has an incomplete block. The allocator can distinguish a completed entry from a fully aligned shareable group.

The local window advances at every position regardless of these boundaries. A separate state pool prevents frequent window updates from invalidating immutable shared records.

## Related notes

- [Mechanism questions](../../01-overview/qa/README.md)
- [How sliding-window attention fits beside compressed KV](v4-swa-sliding-window.md)
- [What is a tail buffer?](v4-tail-buffer.md)
- [Disk prefix caching in V4](../../06-inference-systems/07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../../06-inference-systems/06-v4-hisparse.md)
- [V4 KV layout](../../06-inference-systems/05-v4-kv-layout.md)
