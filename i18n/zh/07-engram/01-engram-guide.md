# Engram 参考实现

> [← 图谱首页](../00-introduction/02-guide.md)

<!-- markdownlint-disable first-line-h1 -->
<!-- markdownlint-disable html -->
<!-- markdownlint-disable no-duplicate-header -->

<div align="center">
 <img src="https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true" width="60%" alt="DeepSeek-V3" />
</div>
<hr>

<div align="center" style="line-height: 1;">
 <a href="https://www.deepseek.com/"><img alt="官方网站"
 src="https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/badge.svg?raw=true"/></a>
 <a href="https://chat.deepseek.com/"><img alt="对话"
 src="https://img.shields.io/badge/🤖%20Chat-DeepSeek%20V3-536af5?color=536af5&logoColor=white"/></a>
 <a href="https://huggingface.co/deepseek-ai"><img alt="Hugging Face"
 src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-DeepSeek%20AI-ffc107?color=ffc107&logoColor=white"/></a>
 <br>
 <a href="https://discord.gg/Tc7c45Zzu5"><img alt="Discord"
 src="https://img.shields.io/badge/Discord-DeepSeek%20AI-7289da?logo=discord&logoColor=white&color=7289da"/></a>
 <a href="https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/qr.jpeg?raw=true"><img alt="微信"
 src="https://img.shields.io/badge/WeChat-DeepSeek%20AI-brightgreen?logo=wechat&logoColor=white"/></a>
 <a href="https://twitter.com/deepseek_ai"><img alt="关注官方账号"
 src="https://img.shields.io/badge/Twitter-deepseek_ai-white?logo=x&logoColor=white"/></a>
 <br>
 <a href="LICENSE" style="margin: 2px;">
 <img alt="许可协议" src="https://img.shields.io/badge/License-Apache 2.0-f5de53?&color=f5de53" style="display: inline-block; vertical-align: middle;"/>
 </a>
 <br>
</div>

## 1. 项目简介

这里介绍论文 **[通过可扩展查表实现条件记忆，开辟大语言模型稀疏化的新维度](Engram_paper.pdf)** 的官方实现。

> **摘要**　混合专家（Mixture of Experts，MoE）可以按需调用计算资源。遇到熟悉的知识时，标准 Transformer 却缺少直接查表的操作。论文提出**条件记忆**，让模型可以按需访问存储的内容。具体实现 Engram 改造了经典的 $N$ 元组嵌入，可以在 $\mathcal{O}(1)$ 时间内查表。

**主要发现**
- **参数分配**　固定总预算，改变专家计算和静态记忆的占比，损失会呈现 U 形。曲线的低点给出了两者合适的分配比例。
- **实验结果**　在参数量和浮点运算量均相同的条件下，Engram-27B 在知识、推理、代码和数学任务上均优于混合专家基线。
- **机制分析**　早期层可以直接取回熟悉的模式，因而可能把更多层的计算留给复杂推理。
- **系统效率**　词元编号一旦确定，就能提前算出访问地址。借助预取，可以把大型嵌入表放到主机内存，只增加少量推理开销。

## 2. 模块结构

Engram 查出静态的 $N$ 元组记忆，再与主干网络随上下文变化的隐藏状态融合。下图展示了数据流，也可以下载 [draw.io 源文件](drawio/Engram.drawio)。

<p align="center">
 <img width="75%" src="figures/arch.png" alt="Engram 模块结构">
</p>

## 3. 评测结果

### 缩放规律
<p align="center">
 <img width="90%" src="figures/scaling_law.png" alt="容量分配与验证损失">
</p>

---

### 大规模预训练
<p align="center">
 <img width="80%" src="figures/27b_exp_results.png" alt="预训练评测结果">
</p>

---

### 长上下文训练
<p align="center">
 <img width="80%" src="figures/long_context_results.png" alt="长上下文评测结果">
</p>

## 4. Engram 查表示例
<p align="center">
 <img width="80%" src="figures/case.png" alt="查表与门控实例">
</p>

## 5. 运行示例

建议使用 Python 3.8 或更高版本，并安装 PyTorch。
```bash
pip install torch numpy transformers sympy
```
用下面的命令运行独立示例，可以跟踪一次查表和融合的完整过程。
```bash
python engram_demo_v1.py
```

> **注意**　示例只演示 Engram 的数据流，注意力、混合专家和多流残差连接等组件都用简化实现代替。

## 6. 许可
使用 Engram 模型时，请遵守[模型许可协议](LICENSE)。

## 7. 反馈

遇到实现问题，可以到 [Engram 项目的问题区](https://github.com/deepseek-ai/Engram/issues)反馈。
