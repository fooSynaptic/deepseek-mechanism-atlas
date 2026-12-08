# Technical reports and reading paths

> [← Atlas contents](../README.md)

Choose a question to follow across releases.

- [How did the architecture change?](deepseek-algorithm-line.md) Follow dense attention, latent KV compression, routing and sparse selection.
- [What has to move through memory?](deepseek-infra-line.md) Trace the weights, cached state and draft tokens that determine serving cost.
- [Which experts receive a token?](deepseek-moe-line.md) Compare routing scores, balancing and dispatch.
- [What happens between model calls?](../versions/ds-harness.md) Follow an agent session through the runtime.

The [architecture overview](deepseek-version-lineage-20260625.md) follows a request from input to output. The [decoding experiments](../versions/dspark-speculative-decoding.md) distinguish a local Qwen test from production measurements. The commentary chapters give separate readings of external analyses.

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
