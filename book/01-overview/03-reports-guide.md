# Technical reports and reading paths

> [← Atlas contents](../00-introduction/02-guide.md)

Choose a question to follow across releases.

- [How did the architecture change?](05-deepseek-algorithm-line.md) Follow dense attention, latent KV compression, routing and sparse selection.
- [What has to move through memory?](06-deepseek-infra-line.md) Trace the weights, cached state and draft tokens that determine serving cost.
- [Which experts receive a token?](07-deepseek-moe-line.md) Compare routing scores, balancing and dispatch.
- [What happens between model calls?](../10-agent-runtime/01-ds-harness.md) Follow an agent session through the runtime.

For a single example that runs from input to output, start with the [architecture overview](01-deepseek-version-lineage-20260625.md). If you’re trying to interpret a speedup, the [decoding experiments](../06-inference-systems/04-dspark-speculative-decoding.md) explain why a local Qwen run and a production service can give very different answers. The commentary chapters cover the external analyses behind these comparisons.

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)