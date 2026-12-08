# Is the expert centroid a gate weight?

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

For an expert $i$, the router takes a dot product between the incoming vector $u_t$ and a learned vector $e_i$. Collect one vector per row of a matrix $E$.

$$
s_{i,t} = \mathrm{Softmax}_i(u_t^\top e_i), \quad e_i = \text{centroid of routed expert } i \text{}
$$

![MoE routing centroid eq](../figures/v2/moe-routing-centroid-eq.png)

$$
u_t^\top e_i = (E u_t)_i
$$

In this notation the expert centroid is a row of the router's weight matrix. The term describes how tokens score against that direction. It does not require the training loop to compute a running arithmetic mean of assigned tokens.

Three quantities are easy to confuse. The vector $e_i$ is a trained parameter. The affinity $s_{i,t}$ depends on the current token. The mixture coefficient $g_{i,t}$ is the scalar that multiplies the selected expert's output. It can be zero even when the affinity is positive.

The original softmax formulation normalizes across experts. Later sigmoid routing and selection biases change how affinities become a selected set. The matrix-vector identity still holds before the nonlinearity.

## Related notes

- [Balancing expert load with a routing bias](../03-aux-loss-free-moe-routing.md)
- [DeepSeekMoE](../05-deepseek-moe.md)
- [Hash routing and FP4 experts](../../04-model-generations/06-hash-moe-fp4.md)
- [The sequence-level balance loss](../04-moe-sequence-wise-balance-loss.md)
- [Mechanism questions](README.md)
- [Why hash routing is concentrated in early layers](hash-moe-shallow-vs-deep.md)
- [Fine-grained expert segmentation](moe-fine-grained-segmentation.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
