# Balancing expert load with a routing bias

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A busy expert makes its device finish late. Other devices wait at the next collective even if the batch uses little total compute. DeepSeek-V3 controls this imbalance by feeding measured load back into the next routing decision.

## Selection and weighting are separate

For token $t$, the router computes an affinity $s_{i,t}$ for each expert. Select the largest $K_r$ values of $s_{i,t}+b_i$. Once the indices are fixed, form the mixture weights from the original affinities of those experts. Changing $b_i$ can therefore change who wins without directly changing a winner's affinity.

![Aux loss free bias update](figures/aux-loss-free-bias-update.svg)

After a batch, count assignments. Subtract $\gamma$ from the bias of an overloaded expert and add it to an underused expert. The V3 report specifies $\gamma=0.001$ for the first 14.3T pretraining tokens. A large step responds quickly to imbalance but can send traffic back and forth between experts.

## Why keep a sequence loss?

Batch totals can look healthy while one long sequence sends almost every token to the same device. A small sequence-level term discourages this extreme. The distinction also explains the name *auxiliary-loss-free*. The primary batch controller updates a bias using counts. The training objective can still include a separate local safeguard.

## Reading the ablation

In the larger comparison in the V3 report, Pile test bits per byte fell from 0.656 to 0.652. BBH moved from 66.7 to 67.9, HumanEval from 40.2 to 46.3, GSM8K from 70.7 to 74.5 and MATH from 37.2 to 39.6. The smaller experiments comparing two batch-level strategies found similar validation losses. Balancing across a whole batch gives specialists room to focus on a domain within a particular sequence.

## Related notes

- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [From dense V1 to sparse V3](../01-overview/04-deepseek-v1-to-v3-lineage.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Model and mechanism index](../01-overview/02-versions-guide.md)
- [DeepSeekMoE](05-deepseek-moe.md)
- [Hash routing and FP4 experts](../04-model-generations/06-hash-moe-fp4.md)
- [The sequence-level balance loss](04-moe-sequence-wise-balance-loss.md)
- [Why hash routing is concentrated in early layers](qa/hash-moe-shallow-vs-deep.md)
- [Is the expert centroid a gate weight?](qa/moe-centroid-vs-gate-weight.md)
- [Expert parallelism and token dispatch](qa/moe-expert-parallel-ep.md)
- [Fine-grained expert segmentation](qa/moe-fine-grained-segmentation.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3](01-v3.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)