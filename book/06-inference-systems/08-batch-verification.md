# Verifying a draft in one batch

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Suppose the accepted prompt ends at position $t$. A draft model proposes the next four tokens. The target needs a different conditional distribution for each position. How can a single forward pass compute all four?

## Shift the alignment by one

Append the proposed tokens to the accepted prefix. The causal mask permits each position to read only its predecessors and itself. The logits at the final prompt position predict the first proposal. The logits produced after the first proposal predict the second. Continue this alignment through the block. The final position supplies the distribution for a possible bonus token.

Each row of the attention computation has its own valid prefix. Matrix multiplication can evaluate all those rows together because the draft has supplied the inputs. Sampling a fresh sequence from the target would still be sequential.

## Commit only the accepted prefix

If the third proposal fails, keep the first two. Discard the cached states for the rejected suffix, sample the correction and start the next round from the corrected sequence. The fourth target distribution was conditioned on the rejected third token, so reusing it would change the result.

Greedy verification compares the target's choice at each step. Stochastic verification uses the probability ratio and residual distribution. The same batched alignment supports either policy.

## Related notes

- [Speculative decoding and DSpark](04-dspark-speculative-decoding.md)