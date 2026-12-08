# Diagram generators

Run the Python scripts from the repository root. The main generators write to [diagrams](../../diagrams/) and [figure collections](../../docs/figures/). The DSA generator writes to [the sparse attention collection](../../docs/dsa/diagrams/). [Engram](engram/README.md) has a separate set of generators.

```bash
python3 scripts/svg/gen_deepseek_svgs.py
python3 scripts/svg/gen_dsa_svgs.py
python3 scripts/svg/check_svgs.py
```

Inspect text bounds and connectors after changing a label. The [math reference](reference/README.md) explains how to keep indices legible in standalone SVG files.

## Reading edition

The Pages build renders the chapter illustrations with the same Plate class as the overview. Edit [reader_figures.py](reader_figures.py) to change a chapter layout. Dense technical drawings remain available through **Detailed view** in the enlarged figure. The paper plots retain their original scales.

Run `python3 scripts/svg/tokenizer_figures.py` and `python3 scripts/svg/gen_v3_fp8_quant_svg.py` to update the V1 and V3 source plates. Run `python3 scripts/svg/isoflop.py` to rebuild the README chart from the published measurements. Then run `bash scripts/build_pages.sh` to refresh the book and budget views.
