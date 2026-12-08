# Diagram generators

Run the Python scripts from the repository root. The main generators write to [diagrams](../../diagrams/) and [figure collections](../../docs/figures/). The DSA generator writes to [the sparse attention collection](../../docs/dsa/diagrams/). [Engram](engram/README.md) has a separate set of generators.

```bash
python3 scripts/svg/gen_deepseek_svgs.py
python3 scripts/svg/gen_dsa_svgs.py
python3 scripts/svg/check_svgs.py
```

Inspect text bounds and connectors after changing a label. The [math reference](reference/README.md) explains how to keep indices legible in standalone SVG files.
