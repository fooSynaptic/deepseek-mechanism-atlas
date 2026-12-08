# 把专家拆得更细

> [← 图谱首页](../../00-introduction/02-guide.md)

原来有 16 个专家，每个词元选 2 个。把每个专家拆成 4 个窄网络，再从 64 个里选 8 个。暂时不计路由和通信开销，实际激活的中间层总宽度基本没变。

$$
K \times d_{\mathrm{ffn}}
\;\approx\;
mK \times \frac{d_{\mathrm{ffn}}}{m}
$$

![把一个大专家拆成多个小专家](../figures/v2/moe-fine-grained-segmentation.png)

路由器现在可以把不同专长的小块搭配起来。选好以后，层输出仍然按权重混合各个变换。

$$
\sum_{i \in \mathcal{S}_t} g_{i,t}\,\mathrm{FFN}_i(u_t),
\quad |\mathcal{S}_t| = K
$$

## 可选的组合增加了多少？

$$
\boxed{\;\#\text{sets} = \binom{N}{K}\;}
$$

$$
\frac{\binom{mN}{mK}}{\binom{N}{K}} = \frac{(mN)!\,K!\,(N-K)!}{(mK)!\,(mN-mK)!\,N!}
$$

![细分专家怎样增加可选组合？](../figures/v2/moe-fine-grained-combinatorics.png)

16 选 2 有 120 种组合，64 选 8 则有 4,426,165,368 种。激活宽度相近时，候选集合的数量增加到了约 3,700 万倍。

这个数字只数了可能的组合。训练中用过多少种、是否真的学到了不同功能，还取决于共享专家、设备限制和路由之间的相关性。矩阵变窄、通信目的地变多之后，即使浮点运算数一样也可能跑得更慢。

## 参考资料

- [arXiv 2401.06066](https://arxiv.org/abs/2401.06066)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
