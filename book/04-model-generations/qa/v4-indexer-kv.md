# What does the DeepSeek-V4 indexer cache hold?

> [← Atlas contents](../../00-introduction/02-guide.md)

An indexer key is a compact vector used to score a candidate block. A main key–value (KV) entry is the payload used to compute attention. A top-k index is an address into that payload. The three objects have different widths and lifetimes.

In Compressed Sparse Attention (CSA), the indexer scores candidate keys against the query. The selector returns block indices. Core attention then fetches the corresponding compressed entries and combines the global result with local information. Offloading an inactive payload does not remove its key from the search problem.

DeepSeek-V4.1-Flash extends CSA with three ways to handle cached state in CSA2 (Full, Reindex and Reuse). A layer can borrow the underlying payload and still issue a new indexer query. Borrowing the resulting indices as well eliminates that ranking pass. The main attention query still belongs to the current layer.