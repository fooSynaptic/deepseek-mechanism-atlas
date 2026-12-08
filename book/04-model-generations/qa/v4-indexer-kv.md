# What does the DeepSeek-V4 indexer cache hold?

> [← Atlas contents](../../00-introduction/02-guide.md)

When the indexer returns block 37, it has handed attention an address. It picked that address by scoring a compact **key**. Attention still has to fetch the larger **key–value (KV) entry** stored there. The key, the index and the entry take up different amounts of space and stay useful for different lengths of time.

In Compressed Sparse Attention (CSA), the indexer scores candidate keys against the query and returns the top-k block indices. Main attention fetches those compressed entries and combines the result with local context. Even if you move a rarely used entry off the GPU, its key has to stay available for the next search.

DeepSeek-V4.1-Flash uses that distinction in CSA2. A **Full** layer builds the cache and selects entries. **Reindex** keeps the cached entries and keys but runs a fresh search. **Reuse** also keeps the previous indices, so it can skip the search entirely. In all three modes, the layer still computes its own main attention query.