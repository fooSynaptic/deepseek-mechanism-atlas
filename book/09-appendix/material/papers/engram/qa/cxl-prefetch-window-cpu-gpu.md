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

A row that arrives early waits in a buffer. A late row stalls its consumer. Measure the time of the last required transfer, including staging and synchronization, against the time the GPU reaches that layer.