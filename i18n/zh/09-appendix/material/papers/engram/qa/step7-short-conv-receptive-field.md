# 空洞因果卷积究竟读了哪几个位置？

> [← 图谱首页](../../../../../00-introduction/02-guide.md)

宽度为 w、膨胀率为 d 的因果滤波器会读当前位置，再往前读 w − 1 个位置，每次间隔 d 步。

$$
t,\; t-d,\; t-2d,\; \ldots,\; t-(w-1)d
$$

![短卷积带来了什么变化？](../diagrams/engram-01h-rf-change-impact.svg)

从位置 0 数到位置 9，中间有 9 段间隔，把首尾都算上就是 10 个位置。公式里多出来的 1 就来自这里。

$$
\boxed{\mathrm{RF}_{\mathrm{seq}} = 1 + (w-1)\,d}
$$

![四个采样点怎样覆盖十个位置？](../diagrams/engram-01g-rf-one-position.svg)

宽度为 4、膨胀率为 3 时，卷积依次读取偏移为 0、3、6、9 的值。这次跳过的位置，到后面的时间步仍然可以用到。

$$
\underbrace{t-9}_{\text{采样点 0}}\;\cdots\; \underbrace{t-6}_{\text{采样点 1}}\;\cdots\; \underbrace{t-3}_{\text{采样点 2}}\;\cdots\; \underbrace{t}_{\text{采样点 3}}
\quad\Rightarrow\quad \mathrm{RF}_{\mathrm{seq}} = t - (t-9) + 1 = 10
$$

![门控后的值如何回到主干？](../diagrams/engram-01e-residual-step78.svg)

卷积读的是经过门控的记忆向量。每个向量本身就可能代表多个词元，所以仅凭卷积跨度，还算不出有多少原始词元能影响最终输出。

$$
Y = \mathrm{SiLU}(\mathrm{Conv1D}(\mathrm{RMSNorm}(\tilde{V}))) + \tilde{V}
$$

![训练和解码都只读取这四个位置](../diagrams/engram-01f-rf10-train-infer.svg)
