# Editorial audit of the series

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The June 27, 2026 review traced links from the release history to the mechanism notes, question pages and supporting figures. It identified several places where the same calculation was explained in different chapters.

## Where the explanations belong

The FP8 note owns the scaling and accumulation discussion. The V3 chapter explains why precision matters for that release. Separate questions define MMA and work through partial-sum drift. The routing note owns the correction bias, while the sequence-level loss has its own derivation.

The review also connected the RL and DSA entry pages to the release history and linked the Engram reading guide to the reference implementation. For future changes, check the source wiki and the generated book independently. A valid Markdown path can still point to a chapter missing from the sidebar.

## Related notes

- [Contributor guide](../WIKI-INDEX.md)
- [Sparse attention reading guide](../dsa/README.md)
- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Counting indexer calls](../dsa/index-share-logic.md)
- [Engram reference implementation](../engram/README.md)
- [The algorithm path](deepseek-algorithm-line.md)
- [The infrastructure path](deepseek-infra-line.md)
- [DeepSeek LLM reading notes](deepseek-llm-v1-highlights.md)
- [The expert routing path](deepseek-moe-line.md)
- [Speculative decoding measurements](spec-decode-draft-acceleration-20260604.md)
- [Reinforcement learning notes](../rl/README.md)
- [When group-relative rewards lose information](../rl/optimize.md)
- [Model and mechanism index](../versions/README.md)
- [ESS and latent-cache offload](../versions/ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](../versions/index-share.md)
- [Mechanism questions](../versions/qa/README.md)
- [What does MMA mean in FP8 training?](../versions/qa/fp8-mma-term.md)
- [Why partial sums drift](../versions/qa/fp8-partial-sum-drift.md)
- [Host-to-device and device-to-host transfers](../versions/qa/h2d-d2h-pcie-transfer.md)
- [Reinforcement learning with verifiable rewards](../versions/rlvr.md)
- [DeepSeek LLM technical report](../versions/v1-technical-report.md)
- [DeepSeek LLM (V1)](../versions/v1.md)
- [FP8 scaling and accumulation in V3](../versions/v3-fp8-dynamic-quantization.md)
- [DeepSeek-V3](../versions/v3.md)
