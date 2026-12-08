# 推测采样为什么能保持目标分布？

> [← 图谱首页](../../00-introduction/02-guide.md)

如果草稿模型比目标模型更爱选某个词元，怎么修正偏差，又不用推倒重来？固定已经接受的前缀，记草稿分布为 $q$，目标分布为 $p$。要找回 $p$，得把词元 $x$ 到达输出的两种方式都算上。它可以直接通过验证，也可能在拒绝另一个候选后被抽中。

## 两个互斥的事件

从 $q$ 中抽取 $X$，再独立地从 $[0,1]$ 上均匀抽取 $U$。记候选为 $x$ 时通过验证的条件概率为 $\alpha(x)$。

$$
E_{\mathrm{acc}}(x) \;=\; \{ X = x \;\land\; U \le \alpha(x) \}.
$$

$$
E_{\mathrm{rej}}(x) \;=\; \{ \text{拒绝} \} \;\land\; \{ X' = x \},
$$

第一种情况要求小模型先提出 $x$，再通过均匀随机数检验。第二种情况下，原先被拒绝的是哪个词元并不重要，只需要替代词元 $X'$ 恰好等于 $x$。

$$
P\bigl(E_{\mathrm{acc}}(x)\bigr)=P(X{=}x)\cdot P(U\le\alpha(x)\mid X{=}x)=q(x)\,\alpha(x).
$$

$$
\pi(x)=P\bigl(E_{\mathrm{acc}}(x)\bigr)+P(\mathrm{reject})\,p_{\mathrm{resample}}(x).
$$

把条件概率展开，就能看到提出 $x$ 的概率 $q(x)$ 是怎么乘进来的。

$$
P\bigl(E_{\mathrm{acc}}(x)\bigr)
= P(X{=}x) \cdot P(U \le \alpha(x) \mid X{=}x)
= q(x)\,\alpha(x).
$$

$$
\pi(x)
= \underbrace{P\bigl(E_{\mathrm{acc}}(x)\bigr)}_{q(x)\alpha(x)}
+ \underbrace{P(\mathrm{reject})\cdot p_{\mathrm{resample}}(x)}_{\text{拒绝后重新采样}}.
$$

## 先保留两种分布重合的部分

对每个词元，能直接接受的概率最多是草稿提供的概率和目标需要的概率中较小的那个。把这部分全部保留，就能在这种配对方式下尽量少拒绝。

$$
q(x)\,\alpha(x) = \min\bigl(q(x),\, p(x)\bigr).
$$

$$
\alpha(x) = \min\!\left(1,\ \frac{p(x)}{q(x)}\right).
$$

只有真正抽到的候选才需要算比值，此时 $q(x)>0$。即使小模型从来不会提出某个词元，也仍有机会在修正时抽到它。

## 把缺少的概率补回去

$$
p(x) - \min\bigl(q(x),p(x)\bigr) = \max\bigl(0,\, p(x) - q(x)\bigr).
$$

$$
p_{\mathrm{resample}}(x) = \frac{\max\bigl(0,\, p(x) - q(x)\bigr)}{Z}, \qquad Z = \sum_{x'} \max\bigl(0,\, p(x') - q(x')\bigr).
$$

归一化常数 $Z$ 恰好等于发生拒绝的概率。若 $p=q$，它就是零，程序也根本不会进入修正分支。

$$
\min(a,b) + \max(0,\, a-b) = a.
$$

$$
P(\mathrm{reject}) = 1 - \sum_x q(x)\,\alpha(x) = 1 - \sum_x \min\bigl(q(x),p(x)\bigr) = Z.
$$

$$
\pi(x) = \underbrace{q(x)\,\alpha(x)}_{\min(q,p)} + \underbrace{P(\mathrm{reject})\cdot p_{\mathrm{resample}}(x)}_{Z \cdot \frac{\max(0,p-q)}{Z}} = \min\bigl(q(x),p(x)\bigr) + \max\bigl(0,\, p(x)-q(x)\bigr) = p(x).
$$

如果只有两种词元，小模型按 $q=(0.8,0.2)$ 来猜，目标却想要 $p=(0.5,0.5)$。平均每 100 次提议，第一种保留 50 次，第二种的 20 次全部保留，直接接受的概率就是 $(0.5,0.2)$。剩下的 $0.3$ 全用来补第二种，合起来正好是 $(0.5,0.5)$。

每接受一个前缀，就以它为条件重复上面的推导。遇到第一次拒绝，作废后面草稿的状态，从修正后的序列重新开始。
