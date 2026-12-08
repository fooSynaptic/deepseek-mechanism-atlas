# Byte-level BPE and the V1 vocabulary

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The V1 tokenizer has **100,015 valid IDs** and the model allocates **102,400 embedding rows**. Those numbers answer different questions. The tokenizer defines the symbols a text can produce. The embedding matrix reserves additional rows for alignment and future use.

![V1 data pipeline](figures/v1/bbpe/v1-data-pipeline.svg)

## Learning the vocabulary

Start with byte symbols. Count adjacent pairs inside the pre-tokenized pieces, merge a frequent pair into a new symbol and count again. Each merge changes which pairs can occur next. The ordered list of merges is part of the trained tokenizer.

![BBPE process example](figures/v1/bbpe/bbpe-process-example.svg)

A common word can become one token. An unfamiliar string can always fall back to its UTF-8 bytes, so a new name need not become an unknown symbol. A single multibyte character can span tokens. To display streamed output, buffer incomplete byte sequences until they form valid text.

## Encoding a request

The pre-tokenizer groups characters by class and separates digits. Convert each piece to bytes, apply the learned merges in rank order and map the resulting symbols to IDs. The model looks up one row for each ID. Decoding reverses the byte mapping before interpreting the UTF-8 stream.

![BBPE encode flow](figures/v1/bbpe/bbpe-encode-flow.svg)

V2 inherited this vocabulary from the 67B model. When comparing releases, check the tokenizer files, special-token mapping and chat template separately. A shared vocabulary alone does not imply that the same conversation becomes the same input sequence.

## Related notes

- [From dense V1 to sparse V3](../01-overview/04-deepseek-v1-to-v3-lineage.md)
- [DeepSeek LLM technical report](00-v1-technical-report.md)
- [DeepSeek LLM (V1)](00-v1.md)
- [DeepSeek-V2](00-v2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V4](03-v4.md)

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)