# How early can the host prefetch a row?

> [← Atlas contents](../../../../../00-introduction/02-guide.md)

At decode time the last sampled token completes several suffixes. The host can normalize the IDs, hash those suffixes and queue reads while the GPU starts the next forward pass. The gate still needs the hidden state at the destination layer.

![CXL cache access](../diagrams/engram-02c-cxl-cache-access.svg)

Count the layers completed before the first consumer. Under one-based numbering, a consumer at layer k leaves the following window.

$$
\text{window} = \sum_{i=1}^{k-1} t_{\mathrm{exec}}^{\mathrm{GPU}}(i)
$$

In a zero-based execution trace, count the actual preceding operations before comparing timestamps.

$$
h^{(0)} \xrightarrow{\text{Layer 0}} h^{(1)} \xrightarrow{\text{Layer 1}} h^{(2)} \xrightarrow{\text{Engram@2 + Attn + MoE}} \cdots
$$

![Multi head hash](../diagrams/engram-01d-multi-head-hash.svg)

The deadline is the moment the GPU reaches the layer that needs the rows. Early arrivals can wait in a buffer, but one late row stalls the layer. Compare that deadline with the last transfer to finish, including staging and synchronization.