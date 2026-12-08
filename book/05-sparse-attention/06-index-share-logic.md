# Counting indexer calls

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Label a layer **F** when it computes a fresh top-k set and **S** when it shares the preceding Full layer's selection. The schedule lets us check the savings without relying on the name of a method.

![Index share fffs](figures/index-share-fffs.svg)

## Two four-layer examples

In **FFFS**, layers 1, 2 and 3 run independent indexers. Layer 4 reads layer 3's indices. Three of four calls remain, so the example saves **25%**.

In **FSSS**, layer 1 selects positions for all four layers. Only one call remains, so the schedule saves **75%**. The second schedule asks the same selection to remain useful over a longer distance. A real model can choose a nonuniform pattern.

## Reading the speedup

If the indexer accounts for fraction $p$ of elapsed time and reuse eliminates fraction $r$ of its work, a simple upper estimate is $1/(1-pr)$ before synchronization and storage overhead. Avoid multiplying the percentage of skipped calls directly by the original throughput.

Trace the chosen indices for each query and retain them until the last consuming layer. Check quality with and without reuse on the same input. ESS can operate on the resulting selected records independently. A dense MLA layer with no indexer has no such calls to skip.

## Related notes

- [Sparse attention reading guide](01-dsa-guide.md)
- [The three stages of a DSA layer](03-dsa-logic.md)
- [Lightning Indexer](04-lightning-indexer.md)
- [Engram and conditional memory](../07-engram/02-engram-series-overview.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [DeepSeek Sparse Attention](02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](05-index-share.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)

## Sources

- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)