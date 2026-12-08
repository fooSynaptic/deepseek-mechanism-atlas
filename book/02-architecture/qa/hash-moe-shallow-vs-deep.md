# Why hash routing is concentrated in early layers

> [← Atlas contents](../../00-introduction/02-guide.md)

You know a token’s ID before the first transformer layer runs. If a fixed lookup maps that ID to experts, you can plan where to send the token before the layer has even computed a routing score.

![Hash MoE routing](../../04-model-generations/figures/v4/hash-moe-routing.svg)

Does that mean two occurrences of the same token get identical outputs? They visit the same experts, but each expert transforms a hidden vector that may already reflect different neighboring tokens.

Later layers have more evidence about the meaning of the token in context. A learned router can direct the same spelling to different experts in a mathematical derivation and in source code. Extending a fixed mapping through the whole network would discard that flexibility.

The relevant comparison holds the expert budget and numerical precision fixed while varying which layers use hashes. Quantizing a routed matrix to FP4 tests a separate hypothesis about memory traffic.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)