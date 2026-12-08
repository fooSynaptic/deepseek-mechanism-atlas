# Thinking with Visual Primitives

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A phrase like “the second object on the left” can refer to several regions in a crowded scene. The paper lets the model emit a point or bounding box inside its reasoning trace. A later step can then refer to a precise location.

## Following an image into the cache

DeepSeek-ViT encodes 14 × 14 patches at variable resolutions. A spatial merger packs each 3 × 3 group along the channel dimension, producing one language-model token per nine patches. V4-Flash can compress those tokens again in its attention cache.

![2 architecture pipeline](../figures/papers/thinking-with-visual-primitives/fig-2-architecture-pipeline.png)

For an image with 2,916 patch tokens, the merger produces 324 tokens and fourfold compression leaves 81 compressed entries. Local attention has its own state, so these counts describe different stages of the pipeline.

## Learning to point

Grounding data teaches the correspondence between coordinates and regions. In counting tasks, a sequence of point predictions makes omissions and duplicates easier to locate than a single final number.

![3 cold start counting](../figures/papers/thinking-with-visual-primitives/fig-3-cold-start-counting.png)

## Reading the results

The token-efficiency figure estimates 361 model tokens and about 90 compressed entries for an 800 × 800 input. Compare the same input resolution and the same point in the pipeline when reading across systems.

![1 token efficiency](../figures/papers/thinking-with-visual-primitives/fig-1-token-efficiency.png)

The paper reports 88.7 exact match on fine-grained counting, 85.3 on MIHBench and 69.4 on SpatialMQA. Maze navigation and path tracing score 66.9 and 56.7. Those tasks require a sequence of spatial decisions, so a well-grounded starting point still leaves room for errors along the path.

![1 benchmark](../figures/papers/thinking-with-visual-primitives/table-1-benchmark.png)

## Related notes

- [Compressed sparse attention and heavily compressed attention](../versions/csa-hca-mixed-attention.md)
- [DeepSeek-V4.1-Flash](../versions/v4-1-flash.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [Paper · Thinking with Visual Primitives](./Thinking_with_Visual_Primitives.pdf)
