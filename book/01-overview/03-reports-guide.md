# Technical reports and reading paths

> [← Atlas](../00-introduction/02-guide.md) · [Release history](01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Choose a question to follow across releases.

- [How did the architecture change?](05-deepseek-algorithm-line.md) Follow dense attention, latent KV compression, routing and sparse selection.
- [What has to move through memory?](06-deepseek-infra-line.md) Trace the weights, cached state and draft tokens that determine serving cost.
- [Which experts receive a token?](07-deepseek-moe-line.md) Compare routing scores, balancing and dispatch.
- [What happens between model calls?](../10-agent-runtime/01-ds-harness.md) Follow an agent session through the runtime.

The [release history](01-deepseek-version-lineage-20260625.md) places these changes in order. The [local decoding measurements](../06-inference-systems/03-spec-decode-draft-acceleration-20260604.md) describe one experimental setup. The commentary chapters give separate readings of external analyses.

## Related notes

- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [Editorial audit of the series](../09-appendix/02-deepseek-doc-series-audit-20260627.md)
- [From dense V1 to sparse V3](04-deepseek-v1-to-v3-lineage.md)
- [Model and mechanism index](02-versions-guide.md)
- [Reading Jiangzijun on DSpark](../08-commentary/03-zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Speculative decoding and DSpark](../06-inference-systems/04-dspark-speculative-decoding.md)

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)