# Counting indexer calls

> [← Atlas contents](../00-introduction/02-guide.md)

In the diagram, **F** means the layer picks a fresh top-k set. **S** means it borrows the selection from the most recent F layer. Count the Fs in each row to see how often the indexer runs.

![Index share fffs](figures/index-share-fffs.svg)

## Two four-layer examples

In **FFFS**, layers 1, 2 and 3 run independent indexers. Layer 4 reads layer 3's indices. Three of four calls remain, so the example saves **25%**.

With **FSSS**, one call covers all four layers, saving **75%** of the calls. The catch is that the positions layer 1 picked still have to be useful in layer 4. If that’s true in only part of the network, you can vary the schedule with depth.

## Reading the speedup

Why doesn’t skipping 75% of the calls make the model four times as fast? Only part of each step goes to the indexer. If it takes a fraction $p$ of the total time and reuse removes a fraction $r$ of that work, the best you can expect before synchronization and storage costs is about $1/(1-pr)$.

Trace the chosen indices for each query and retain them until the last consuming layer. Check quality with and without reuse on the same input. ESS can operate on the resulting selected records independently. A dense MLA layer with no indexer has no such calls to skip.

## Sources

- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)