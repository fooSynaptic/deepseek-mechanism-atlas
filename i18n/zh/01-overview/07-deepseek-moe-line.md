# 沿着专家路由读

> [← 图谱首页](../00-introduction/02-guide.md)

只知道模型有多少个专家，能估出运行速度吗？专家总数反映容量，每个词元要算多少则取决于路由器选了几个。即使选中的数量相同，整个批次仍要等最忙的那台设备。

先分清[共享专家和路由专家](../02-architecture/05-deepseek-moe.md)，再比较两种均衡手段。[路由偏置](../02-architecture/03-aux-loss-free-moe-routing.md)直接影响下一轮选择，[序列级损失](../02-architecture/04-moe-sequence-wise-balance-loss.md)通过梯度影响训练。[专家并行](../02-architecture/qa/moe-expert-parallel-ep.md)还解释了为什么各专家分到的词元差不多，网络流量却可能很不均匀。

[DeepSeek-V4 路由详解](../04-model-generations/06-hash-moe-fp4.md)介绍了浅层的哈希分配和低精度专家权重。比较吞吐量时，分别记录路由方法、计算精度和专家所在的设备，才能知道改动在哪里起作用。

## 参考资料

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
