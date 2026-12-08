# How DeepSeek-R1 was trained

> [← Atlas contents](../00-introduction/02-guide.md)

How much reasoning can a model learn just by finding out whether its answers are right? DeepSeek-R1-Zero tested that idea with reinforcement learning (RL) on DeepSeek-V3-Base. DeepSeek-R1 took the same base model and added supervised examples and a final alignment pass. The difference is easiest to see when you read the solutions.

![DeepSeek-R1 training pipeline](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-pipeline.svg)

## DeepSeek-R1-Zero

For problems with known solutions, rules checked both the answer and the response format. Group Relative Policy Optimization (GRPO) then compared several attempts at the same problem. Over time the model started writing longer solutions and checking its own work, though it sometimes switched languages mid-solution or became hard to follow.

![DeepSeek-R1 training branch](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-training-branch.svg)

## Four stages of DeepSeek-R1

1. **Cold start.** The team selected, edited and reviewed readable solutions for supervised fine-tuning. The resulting checkpoint was easier to read, but its AIME 2024 score fell to 59.3 from DeepSeek-R1-Zero’s 71.0.
2. **Reasoning RL.** To keep the solutions readable while improving accuracy, the team rewarded language consistency alongside correct answers and formatting. With 16 responses per problem and a learning rate of 3 × 10⁻⁶, the next checkpoint reached 73.3 on AIME.
3. **Rejection sampling and supervised training.** The improved policy now supplied correct, readable solutions for a new training set. The team fine-tuned the base model on roughly 600,000 reasoning examples and 200,000 general examples covering writing, translation and factual questions. This checkpoint reached 76.7.
4. **General alignment.** For questions with checkable answers, the team kept the verifiers. For open-ended requests, they added preference and safety signals. The final model reached 79.8 on the same AIME evaluation.

![DeepSeek-R1 refinement chain](../09-appendix/material/papers/deepseek-r1/diagrams/deepseek-r1-refinement-chain.svg)

## What transfers to a smaller model?

Distillation trains smaller Qwen and Llama students on examples produced by the stronger model. A student can learn from a long solution without repeating the teacher's entire RL run. To compare the two approaches, hold the student backbone and evaluation protocol fixed and account for the cost of generating the traces.

## Sources

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [Paper · deepseek-r1-2501.12948](../09-appendix/material/papers/deepseek-r1/src/deepseek-r1-2501.12948.pdf)