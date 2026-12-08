# Verifying a draft in one batch

> [← Atlas contents](../00-introduction/02-guide.md)

Suppose the accepted prompt ends at position $t$. A draft model proposes the next four tokens. The target needs a different conditional distribution for each position. How can a single forward pass compute all four?

## Shift the alignment by one

Append all four guesses to the prompt. The last prompt position gives the scores for guess one. The position holding guess one gives the scores for guess two, and so on. Because the causal mask hides everything to the right of each position, the model can’t peek at the token it’s checking. The row for guess four gives the distribution for a possible bonus token.

Each row of the attention computation has its own valid prefix. Matrix multiplication can evaluate all those rows together because the draft has supplied the inputs. Sampling a fresh sequence from the target would still be sequential.

## Commit only the accepted prefix

Say the third guess fails. We can keep the first two and sample a correction for the third. Why throw out the fourth even if it looked good? The target scored it assuming the rejected third token was already in the sequence. Once that assumption changes, the decoder must discard the cached states for that suffix and continue from the correction.

The row alignment stays the same whether you decode greedily or sample. What changes is how you judge each guess. Greedy decoding checks it against the target’s top choice, while stochastic decoding uses a probability ratio and samples from the residual distribution after a rejection.