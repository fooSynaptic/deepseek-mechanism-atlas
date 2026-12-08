# Reinforcement learning with verifiable rewards

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A verifier turns a completed response into a training signal. In mathematics it can compare normalized answers. For code it can execute tests in an isolated environment. A formatting check can enforce an expected response structure, though it cannot establish correctness.

## How GRPO uses the signal

Sample a group of completions for one prompt, score them and compare each reward with the group baseline. GRPO uses those relative advantages to update the policy without a separate learned value network. If every completion has the same score, the outcome supplies no within-group ranking.

![GRPO vs PPO](figures/grpo-vs-ppo.svg)

The source of reward and the update rule are independent choices. Human preferences can train a reward model for open-ended writing. A program can check a numeric answer. A training pipeline can combine these signals while using the same policy optimizer.

## Where R1 uses verification

R1-Zero makes the effect of rule-based feedback particularly visible. R1 adds curated examples for readability and broader preference signals for general tasks. A verifier that accepts a lucky guess or an incomplete test suite will reward those shortcuts, so inspect accepted traces as well as aggregate pass rates.

![RLVR posttrain branch](figures/rlvr-posttrain-branch.svg)

## Related notes

- [How DeepSeek-R1 was trained](05-training-pipeline.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [When group-relative rewards lose information](04-optimize.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [DeepSeek-R1](02-r1.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)

## Sources

- [arXiv 2501.12948](https://arxiv.org/abs/2501.12948)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)