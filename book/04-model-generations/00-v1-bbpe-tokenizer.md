# Byte-level BPE and the DeepSeek LLM vocabulary

> [← Atlas contents](../00-introduction/02-guide.md)

Why does DeepSeek LLM reserve **102,400 embedding rows** when its tokenizer can produce only **100,015 valid IDs**? The tokenizer defines which symbols can occur. The model leaves extra room in its embedding matrix for alignment and future use.

![DeepSeek LLM data pipeline](figures/v1/bbpe/v1-data-pipeline.svg)

## Learning the vocabulary

Start with byte symbols. Count adjacent pairs inside the pre-tokenized pieces, merge a frequent pair into a new symbol and count again. Each merge changes which pairs can occur next. The ordered list of merges is part of the trained tokenizer.

![Two illustrative merges combine the six bytes of banban into two tokens.](figures/v1/bbpe/bbpe-process-example.svg)

When the tokenizer encounters a new name, it can fall back to the UTF-8 bytes even if it has never learned a merge for that name. The reverse matters when you stream the answer. A single character can span several tokens, so the client may have to buffer a few bytes before it can display the character.

## Encoding a request

The pre-tokenizer groups characters by class and separates digits. Convert each piece to bytes, apply the learned merges in rank order and map the resulting symbols to IDs. The model looks up one row for each ID. Decoding reverses the byte mapping before interpreting the UTF-8 stream.

![BBPE encode flow](figures/v1/bbpe/bbpe-encode-flow.svg)

DeepSeek-V2 inherited this vocabulary from the 67B model. When comparing releases, check the tokenizer files, special-token mapping and chat template separately. A shared vocabulary alone does not imply that the same conversation becomes the same input sequence.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)