# Is the expert centroid a gate weight?

> [← Atlas contents](../../00-introduction/02-guide.md)

For an expert $i$, the router takes a dot product between the incoming vector $u_t$ and a learned vector $e_i$. Collect one vector per row of a matrix $E$.

$$
s_{i,t} = \mathrm{Softmax}_i(u_t^\top e_i), \quad e_i = \text{centroid of routed expert } i \text{}
$$

![Computing a token’s affinity for an expert](../figures/v2/moe-routing-centroid-eq.png)

$$
u_t^\top e_i = (E u_t)_i
$$

In this notation the expert centroid is a row of the router's weight matrix. The term describes how tokens score against that direction. It does not require the training loop to compute a running arithmetic mean of assigned tokens.

Three quantities are easy to confuse. The vector $e_i$ is a trained parameter. The affinity $s_{i,t}$ depends on the current token. The mixture coefficient $g_{i,t}$ is the scalar that multiplies the selected expert's output. It can be zero even when the affinity is positive.

The original softmax formulation normalizes across experts. Later sigmoid routing and selection biases change how affinities become a selected set. The matrix-vector identity still holds before the nonlinearity.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)