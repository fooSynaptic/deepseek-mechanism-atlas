# DeepSeek Harness

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A model can propose a tool call. The harness decides which tools exist, how to invoke them and which results enter the next request. DeepSeek Harness (dsh) makes those decisions inspectable through plugins and an event log. A model benchmark that changes the harness changes the experiment.

![DSH architecture](./figures/dsh-architecture.svg)

## What starts when a session opens

Cordis plugins contribute services, typed events and reversible effects to a shared context. The model adapter, tool registry, session service and agent loop all use the same plugin mechanism. Unloading a plugin rolls back its registrations. Relevant interfaces include `ctx.llm`, `ctx.tools`, `ctx.agents`, `ctx.sessions`, `ctx.systemPrompt`, `ctx.agentLoop` and `ctx.webhookRuntime`.

A profile selects the host. A bundle supplies a set of plugins and a patch changes that set or its configuration. The `web` profile serves a browser UI. `headless` runs once. The SDK profiles expose a JSON-RPC integration or a smaller service tree. `acp` serves automation clients. The Electron application shares data with the CLI while packaging its own runtime.

## The action space matters

**Minimal** gives the model a persistent shell and `str_replace_editor`. This is a useful baseline for tracing the model's own decisions. **Standard** adds search, skills, planning, goals, subagents and workflows.

**Code Mode** exposes a typed SDK. A model can write one TypeScript program to search files, filter matches and return a compact result. Keeping intermediate data inside that program can save prompt tokens and model round trips. The program still has to deal with failed calls and partial results. **Creator** adds runtime inspection and lets an agent try Cordis plugins in memory before composing a preset.

## Reconstructing a request

A step consists of one model request and the tools it triggers. A turn may contain several steps or none. The append-only `SessionEvent` stream records the system prompt, reasoning events, calls, results, subagent dispatches and injected context. Every model-visible item must be recoverable from the log.

`deriveMessages()` projects that stream into the next conversation. A failed attempt can remain available for inspection while being absent from the next prompt. Resume, fork, search and replay operate on that same record. To diagnose a surprising action, compare the logged events with the projected request before changing the prompt or model.

## Runtime and serving costs

![DSH agent model boost](./figures/dsh-agent-model-boost.svg)

A tool-heavy trajectory repeatedly reads long outputs. Prefix caching and compressed attention can reduce that cost. DSpark targets generation latency. Code Mode can reduce the number of calls altogether. To separate those effects, hold the model, tasks, tool permissions and mode fixed while measuring prefill time, generated tokens and tool latency separately.

## Related notes

- [Engram reference implementation](../engram/README.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [When group-relative rewards lose information](../rl/optimize.md)
- [Model and mechanism index](README.md)
- [DeepSeekMoE](deepseek-moe.md)
- [DeepSeek Sparse Attention](dsa-sparse-attention.md)
- [Speculative decoding and DSpark](dspark-speculative-decoding.md)
- [ESS and latent-cache offload](ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](index-share.md)
- [DeepSeek-R1](r1.md)
- [Reinforcement learning with verifiable rewards](rlvr.md)
- [DeepSeek-V3.1 and Terminus](v3-1.md)
- [DeepSeek-V3.2 and sparse attention](v3-2.md)
- [DeepSeek-V3](v3.md)
- [DeepSeek-V4.1-Flash](v4-1-flash.md)
- [Disk prefix caching in V4](v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [DeepSeek-V4](v4.md)

## Sources

- [deepseek.com · En](https://deepseek.com/harness/en/)
- [deepseek-harness.github.io · Reference](https://deepseek-harness.github.io/deepseek-harness/en/reference/)
- [deepseek-ai / deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
- [deepseek-harness.github.io · Basic](https://deepseek-harness.github.io/deepseek-harness/en/develop/basic/)
- [deepseek-harness.github.io · Into the harness](https://deepseek-harness.github.io/deepseek-harness/en/develop/cordis-tutorial/07-into-the-harness)
- [deepseek-harness.github.io · Adding a tool](https://deepseek-harness.github.io/deepseek-harness/en/reference/cookbook/adding-a-tool)
- [deepseek-harness.github.io · Tool catalog](https://deepseek-harness.github.io/deepseek-harness/en/reference/tool-catalog)
- [deepseek-harness.github.io · Code runtime](https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/code-runtime)
