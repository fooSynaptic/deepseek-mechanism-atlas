# Contributor guide

> [← Atlas](README.md) · [Release history](reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Edit the source note in `docs/`. The build generates the reading edition in `book/` and the website in `mdbook-out/`. Editing a generated chapter directly will lose the change on the next build.

## Adding a note

1. Choose a stable English filename and give the page one descriptive H1. Link back to the guide and to the release or mechanism that motivated the question.
2. Use relative links to the source Markdown files. Include a return link between closely related notes so readers can follow an argument in either direction.
3. Put editable diagrams beside the appropriate figure collection. Give each figure a descriptive caption and record the source of any measurements.
4. Register new chapters in `CHAPTER_MAP` and `READING_ORDER` in `book/build_book.py`. Register question pages in the appropriate volume. Run the link checks and build the book before publishing.

## Local checks

```bash
python3 scripts/validate_refs.py
python3 scripts/validate_backlinks.py
bash scripts/build_pages.sh
python3 scripts/mdbook_pages_preview.py
```

Use mdBook 0.4.40 to match the Pages workflow. Check both wide and narrow views, including display math, labels and the search results for a distinctive term.

## Related notes

- [Engram reference implementation](engram/README.md)
- [Model and mechanism index](versions/README.md)
- [Reinforcement learning notes](rl/README.md)
- [Research materials](material/README.md)
- [Sparse attention reading guide](dsa/README.md)
- [Technical reports and reading paths](reports/README.md)
- [The algorithm path](reports/deepseek-algorithm-line.md)
- [The expert routing path](reports/deepseek-moe-line.md)
- [The infrastructure path](reports/deepseek-infra-line.md)
