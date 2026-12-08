# 沿着推理系统读

> [← 图谱首页](../00-introduction/02-guide.md)

长提示把显存挤满时，先算清每轮解码结束后还要留下多少字节。[多头潜在注意力（MLA）](../02-architecture/02-mla-latent-attention.md)缩小了每条历史记录。想知道哪些记录可以搬出显卡，可以接着看 [DeepSeek 稀疏注意力（DSA）](../05-sparse-attention/02-dsa-sparse-attention.md)怎样选位置，以及 [ESS](../06-inference-systems/01-ess-latent-cache-offload.md) 如何分开存放小索引和大记录。

读到 [DeepSeek-V4](../06-inference-systems/05-v4-kv-layout.md) 时，把滑动窗口、压缩历史、索引键和尚未凑齐的压缩组分别计入预算。[HiSparse](../06-inference-systems/06-v4-hisparse.md) 管理当前需要留在显存里的数据。如果多个请求的前缀完全一致，[磁盘前缀缓存](../06-inference-systems/07-v4-disk-prefix-cache.md)还能让后续请求复用之前的计算。

最后，数一数[投机解码](../06-inference-systems/04-dspark-speculative-decoding.md)每秒实际交付多少词元。少调用几次目标模型节省的时间，得先抵过起草、验证和额外搬运缓存的成本。

## 参考资料

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
