# 从 DeepSeek LLM 到 DeepSeek-V3

> [← 图谱首页](../00-introduction/02-guide.md)

先看稠密模型的起点。DeepSeek LLM 的 7B 和 67B 版本都用约两万亿个词元训练，窗口长 4K。对话越长，存取历史的键和值就越费资源。

![每个词元要写入哪些数据？](figures/v1-v3-mla-evolution.svg)

DeepSeek-V2 把多头潜在注意力（MLA）与细粒度专家配在一起。236B 参数中，每个词元激活约 21B，上下文可达 128K。前一项缩小每个位置要留下的状态，后一项减少每个词元经过前馈层时的计算。

DeepSeek-V3 扩到 671B 参数，每个词元激活约 37B。除共享路径外，还要从 256 个专家里选 8 个。训练系统既得让各个专家都有活干，又要在设备之间交换词元，还要控制 FP8 运算带来的误差。

![每个词元实际用到多少参数？](figures/v1-v3-capability-timeline.svg)

选服务器时，用总参数量估计存放权重需要的空间，用激活参数量估算算术开销，再按所有并发请求保留的词元数来算键值缓存。

## 参考资料

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
