# Reading Raschka on V3 through V3.2

> [← Atlas contents](../00-introduction/02-guide.md)

Sebastian Raschka's account separates two stories that overlap in the release calendar. One follows how models learn to reason. The other follows how the system reads a longer history.

- V3 supplies the latent attention and expert architecture used by R1.
- R1 specializes in extended reasoning. V3.1 lets one checkpoint serve direct and reasoning requests.
- V3.2-Exp introduces sparse selection, making it possible to examine that change on its own.
- DeepSeekMath-V2 examines how to verify a proof. V3.2 broadens training across reasoning and agent tasks.

For a comparison, match the reasoning budget and tools as carefully as the model size. A checkpoint allowed a longer answer can spend more inference compute on the same problem.

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)