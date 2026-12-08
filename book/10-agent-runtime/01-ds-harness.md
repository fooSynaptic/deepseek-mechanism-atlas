# DeepSeek Harness

> [← Atlas contents](../00-introduction/02-guide.md)

Say a model asks to search the codebase. Which files can it see, what runs the search, and how much of the output comes back in the next prompt? DeepSeek Harness (dsh) handles those choices through plugins and records them in an event log. Change the harness during a benchmark and you may change what the model can do.

![DSH architecture](figures/dsh-architecture.svg)

## What starts when a session opens

Cordis plugins contribute services, typed events and reversible effects to a shared context. The model adapter, tool registry, session service and agent loop all use the same plugin mechanism. Unloading a plugin rolls back its registrations. Relevant interfaces include `ctx.llm`, `ctx.tools`, `ctx.agents`, `ctx.sessions`, `ctx.systemPrompt`, `ctx.agentLoop` and `ctx.webhookRuntime`.

To run a session in a browser, choose the `web` profile. For a single run, use `headless`. The profile selects the host, the bundle supplies its plugins, and a patch can change the selection or settings.

For integrations, the SDK profiles expose either JSON-RPC or a smaller service tree, while `acp` serves automation clients. The Electron app packages its own runtime but shares data with the CLI.

## The action space matters

**Minimal** gives the model a persistent shell and `str_replace_editor`. This is a useful baseline for tracing the model's own decisions. **Standard** adds search, skills, planning, goals, subagents and workflows.

**Code Mode** exposes a typed SDK. A model can write one TypeScript program to search files, filter matches and return a compact result. Keeping intermediate data inside that program can save prompt tokens and model round trips. The program still has to deal with failed calls and partial results. **Creator** adds runtime inspection and lets an agent try Cordis plugins in memory before composing a preset.

## Reconstructing a request

Each model request and the tools it triggers make up one step. Depending on what happens, a user turn can span several steps or finish without a model call. The append-only `SessionEvent` log keeps enough information to reconstruct what the model saw, including the system prompt, reasoning events, calls, results, subagent dispatches and injected context.

To find out why the model repeated a failed search, compare that log with the prompt `deriveMessages()` built for the next request. The failed attempt may still be in the log even if the model can no longer see it. Resume, fork, search and replay all use that same record.

## Runtime and serving costs

![DSH agent model boost](figures/dsh-agent-model-boost.svg)

A search that returns thousands of lines can slow the next turn before the model writes a word. Prefix caching and compressed attention can reduce the cost of reading that output, while Code Mode can filter it locally and save a round trip. If generation itself takes most of the time, DSpark may help. To tell the effects apart, measure prefill time, generated tokens and tool latency separately with the same model, tasks, permissions and mode.

## Sources

- [deepseek.com · En](https://deepseek.com/harness/en/)
- [deepseek-harness.github.io · Reference](https://deepseek-harness.github.io/deepseek-harness/en/reference/)
- [deepseek-ai / deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
- [deepseek-harness.github.io · Basic](https://deepseek-harness.github.io/deepseek-harness/en/develop/basic/)
- [deepseek-harness.github.io · Into the harness](https://deepseek-harness.github.io/deepseek-harness/en/develop/cordis-tutorial/07-into-the-harness)
- [deepseek-harness.github.io · Adding a tool](https://deepseek-harness.github.io/deepseek-harness/en/reference/cookbook/adding-a-tool)
- [deepseek-harness.github.io · Tool catalog](https://deepseek-harness.github.io/deepseek-harness/en/reference/tool-catalog)
- [deepseek-harness.github.io · Code runtime](https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/code-runtime)