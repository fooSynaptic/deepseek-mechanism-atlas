# Technical reports and reading paths

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Choose a question to follow across releases.

- [How did the architecture change?](deepseek-algorithm-line.md) Follow dense attention, latent KV compression, routing and sparse selection.
- [What has to move through memory?](deepseek-infra-line.md) Trace the weights, cached state and draft tokens that determine serving cost.
- [Which experts receive a token?](deepseek-moe-line.md) Compare routing scores, balancing and dispatch.
- [What happens between model calls?](../versions/ds-harness.md) Follow an agent session through the runtime.

The [release history](deepseek-version-lineage-20260625.md) places these changes in order. The [local decoding measurements](spec-decode-draft-acceleration-20260604.md) describe one experimental setup. The commentary chapters give separate readings of external analyses.

## Related notes

- [A technical reading of V3, R1 and V3.2](raschka-technical-deepseek-v3-v32.md)
- [DeepSeek LLM (V1)](../versions/v1.md)
- [DeepSeek-V4.1-Flash](../versions/v4-1-flash.md)
- [Editorial audit of the series](deepseek-doc-series-audit-20260627.md)
- [From dense V1 to sparse V3](deepseek-v1-to-v3-lineage.md)
- [Model and mechanism index](../versions/README.md)
- [Reading Jiangzijun on DSpark](zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Reading Raschka on V3 through V3.2](raschka-technical-deepseek-v3-v32-highlights.md)
- [Speculative decoding and DSpark](../versions/dspark-speculative-decoding.md)

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
