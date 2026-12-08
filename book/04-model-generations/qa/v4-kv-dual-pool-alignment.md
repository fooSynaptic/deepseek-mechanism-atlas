# Why KV blocks align at 128 tokens

> [← Atlas contents](../../00-introduction/02-guide.md)

A key–value (KV) compressor emits an entry after a complete run of consecutive positions.

$$
\text{KV for } m \text{ consecutive tokens} \;\xrightarrow{\;\text{compress}\;}\; 1 \text{ entry}
$$

Compressed Sparse Attention (CSA) emits one entry per four tokens. Heavily Compressed Attention (HCA) emits one per 128. Their smallest common boundary is

$$
\mathrm{lcm}(m,m') = \mathrm{lcm}(4,128) = 128
$$

At that boundary, 32 CSA entries and one HCA entry cover exactly the same input interval in their respective layers. A prefix allocator can move or share that span without splitting either representation.

$$
L = 128 \cdot q + r,\quad 0 \le r < 128
$$

## Follow a 130-token request

The first 128 tokens make a complete common span. Positions 129 and 130 are pending in both compression paths. At position 132 the first new CSA entry is ready, while HCA still has an incomplete block. The allocator can distinguish a completed entry from a fully aligned shareable group.

The local window advances at every position regardless of these boundaries. A separate state pool prevents frequent window updates from invalidating immutable shared records.