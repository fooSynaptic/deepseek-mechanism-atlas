# DeepSeek 稀疏注意力

> [← 图谱首页](../00-introduction/02-guide.md)

在长文里找细节时，你可能先扫一遍标题，再精读几个段落。DeepSeek 稀疏注意力（DeepSeek Sparse Attention，DSA）也把工作分成两步。轻量索引器挑出位置，多头潜在注意力（MLA）再判断每个入选位置该占多少权重。

![先扫描小索引，再读取大向量](figures/dsa-pipeline.svg)

## 一次查询的两笔开销

对于位置 $t$ 的查询，索引器读取每个可见位置 $s$ 的紧凑键。DeepSeek-V3.2 最多取排名靠前的 2,048 个位置，主注意力再收集对应的潜在向量。这里选的是**位置**，数量与注意力头数无关。

![稀疏注意力层的三个步骤](figures/dsa-three-stage.svg)

长度为 $L$ 的提示在预填充阶段仍要做 $O(L^2)$ 的索引打分，只是常数较小。若筛选预算固定为 $k$，主注意力的工作量就降为 $O(Lk)$。单步解码只扫描一行分数，最多为 $k$ 条记录计算主注意力。

## 部署时还能从哪里省？

扫描太慢，可以让 IndexCache 沿用前一层的结果，跳过一部分扫描。潜在向量挤满显存时，ESS 可以把低频记录放到主机上。这些改动都不影响前馈层每次选择的专家数。

## 参考资料

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
