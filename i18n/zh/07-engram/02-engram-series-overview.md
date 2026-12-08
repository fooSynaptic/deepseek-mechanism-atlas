# Engram 条件记忆如何工作？

> [← 图谱首页](../00-introduction/02-guide.md)

想想你见过上千次的固定搭配。每次遇到它，模型都得花好几层重新拼出含义吗？Engram 给了模型一条捷径。只要知道词元编号，就能查到这个短语对应的向量。前几层还在计算时，系统就可以开始读取。等上下文信息传过来，模型再决定用多少。

![关于条件记忆的三个问题](../09-appendix/material/papers/engram/diagrams/engram-00-series-lineage.svg)

## 拿出多少参数做记忆最划算？

查找表多占一个参数，专家就少一个参数。论文把稀疏参数总量固定下来，只调整两边的比例，结果验证损失画出了一条 U 形曲线。最低点出现在专家拿到约 75%～80% 的稀疏参数、其余留给记忆的时候。在 10B 规模的对照实验里，损失从 1.7248 降到了 1.7109。

![应该给查找表分配多少容量？](../09-appendix/material/papers/engram/diagrams/engram-01-sparsity-allocation.svg)

和论文中预算匹配的基线相比，MMLU、CMMLU、BBH、ARC-Challenge、HumanEval 和 MATH 分别提高了 3.4、4.0、5.0、3.7、3.0 和 2.4 分。一项长上下文检索测试的得分从 84.2 升到了 97.0。

![查表结果从哪里进入主干网络？](../09-appendix/material/papers/engram/diagrams/engram-01b-backbone-placement.svg)

## 从词元编号到残差流

同一段文字可能有好几种写法。Engram 先做 Unicode 规范化、统一大小写等处理。在论文的设置下，有效词表因此缩小了约 23%。接着，模型用统一后的编号组成几段长短不同的序列，都以当前词元结尾。

$$
g_{t,n} = (x^{\prime}_{t-n+1}, \ldots, x^{\prime}_t)
$$

![同一条记忆怎样适应不同上下文？](../09-appendix/material/papers/engram/diagrams/engram-01c-forward-dataflow.svg)

多个哈希函数各自把同一个后缀映射到不同表中的一行。两个后缀即使在一个头上发生碰撞，其他头仍有机会把它们区分开。

$$
z_{t,n,k} = \varphi_{n,k}(g_{t,n}), \quad e_{t,n,k} = E_{n,k}[z_{t,n,k}]
$$

![同一个短语怎样选中多行记忆？](../09-appendix/material/papers/engram/diagrams/engram-01d-multi-head-hash.svg)

把不同长度、不同哈希头查到的向量拼起来，再分别投影成键和值。

$$
e_t = \mathop{\Big\Vert}\limits_{n=2}^{N} \mathop{\Big\Vert}\limits_{k=1}^{K} e_{t,n,k} \in \mathbb{R}^{d_{\mathrm{mem}}}
$$

$$
k_t = W_K e_t, \quad v_t = W_V e_t
$$

假设一段话讲的是河流，最后出现了 “bank”。仅凭末尾几个词查到的记忆却可能和银行有关。好在当前隐藏状态已经读过更长的上文，可以拿它当查询向量，和记忆的键做比较。两者先归一化，再由 sigmoid 门控压低不匹配的值。

$$
\alpha_t = \sigma\left(\frac{\mathrm{RMSNorm}(h_t)^{\top} \mathrm{RMSNorm}(k_t)}{\sqrt{d}}\right), \quad \tilde{v}_t = \alpha_t \cdot v_t
$$

接下来，一次短的因果卷积把附近几个位置经过门控的值混合起来。即使卷积贡献很小，残差通路也能保留当前位置的值。

$$
Y = \mathrm{SiLU}\left(\mathrm{Conv1D}(\mathrm{RMSNorm}(\tilde{V}))\right) + \tilde{V}
$$

$$
H^{(\ell)} \leftarrow H^{(\ell)} + Y
$$

![门控后的值如何回到主干？](../09-appendix/material/papers/engram/diagrams/engram-01e-residual-step78.svg)

如果模型有多条残差流，查一次表就够了。每条流有自己的门，可以从同一份记忆中取用不同的比例。

$$
\alpha_t^{(m)} = \sigma\left(\frac{\mathrm{RMSNorm}(h_t^{(m)})^{\top} \mathrm{RMSNorm}(W_K^{(m)} e_t)}{\sqrt{d}}\right)
$$

## 记忆表能放在显卡之外吗？

词元编号一确定，主机就能算出哈希地址，提前发起读取。从这时到隐藏状态抵达 Engram 层，中间几层的计算时间都可以用来掩盖读取延迟。

$$
L_{\mathrm{pool}}(N_{\mathrm{token}}, S_{\mathrm{layer}}) < \sum_{i=1}^{k-1} t_{\mathrm{exec}}(i)
$$

![两个节点如何共用一张嵌入表？](../09-appendix/material/papers/engram/diagrams/engram-02-cxl-pooling.svg)

借助计算快速链路（Compute Express Link，CXL），多台主机可以共享一个更大的内存池。原型系统用 8 个节点和容量为 256 GB 的内存卡组成 4 TB 的池，聚合带宽达到 512 GB/s。单次请求要等多久，仍取决于它实际走过的那条路径。

![嵌入表的一行可以存在哪里？](../09-appendix/material/papers/engram/diagrams/engram-02b-cxl-hardware-topology.svg)

这趟往返会让解码慢多少？在 Qwen3-4B 上，从本地动态随机存取存储器（DRAM）换到 CXL 后，吞吐量从每秒 5,683.7 个词元降到 5,614.4 个，下降约 1.2%。换一个批大小，或把第一个记忆层往前挪，留给预取的时间都会变。

![查表能赶在记忆层开始之前完成吗？](../09-appendix/material/papers/engram/diagrams/engram-02c-cxl-cache-access.svg)

## 让高频短语独占一行会怎样？

Engram-Nine 给高频键分配独立的行，长尾键继续走哈希。消融实验改变了受保护的高频键数量。把损失曲线和门控统计放在一起看，就能知道训练中模型是否一直偏爱高频区。

![最常用的键需要独占一行吗？](../09-appendix/material/papers/engram/diagrams/engram-03-hot-cold-tier.svg)

![高频键独占表行，长尾键共享存储](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig1-two-tier-architecture.png)

![不同分配方式下的验证损失](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table3-val-loss-summary.png)

训练途中，冷热两区的使用量会发生反转。消除高频键碰撞的几个版本大约在第 2,000～2,750 次迭代出现反转，哈希对照组则在第 3,000 次左右。一种解释是碰撞起到了正则化作用，但仅凭反转时间还无法证实这一点。

![训练中冷热两区的使用量发生反转](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig2-hot-cold-flip.png)

![冷热两区的使用量何时反转？](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table4-flip-timing.png)

![保护多少个高频键最有效？](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table5-nhot-ablation.png)

一个罕见短语即使每次都把门开到最大，也很难撼动整体均值。常见短语的门只要稍微开大一点，整条曲线就可能跟着走。想弄清原因，可以把各层的门值按短语出现频率分组来看。

![门控权重随训练步数的变化](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig3-gate-evolution.png)

![按词频分组比较门控权重](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/table6-alpha-bucket.png)

![门控偏好和访问频率的差异](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig4-gate-mismatch.png)

![不同层的门控权重何时反转？](../09-appendix/material/papers/engram/assets/figures/nine-2601.16531/fig5-layer-alpha-reversal.png)

## 图像生成里也能查表吗？

Tiny-Engram 在 Stable Diffusion 和扩散 Transformer 中使用罕见的触发词元，为个性化生成取回指定概念。这里，触发词和概念的对应关系由人指定。语言里同一个后缀可以出现在截然不同的语境中，所以还得靠上下文把关。

![提示里的哪些位置会被记忆更新？](../09-appendix/material/papers/engram/diagrams/engram-04-tiny-engram-vision.svg)

## 参考资料

- [Engram and conditional memory](../09-appendix/material/papers/engram/src/engram-2601.07372.pdf)
- [Memory pooling with CXL](../09-appendix/material/papers/engram/src/cxl-2603.10087.pdf)
- [Hot and cold tiers in Engram-Nine](../09-appendix/material/papers/engram/src/hot-tier-2601.16531.pdf)
- [Tiny-Engram for visual generation](../09-appendix/material/papers/engram/src/tiny-engram-2605.20309.pdf)
