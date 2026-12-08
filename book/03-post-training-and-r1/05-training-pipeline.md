# How DeepSeek-R1 was trained

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

DeepSeek-V3-Base is the starting point for both branches. R1-Zero asks how far reinforcement learning can take an existing base model. R1 adds supervision and a final alignment pass to make the reasoning useful across more tasks.

![R1 training pipeline](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-pipeline.svg)

## R1-Zero

A rule-based verifier checks answers to problems with known solutions and checks the response format. GRPO compares multiple completions for the same prompt. As training proceeds, longer solutions and self-checks appear. Some traces switch languages or become hard to read.

![R1 training branch](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-branch.svg)

## Four stages of R1

1. **Cold start.** Select readable reasoning traces, refine them and review them before supervised fine-tuning. On AIME 2024 the first development checkpoint scored 59.3, down from R1-Zero's 71.0. Readability and benchmark performance moved in different directions.
2. **Reasoning RL.** Combine correctness and formatting checks with a language-consistency reward. The reported setup samples 16 responses per problem at a learning rate of 3 × 10⁻⁶. The next checkpoint reached 73.3 on AIME.
3. **Rejection sampling and supervised training.** Retain correct, readable traces from the improved policy. Combine roughly 600,000 reasoning examples with 200,000 general examples, including writing, translation and factual questions. Fine-tune the base on this mixture. The resulting checkpoint reached 76.7.
4. **General alignment.** Keep verifiable rewards where answers can be checked. Use preference and safety signals for open-ended responses. The final model reached 79.8 on the same AIME evaluation.

![R1 refinement chain](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-refinement-chain.svg)

## What transfers to a smaller model?

Distillation trains smaller Qwen and Llama students on examples produced by the stronger model. A student can learn from a long solution without repeating the teacher's entire RL run. To compare the two approaches, hold the student backbone and evaluation protocol fixed and account for the cost of generating the traces.

## Related notes

- [Reinforcement learning notes](03-rl-guide.md)
- [When group-relative rewards lose information](04-optimize.md)
- [DeepSeek-R1](02-r1.md)
- [Reinforcement learning with verifiable rewards](01-rlvr.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)

## Sources

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [Paper · deepseek-r1-2501.12948](../09-appendix/material/papers/deepseek-r1/src/deepseek-r1-2501.12948.pdf)