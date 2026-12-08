# Reinforcement learning with verifiable rewards

> [← Atlas contents](../00-introduction/02-guide.md)

For a coding problem, you can run a proposed fix against a test suite in an isolated environment. For a math problem, you might normalize the answer and compare it with a known solution. Either check can turn a completed response into a reward. A format check can tell you whether the answer is in the right place, but it can’t tell you whether the answer is right.

DeepSeek-R1 uses Group Relative Policy Optimization (GRPO) to turn these scores into policy updates. Where Proximal Policy Optimization (PPO) typically learns a value function, GRPO estimates a baseline from responses to the same prompt.

## How GRPO uses the signal

Suppose you sample eight fixes for one bug. If two pass, each earns a reward above the group average, so GRPO can favor those attempts. If all eight pass or all eight fail, the test gives the optimizer no way to rank them within that group.

![GRPO vs PPO](figures/grpo-vs-ppo.svg)

You can change how you score an answer without changing the policy optimizer. For an open-ended writing task, a reward model trained on human preferences might replace the test suite. The same training run can use both kinds of feedback on different prompts.

## Where DeepSeek-R1 uses verification

DeepSeek-R1-Zero makes the effect of rule-based feedback particularly visible. DeepSeek-R1 adds curated examples for readability and broader preference signals for general tasks. A verifier that accepts a lucky guess or an incomplete test suite will reward those shortcuts, so inspect accepted traces as well as aggregate pass rates.

![RLVR posttrain branch](figures/rlvr-posttrain-branch.svg)

## Sources

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)