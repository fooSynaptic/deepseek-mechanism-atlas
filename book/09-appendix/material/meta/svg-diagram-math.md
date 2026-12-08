# Mathematical labels in SVG diagrams

> [← Atlas](../../../00-introduction/02-guide.md) · [Release history](../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

SVG files must remain readable when opened as standalone images. Use text spans for short subscripts and superscripts. Give them explicit offsets and restore the original baseline before the next symbol. Keep detailed derivations in the surrounding Markdown.

![Multi head hash](../papers/engram/diagrams/engram-01d-multi-head-hash.svg)

Align operators and tensor names with the notation in the article. Size a box for the complete label, including indices, and leave enough space between adjacent arrows for narrow screens.

![MTP fusion scheme](../../../06-inference-systems/figures/mtp-fusion-scheme.svg)

Use paths for complex typeset expressions when exact placement is essential. Retain an accessible text equivalent and check both SVG and raster exports.

## Related notes

- [Writing equations for Markdown and KaTeX](markdown-latex-katex.md)