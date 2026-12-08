# Counting indexer calls

> [← Atlas contents](../00-introduction/02-guide.md)

Label a layer **F** when it computes a fresh top-k set and **S** when it shares the preceding Full layer's selection. The schedule lets us check the savings without relying on the name of a method.

![Index share fffs](figures/index-share-fffs.svg)

## Two four-layer examples

In **FFFS**, layers 1, 2 and 3 run independent indexers. Layer 4 reads layer 3's indices. Three of four calls remain, so the example saves **25%**.

In **FSSS**, layer 1 selects positions for all four layers. Only one call remains, so the schedule saves **75%**. The second schedule asks the same selection to remain useful over a longer distance. A real model can choose a nonuniform pattern.

## Reading the speedup

If the indexer accounts for fraction $p$ of elapsed time and reuse eliminates fraction $r$ of its work, a simple upper estimate is $1/(1-pr)$ before synchronization and storage overhead. Avoid multiplying the percentage of skipped calls directly by the original throughput.

Trace the chosen indices for each query and retain them until the last consuming layer. Check quality with and without reuse on the same input. ESS can operate on the resulting selected records independently. A dense MLA layer with no indexer has no such calls to skip.

## Sources

- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)