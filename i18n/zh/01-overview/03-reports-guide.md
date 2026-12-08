# 围绕问题读技术报告

> [← 图谱首页](../00-introduction/02-guide.md)

想比较几代模型的变化，可以选一个问题，一路追下去。

- [架构改了什么？](05-deepseek-algorithm-line.md) 从稠密注意力出发，看键值缓存怎样压缩、专家怎样路由，以及模型怎样筛选历史位置。
- [哪些数据得搬来搬去？](06-deepseek-infra-line.md) 跟着权重、缓存状态和草稿词元走一遍，看看推理成本花在哪里。
- [一个词元会交给哪些专家？](07-deepseek-moe-line.md) 比较路由打分、负载均衡和实际分发的差别。
- [两次模型调用之间发生了什么？](../10-agent-runtime/01-ds-harness.md) 跟着一次智能体会话，看看运行时怎样安排工具调用。

想从输入到输出走完一个例子，可以先读[架构总览](01-deepseek-version-lineage-20260625.md)。如果关心加速比，[解码实验](../06-inference-systems/04-dspark-speculative-decoding.md)能解释为什么本地跑 Qwen 和线上服务得出的数字可能相差很远。相关的外部分析收在评论与解读中。

## 参考资料

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
