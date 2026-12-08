# How multi-token prediction fuses intermediate tokens

> [← Atlas contents](../../00-introduction/02-guide.md)

Suppose the main model has read through position $t$ and you want it to predict token $t+2$. What do you feed it for $t+1$? Each depth of multi-token prediction (MTP) combines the previous hidden state with an embedding of that intermediate token.

![MTP fusion scheme](../figures/mtp-fusion-scheme.svg)

## One additional depth

Normalize the previous hidden state and the embedding of the intermediate token. Concatenate them and project back to the hidden width. A transformer block processes the result.

$$
h_t^{\prime(k)} = M_k\bigl[\,\mathrm{RMSNorm}(h_t^{(k-1)})\ ;\ \mathrm{RMSNorm}(\mathrm{Emb}(x_{t+k}))\,\bigr]
$$

$$
h_t^{(k)} = \mathrm{TRM}_k(h_t^{\prime(k)}), \qquad
P(x_{t+k+1}\mid x_{1:t}) = \mathrm{softmax}\bigl(\mathrm{OutHead}(h_t^{(k)})\bigr)
$$

The shared output head reads the new state. Each depth contributes its own future-token loss during training.

$$
\mathcal{L}_{\mathrm{total}} = \mathcal{L}_{\mathrm{main}} + \sum_{k=1}^{M} \lambda_k \mathcal{L}_{\mathrm{MTP}}^{(k)}
$$

![MTP draft chain depth](../figures/mtp-draft-chain-depth.svg)

## Training and inference use different inputs

During training the target sequence supplies the intermediate embeddings. During generation a draft step must embed the previous proposal. A deeper proposal therefore passes through a longer chain of small modules even though the main backbone ran once.

![MTP speculative](../figures/mtp-speculative.svg)

The target verifies the proposed prefix together. If verification rejects an early proposal, later proposals depend on the wrong prefix and must be discarded. The useful depth depends on the draft cost and the probability that each position survives.

## Sources

- [arXiv 2412.19437](https://arxiv.org/pdf/2412.19437)