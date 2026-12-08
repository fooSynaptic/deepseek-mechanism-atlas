# Maintaining the atlas

Edit articles under [docs](../docs/README.md). The [book builder](../book/build_book.py) generates the reading edition, resolves source links and places shared questions in the appropriate volumes.

- [SVG generators](svg/README.md) create the architecture, DSA and Engram illustrations. Run `python3 scripts/svg/check_svgs.py` to check the drawing files and embeds.
- [ESS figure tools](figures/ess/README.md) install screenshots or extract figures from paper pages.
- `python3 scripts/export_png.py` exports matching raster copies. Keep downloaded fonts and caches out of version control.
- `python3 scripts/validate_refs.py` checks targets in the source and reading edition. `python3 scripts/validate_backlinks.py` checks return paths.
- `bash scripts/doc_series_gate.sh` runs the documentation checks and rebuilds the reading edition.

## Preview and publish

Install mdBook 0.4.40. Run `bash scripts/build_pages.sh`, then `python3 scripts/mdbook_pages_preview.py`. Open the project URL printed by the preview server. The Pages workflow runs the same build on pushes to main.

The redirect map in `legacy-urls.json` keeps earlier bookmarks working. Keys are URL-encoded relative paths. Values are current page paths under the project prefix.

## Reading order and illustrations

The [contents plan](contents.json) orders the main chapters and nests worked examples. Its paths refer to generated book files. The [overview generator](svg/overview_figures.py) draws the seven summary figures. Run `python3 scripts/svg/overview_figures.py` from the repository root and refresh the matching PNG exports after changing a figure.
