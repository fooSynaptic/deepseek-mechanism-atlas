# When group-relative rewards lose information

> [← Atlas contents](../00-introduction/02-guide.md)

Four agents try to fix the same bug. Agent A gets it right in 4,000 tokens. Agent B also passes, but only after 200,000 tokens, repeated tool calls and a round of context compaction. Agents C and D take just as long and fail. Which attempt would you want the model to repeat?

If all you record is whether the tests passed, the rewards are 1, 1, 0 and 0. Subtract the group mean and A and B both get +0.5, while C and D get −0.5. Standardizing the rewards changes the scale but leaves the tie intact. The scores hide the fact that B used 50 times as many tokens as A.

Group Relative Policy Optimization (GRPO) uses the group’s rewards to estimate the baseline. Proximal Policy Optimization (PPO) typically learns a value function for that purpose.

![How GRPO and PPO estimate the baseline](figures/grpo-vs-ppo.svg)

## Three assumptions to check

1. **Comparable starting conditions.** Two agents can see the same prompt but encounter different tool states, flaky tests or unavailable resources. Reset the environment and log external failures.
2. **Variation within the group.** If every attempt fails, the group provides no relative preference. A single accidental success can dominate a low-success group. Track how many groups have a useful reward spread.
3. **Credit over time.** A final result has to explain decisions across many tool calls. After context compaction, the policy may no longer see an early observation that determined the outcome.

## What to measure

The difference between A and B matters when you have a fixed amount of time to collect attempts. While one worker is busy with B, it could have tried several other problems. Alongside verified success, log tokens, tool calls, elapsed time and context resets for each attempt. Compare methods once with the same number of prompts and again with the same rollout budget.

Intermediate checks can reward a reproducible test or a valid patch. Validate each check against the final task. Otherwise a policy can learn to collect intermediate rewards without solving the problem.

## Sources

- [www.zhihu.com · 2052367150749427260](https://www.zhihu.com/question/2052108642686706557/answer/2052367150749427260)