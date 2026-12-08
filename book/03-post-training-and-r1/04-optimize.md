# When group-relative rewards lose information

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Consider four agents trying to fix the same bug. A finishes in 4,000 tokens. B succeeds after 200,000 tokens, repeated tool calls and context compaction. C and D explore similarly long paths and fail.

A binary test gives rewards of 1, 1, 0 and 0. Subtracting the group mean gives +0.5 to A and B and −0.5 to C and D. Standardizing these values rescales them but leaves both successful trajectories tied. The terminal reward says nothing about which detours helped.

![GRPO vs PPO](figures/grpo-vs-ppo.svg)

## Three assumptions to check

1. **Comparable starting conditions.** Two agents can see the same prompt but encounter different tool states, flaky tests or unavailable resources. Reset the environment and log external failures.
2. **Variation within the group.** If every attempt fails, the group provides no relative preference. A single accidental success can dominate a low-success group. Track how many groups have a useful reward spread.
3. **Credit over time.** A final result has to explain decisions across many tool calls. After context compaction, the policy may no longer see an early observation that determined the outcome.

## What to measure

Log verified success, tokens, tool calls, wall time and context resets per trajectory. Compare methods at a fixed rollout budget as well as a fixed number of prompts. A few long jobs can occupy the workers needed to sample more independent problems.

Intermediate checks can reward a reproducible test or a valid patch. Validate each check against the final task. Otherwise a policy can learn to collect intermediate rewards without solving the problem.

## Related notes

- [How DeepSeek-R1 was trained](05-training-pipeline.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Reinforcement learning notes](03-rl-guide.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [Reinforcement learning with verifiable rewards](01-rlvr.md)

## Sources

- [www.zhihu.com · 2052367150749427260](https://www.zhihu.com/question/2052108642686706557/answer/2052367150749427260)