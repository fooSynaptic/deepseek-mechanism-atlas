# Writing equations for Markdown and KaTeX

> [← Atlas](../../../00-introduction/02-guide.md) · [Release history](../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Use a single dollar sign on each side of inline mathematics and a pair on separate lines for a display. Leave a blank line above and below a display. Keep long derivations out of headings because the sidebar uses plain text.

```text
The selected set has size $k$.

$$
p_i = \frac{\exp(s_i)}{\sum_j \exp(s_j)}
$$
```

Use `\text{...}` for English words and `\mathrm{...}` for upright symbols. Use an aligned environment for multi-line calculations. Check the rendered HTML as well as the editor preview, especially around underscores, braces and comparison signs.