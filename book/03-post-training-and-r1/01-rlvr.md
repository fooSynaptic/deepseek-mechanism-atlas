# Reinforcement learning with verifiable rewards

> [← Atlas contents](../00-introduction/02-guide.md)

A verifier turns a completed response into a training signal. In mathematics it can compare normalized answers. For code it can execute tests in an isolated environment. A formatting check can enforce an expected response structure, though it cannot establish correctness.

DeepSeek-R1 uses Group Relative Policy Optimization (GRPO) to turn these scores into policy updates. Where Proximal Policy Optimization (PPO) typically learns a value function, GRPO estimates a baseline from responses to the same prompt.

## How GRPO uses the signal

Sample a group of completions for one prompt, score them and compare each reward with the group baseline. If every completion has the same score, the outcome supplies no within-group ranking.

![GRPO vs PPO](figures/grpo-vs-ppo.svg)

The source of reward and the update rule are independent choices. Human preferences can train a reward model for open-ended writing. A program can check a numeric answer. A training pipeline can combine these signals while using the same policy optimizer.

## Where DeepSeek-R1 uses verification

DeepSeek-R1-Zero makes the effect of rule-based feedback particularly visible. DeepSeek-R1 adds curated examples for readability and broader preference signals for general tasks. A verifier that accepts a lucky guess or an incomplete test suite will reward those shortcuts, so inspect accepted traces as well as aggregate pass rates.

![RLVR posttrain branch](figures/rlvr-posttrain-branch.svg)

## Sources

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)