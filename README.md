# DeepSeek Mechanism Atlas

How does a model decide which parts of a long prompt to read, which experts to activate and when to accept a draft token? This independent guide follows those decisions from DeepSeek LLM through V4.1-Flash, with diagrams, worked examples and links to the papers.

**[Read the atlas](https://foosynaptic.github.io/deepseek-mechanism-atlas/)** · [Browse the source notes](docs/README.md) · [Follow the release history](docs/reports/deepseek-version-lineage-20260625.md)

## Where to start

- **Architecture** · Trace a token through [MLA](docs/versions/mla-latent-attention.md) and [DeepSeekMoE](docs/versions/deepseek-moe.md).
- **Post-training** · Compare [R1 and R1-Zero](docs/material/papers/deepseek-r1/training-pipeline.md), then examine [how rewards change on long tasks](docs/rl/optimize.md).
- **Inference** · Follow a cache entry through [sparse attention](docs/dsa/README.md), [offload](docs/versions/ess-latent-cache-offload.md) and [V4.1-Flash](docs/versions/v4-1-flash.md).
- **Agent runtime** · See how [DeepSeek Harness](docs/versions/ds-harness.md) assembles a request and records tool results.

Maintained by **fooSynaptic**. This project is independent of DeepSeek.

## Paper catalog

| Series | Article | Keywords |
|--------|---------|----------|
| **V1** | [DeepSeek-LLM](docs/versions/v1.md) | scaling laws, dense base |
| **V2** | [DeepSeek-V2](docs/versions/v2.md) | MLA, DeepSeekMoE, 128K |
| **V3** | [DeepSeek-V3](docs/versions/v3.md) | 671B MoE, MTP, aux-loss-free |
| **R1** | [DeepSeek-R1](docs/versions/r1.md) | reasoning model, RLVR, GRPO |
| **V3.2** | [DeepSeek-V3.2](docs/versions/v3-2.md) | sparse attention, DSA |
| **V4** | [DeepSeek-V4](docs/versions/v4.md) | CSA/HCA, mHC, 1M context |
| **V4.1-Flash** | [DeepSeek-V4.1-Flash](docs/versions/v4-1-flash.md) | CED, CSA2, FP4 KV, SWA Bounded Replay |
| **DSA** | [Sparse attention](docs/versions/dsa-sparse-attention.md) | indexer, top-k, lightning indexer |
| **DSpark** | [Speculative decoding](docs/versions/dspark-speculative-decoding.md) | speculative decoding, MTP fusion |
| **Harness** | [DeepSeek Harness](docs/versions/ds-harness.md) | agent runtime, Cordis plugins, Code Mode |
| **MLA** | [Latent attention](docs/versions/mla-latent-attention.md) | latent KV, KV cache compression |
| **MoE** | [DeepSeekMoE](docs/versions/deepseek-moe.md) | routed experts, shared experts |
| **Index Share** | [IndexCache](docs/versions/index-share.md) | cross-layer index reuse, infra patch |
| **ESS** | [Latent offload](docs/versions/ess-latent-cache-offload.md) | CPU KV offload |
| **CSA / HCA** | [Mixed compression attention](docs/versions/csa-hca-mixed-attention.md) | 4:1 sparse + 128:1 dense |
| **Hash MoE** | [Hash MoE + FP4](docs/versions/hash-moe-fp4.md) | hash routing, FP4 quantization |

**Full index:** [Reading guide](docs/README.md) · [Version index](docs/versions/README.md) · [Online book](https://fooSynaptic.github.io/deepseek-mechanism-atlas/)

## Diagrams

Figures live under [`diagrams/`](diagrams/) and are linked from articles. Prefer the online book or IDE Preview for rendering. Selected entry points:

| Diagram | Related reading |
|---------|-----------------|
| [Version lineage](diagrams/deepseek-version-lineage.svg) | [Evolution overview](docs/reports/deepseek-version-lineage-20260625.md) |
| [MLA forward flow](diagrams/mla-forward-flow.svg) | [MLA notes](docs/versions/mla-latent-attention.md) |
| [GRPO vs PPO](diagrams/grpo-vs-ppo.svg) | [R1](docs/versions/r1.md) · [RLVR](docs/versions/rlvr.md) |
| [MTP fusion](diagrams/mtp-fusion-scheme.svg) | [DSpark](docs/versions/dspark-speculative-decoding.md) |
| [DSpark speculative](diagrams/dspark-speculative.svg) | [Speculative decoding](docs/versions/dspark-speculative-decoding.md) |
| [dsh architecture](diagrams/dsh-architecture.svg) | [DeepSeek Harness](docs/versions/ds-harness.md) |
| [dsh ↔ model boost](diagrams/dsh-agent-model-boost.svg) | [DeepSeek Harness](docs/versions/ds-harness.md) |
| [CED inference](diagrams/ced-inference-process.svg) | [V4.1-Flash](docs/versions/v4-1-flash.md) |
| [CSA vs CSA2](diagrams/csa-vs-csa2.svg) | [V4.1-Flash](docs/versions/v4-1-flash.md) |
| [CSA2 inference](diagrams/csa2-inference-process.svg) | [V4.1-Flash](docs/versions/v4-1-flash.md) |
| [KV types · Core Attention](diagrams/kv-types-core-attention.svg) | [SWA Q&A](docs/versions/qa/v4-swa-sliding-window.md) · [V4.1-Flash](docs/versions/v4-1-flash.md) |

---

## Recommended reading

The [online edition](https://foosynaptic.github.io/deepseek-mechanism-atlas/) includes full-text search, typeset equations and a sidebar with the reading order. The [source guide](docs/README.md) links to the same notes by topic. Use the source files to edit a chapter or inspect a diagram at its original size.

## Repository layout

| Path | Role |
|------|------|
| [`docs/`](docs/) | **Source of truth** — edit articles here |
| [`docs/README.md`](docs/README.md) | Reading guide |
| [`book/`](book/) | **Book mirror** — generated by `build_book.py` (do not hand-edit) |
| [`book.toml`](book.toml) + [`theme/`](theme/) | mdBook config & CSS for GitHub Pages |
| [`scripts/build_pages.sh`](scripts/build_pages.sh) | `build_book` → `SUMMARY.md` → `mdbook build` |
| [`.github/workflows/pages.yml`](.github/workflows/pages.yml) | Deploy mdBook to GitHub Pages on push to `main` |


---

## Contributing

Edit the files in `docs/`. The [book builder](book/build_book.py) generates `book/` from those sources. Register new chapters in `CHAPTER_MAP` and `READING_ORDER`, then check that the new pages link back to their parent notes. See the [maintenance guide](scripts/README.md) for figure generation and link checks.

Use Python 3.10 or later and mdBook 0.4.40 to reproduce the published edition.

```bash
bash scripts/doc_series_gate.sh
bash scripts/build_pages.sh
python3 scripts/mdbook_pages_preview.py
```

Open the address printed by the preview server. A push to `main` rebuilds the book and deploys it to GitHub Pages.

## License

| Scope | License |
|-------|---------|
| Notes, diagrams, book layout | [CC BY 4.0](LICENSE) |
| `scripts/` | [MIT](LICENSE-MIT) |
| `docs/engram/` | [Apache 2.0](docs/engram/LICENSE) |
| `docs/material/` mirrors | upstream / original paper terms |

DeepSeek papers, weights, and official code remain under **their own** licenses.
