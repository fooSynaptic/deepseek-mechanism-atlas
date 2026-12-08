# Editorial audit of the series

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The June 27, 2026 review traced links from the release history to the mechanism notes, question pages and supporting figures. It identified several places where the same calculation was explained in different chapters.

## Where the explanations belong

The FP8 note owns the scaling and accumulation discussion. The V3 chapter explains why precision matters for that release. Separate questions define MMA and work through partial-sum drift. The routing note owns the correction bias, while the sequence-level loss has its own derivation.

The review also connected the RL and DSA entry pages to the release history and linked the Engram reading guide to the reference implementation. For future changes, check the source wiki and the generated book independently. A valid Markdown path can still point to a chapter missing from the sidebar.

## Related notes

- [Contributor guide](01-wiki-index.md)
- [Sparse attention reading guide](../05-sparse-attention/01-dsa-guide.md)
- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [Engram reference implementation](../07-engram/01-engram-guide.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [DeepSeek LLM reading notes](../04-model-generations/00-v1.md)
- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [Speculative decoding measurements](../06-inference-systems/03-spec-decode-draft-acceleration-20260604.md)
- [Reinforcement learning notes](../03-post-training-and-r1/03-rl-guide.md)
- [When group-relative rewards lose information](../03-post-training-and-r1/04-optimize.md)
- [Model and mechanism index](../01-overview/02-versions-guide.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Mechanism questions](../01-overview/qa/README.md)
- [What does MMA mean in FP8 training?](../02-architecture/qa/fp8-mma-term.md)
- [Why partial sums drift](../02-architecture/qa/fp8-partial-sum-drift.md)
- [Host-to-device and device-to-host transfers](../06-inference-systems/qa/h2d-d2h-pcie-transfer.md)
- [Reinforcement learning with verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- [DeepSeek LLM technical report](../04-model-generations/00-v1-technical-report.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [FP8 scaling and accumulation in V3](../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)