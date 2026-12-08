# 用视觉基元思考

> [← 图谱首页](../00-introduction/02-guide.md)

拥挤的画面里，有人说“左边第二个”，你可能还是不知道他指哪个。论文让模型在推理过程中直接标出点或边界框，下一步就能继续引用同一处位置。

## 从图片到注意力缓存

DeepSeek-ViT 把不同分辨率的图片按 14 × 14 像素的图像块编码。空间合并器把每组 3 × 3 个块沿通道维拼合，九个块对应一个语言模型词元。DeepSeek-V4-Flash 还能在注意力缓存里进一步压缩这些词元。

![从视觉输入到中间推理步骤](figures/visual-primitives/fig-2-architecture-pipeline.png)

例如一张图片有 2,916 个图像块词元，合并后得到 324 个模型词元，再按四比一压缩，就剩 81 条压缩记录。局部注意力还有自己的状态，这三个数描述的是处理流程的不同阶段。

## 模型怎么学会指位置？

定位数据教模型把坐标和图像区域对应起来。数物体时，让模型把每一个点出来，比只看最终数字更容易找出漏数或重复计数的地方。

![用计数任务启动训练](figures/visual-primitives/fig-3-cold-start-counting.png)

## 怎么读评测数据？

按论文的词元效率图估计，一张 800 × 800 的输入大约需要 361 个模型词元和 90 条压缩记录。比较系统时要固定分辨率，还要确认数的是同一处理阶段。

![视觉标记能省下多少词元？](figures/visual-primitives/fig-1-token-efficiency.png)

论文报告，细粒度计数的完全匹配得分为 88.7，MIHBench 为 85.3，SpatialMQA 为 69.4。迷宫导航和路径追踪分别是 66.9 和 56.7。后两项要连续做多次空间决策，哪怕起点标对了，途中也仍有机会走错。

![视觉推理任务的评测结果](figures/visual-primitives/table-1-benchmark.png)

## 参考资料

- [论文 · Thinking with Visual Primitives](papers/Thinking_with_Visual_Primitives.pdf)
