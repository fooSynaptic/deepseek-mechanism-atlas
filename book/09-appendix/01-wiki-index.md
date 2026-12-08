# Contributor guide

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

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

- [Engram reference implementation](../07-engram/01-engram-guide.md)
- [Model and mechanism index](../01-overview/02-versions-guide.md)
- [Reinforcement learning notes](../03-post-training-and-r1/03-rl-guide.md)
- [Research materials](material/README.md)
- [Sparse attention reading guide](../05-sparse-attention/01-dsa-guide.md)
- [Technical reports and reading paths](../01-overview/03-reports-guide.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The expert routing path](../01-overview/07-deepseek-moe-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)