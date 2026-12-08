# 跟着 Raschka 读 DeepSeek-V3 到 DeepSeek-V3.2

> [← 图谱首页](../00-introduction/02-guide.md)

Sebastian Raschka 把发布时间交错的两条线拆开来讲。一条讲模型怎样学会推理，另一条讲系统怎样读更长的历史。

- DeepSeek-V3 提供了 DeepSeek-R1 沿用的潜在注意力和专家架构。
- DeepSeek-R1 擅长展开多步推理。到了 DeepSeek-V3.1，同一份权重就能处理直接回答和深度推理两类请求。
- DeepSeek-V3.2-Exp 引入稀疏选择，让读者有机会单独观察这项变化。
- DeepSeekMath-V2 探讨怎样验证证明。DeepSeek-V3.2 则把训练扩展到更多推理和智能体任务。

做比较时，除了模型大小，还得对齐推理预算和可用工具。同样一道题，允许写得更长，就意味着模型可以花更多计算时间。

## 参考资料

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
