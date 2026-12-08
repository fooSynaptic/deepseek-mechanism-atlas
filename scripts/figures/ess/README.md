# Maintaining ESS figures

The [experiment notes](../../../docs/versions/ess-paper-highlights.md) use figures from the original paper. Include the figure and its caption, keeping the source axis labels intact.

Put crops named `fig-N.png` or `table-N.png` in the [screenshot inbox](../../../docs/figures/ess/paper/screenshots/). Run `python3 scripts/figures/ess/install_screenshot.py --inbox`. To install one crop, pass its identifier followed by the source path.

The extraction script preserves the files listed in `.manual-figures`. Check page numbers and crop bounds if the source PDF changes.
