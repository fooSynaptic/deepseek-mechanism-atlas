# DeepSeek-R1 是怎样训练出来的？

> [← 图谱首页](../00-introduction/02-guide.md)

只告诉模型答对了没有，它能学会多少推理？DeepSeek-R1-Zero 从 DeepSeek-V3-Base 开始，用强化学习（RL）做了这项实验。DeepSeek-R1 使用相同的基座，增加监督样本和最后的对齐阶段。读几份解答，差别就显出来了。

![从示范到推理策略的四个阶段](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-pipeline.svg)

## DeepSeek-R1-Zero

有标准解的任务用规则检查答案和格式，再用组相对策略优化（GRPO）比较同一题的多次尝试。训练越往后，模型越愿意写长解答、检查自己的工作，但有时也会中途换语言，或写得让人难以跟上。

![从 DeepSeek-V3-Base 出发的两条训练路径](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-branch.svg)

## DeepSeek-R1 的四个阶段

1. **冷启动。** 团队挑选、编辑并审核易读的推理过程，用来做监督微调。解答变好读了，但 AIME 2024 的分数从 DeepSeek-R1-Zero 的 71.0 降到了 59.3。
2. **推理强化学习。** 在正确性和格式之外，再奖励语言一致性。每题采样 16 份回答，学习率为 3 × 10⁻⁶。下一阶段的检查点在 AIME 上达到 73.3。
3. **拒绝采样与监督训练。** 从改进后的策略里筛出正确易读的解答，得到约 60 万条推理数据，再配上 20 万条写作、翻译和事实问答等通用数据。用这批样本重新微调基座后，分数达到 76.7。
4. **通用对齐。** 能核对答案的任务继续用验证器，开放式请求则加入偏好和安全反馈。最终模型在同一评测中达到 79.8。

![生成的答案怎样进入训练集？](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-refinement-chain.svg)

## 小模型能从中学到什么？

蒸馏让较小的 Qwen 和 Llama 模型学习强模型生成的样例。学生能学到长解法，不用重跑老师的整套强化学习。比较两条路线时，学生的主干和评测协议要一致，生成示范解答的成本也不能漏掉。

## 参考资料

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [论文 · deepseek-r1-2501.12948](../09-appendix/material/papers/deepseek-r1/src/deepseek-r1-2501.12948.pdf)
