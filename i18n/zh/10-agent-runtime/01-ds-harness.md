# DeepSeek Harness 工具环境

> [← 图谱首页](../00-introduction/02-guide.md)

模型要搜索代码库时，它看得见哪些文件？谁执行搜索？结果里又有多少会进入下一轮提示？DeepSeek Harness（dsh）通过插件管理这些决定，并在事件日志里留下记录。换了工具环境，模型能做的事也可能变了。

![如何根据配置组装运行环境？](figures/dsh-architecture.svg)

## 会话启动时加载了什么？

Cordis 插件把服务、带类型的事件和可撤销的操作注册到共享上下文里。模型适配器、工具注册表、会话服务和智能体循环都用同一套机制，卸载插件就会撤销相应注册。相关接口包括 `ctx.llm`、`ctx.tools`、`ctx.agents`、`ctx.sessions`、`ctx.systemPrompt`、`ctx.agentLoop` 和 `ctx.webhookRuntime`。

在浏览器里交互就选 `web`，只跑一次任务可以选 `headless`。运行配置决定宿主，插件包提供初始插件集合，补丁可以调整选用的插件及参数。

做集成时，SDK 配置可以提供 JSON-RPC 接口或更小的服务树，`acp` 则服务于自动化客户端。Electron 应用自带运行时，但与命令行工具共用数据。

## 工具范围会改变结果

**Minimal** 只提供持久的命令行环境和 `str_replace_editor`，适合观察模型自己的决策。**Standard** 在此基础上增加搜索、技能、规划、目标、子智能体和工作流。

**Code Mode** 提供有类型的 SDK。模型可以编写一段 TypeScript 程序，把搜文件、过滤匹配项和整理结果放在一起，只把简短结果送回模型，减少提示长度和往返次数。失败调用与不完整结果仍要在程序里处理。**Creator** 还支持检查运行时状态，在内存里试用 Cordis 插件后再组合成预设。

## 如何还原一次请求？

模型的一次请求和它触发的工具操作构成一步。一轮交互可能包含多步，也可能无需调用模型。只追加的 `SessionEvent` 事件流记录系统提示、推理事件、调用、结果、子智能体分派和注入的上下文，足以还原模型看到了什么。

想知道模型为什么重复了一次失败的搜索，可以把事件日志与 `deriveMessages()` 组装的下一轮提示对照。失败的尝试可能还在日志里，却已经不在模型眼前了。恢复、分叉、检索和回放都使用同一份记录。

## 运行时与模型服务各花了多少时间？

![工具返回值怎样进入下一次请求？](figures/dsh-agent-model-boost.svg)

搜索返回几千行内容，模型还没开始写字就可能卡在读取上。前缀缓存和压缩注意力能减少读取成本，Code Mode 可以先在本地过滤并少跑一次往返。如果时间主要花在写答案上，DSpark 可能更有用。固定模型、任务、权限和模式后，分别测量预填充时间、生成词元数和工具延迟。

## 参考资料

- [deepseek.com · En](https://deepseek.com/harness/en/)
- [deepseek-harness.github.io · Reference](https://deepseek-harness.github.io/deepseek-harness/en/reference/)
- [deepseek-ai / deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
- [deepseek-harness.github.io · Basic](https://deepseek-harness.github.io/deepseek-harness/en/develop/basic/)
- [deepseek-harness.github.io · Into the harness](https://deepseek-harness.github.io/deepseek-harness/en/develop/cordis-tutorial/07-into-the-harness)
- [deepseek-harness.github.io · Adding a tool](https://deepseek-harness.github.io/deepseek-harness/en/reference/cookbook/adding-a-tool)
- [deepseek-harness.github.io · Tool catalog](https://deepseek-harness.github.io/deepseek-harness/en/reference/tool-catalog)
- [deepseek-harness.github.io · Code runtime](https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/code-runtime)
