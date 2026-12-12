# GPU 通信原语

> [← 图谱首页](../../00-introduction/02-guide.md)

假设 GPU 0 手里有两个数 `[1, 2]`，GPU 1 手里有 `[10, 20]`。通信完成后，你希望每张卡拿到什么？把这个问题答清楚，就能选出合适的通信原语。这里每张 GPU 都是同一通信组中的一个参与者，称为 **rank**，下文记作 R0、R1。集合通信规定整组参与者应当得到什么结果，NCCL 等通信库负责安排数据沿实际链路传输。

## 同一份输入，四种原语会输出什么？

逐行看下面的结果。遇到归约，按相同位置相加；遇到分发或收集，跟踪原来的数去了哪里。

| 操作 | R0 得到 | R1 得到 | 怎样算出来 |
| --- | --- | --- | --- |
| AllGather | `[1, 2, 10, 20]` | `[1, 2, 10, 20]` | 按 rank 顺序拼接两份分片，每张卡都拿完整向量。 |
| ReduceScatter | `[11]` | `[22]` | 对应位置先相加，再把结果切开，每卡拿一片。 |
| AllReduce | `[11, 22]` | `[11, 22]` | 对应位置相加，每卡拿完整的和。 |
| AllToAll | `[1, 10]` | `[2, 20]` | 每个发送方把第一项交给 R0，第二项交给 R1。 |

只盯着 10 看一遍。AllGather 让两张卡都看到 10。AllToAll 把 10 交给 R0。两种归约都让 10 参与计算，得到 1 + 10 = 11。如果把 **ReduceScatter 的输出**再交给 AllGather，两张卡就都拿到了 `[11, 22]`，结果与 AllReduce 一致。数据并行训练同步梯度时，这里相加的可以是不同模型副本对同一个参数算出的梯度。

## 换分片轴，究竟换了什么？

把这四个数排成一个全局矩阵，行表示**来源设备**，列表示**目的设备**。一开始，R0 拿第一行 `[1, 2]`，R1 拿第二行 `[10, 20]`。AllToAll 完成后，R0 拿第一列 `[1, 10]`，R1 拿第二列 `[2, 20]`。全局坐标（来源 1，目的 0）上的数仍然是 10，持有它的设备从 R1 变成了 R0。

把设备轴记为 $X$，这一步可以写成 $[S_X,D]\rightarrow[S,D_X]$。下标在哪一维，就表示各 GPU 沿哪一维分工。如果每个格子装的是宽度为 $H$ 的向量，整个向量一起移动。熟悉的写法 $[A,B_X]\rightarrow[A_X,B]$ 也能描述同一次交换，取 $A$ 为目的维、$B$ 为来源维即可。只在一张 GPU 上做转置，可以重排本卡的数据；要取得另一张卡手里的那一块，仍得通过通信。

## 落到 GPU，发送缓冲区怎样切？

等长交换时，NCCL 的 `ncclAlltoAll` 接收的是**发给每个对端的元素数**。四张卡、每个对端 $H$ 个元素，本卡的发送缓冲区就有 $4H$ 个元素。第 $d$ 块发给设备 $d$，接收端按来源 rank 的顺序放置各块。发给自己的那一块可以在本机交付。

如果只想从一张卡发一段连续缓冲区，可以让发送端调用 `ncclSend`，接收端配对调用 `ncclRecv`。两端约定相同的元素数和数据类型。把发往不同对端的收发放进一个 NCCL group，可以让多笔传输共同推进，也能实现每对设备长度不同的交换。还有几种以单个 rank 为中心的原语：Broadcast 把它手里的同一份数据复制给大家，Reduce 把按位置归约的结果放到它手里，Gather 把大家的分块收给它，Scatter 从它手里给大家各发一块。

MoE 每批发多少行由路由结果决定。实现可以把不同目的地的分块补齐到同一容量，也可以只打包有效行，按实际长度交换。PyTorch 的 `all_to_all_single` 支持后一种方式，分别传入沿第零维切分的发送长度和接收长度。缓冲区形状为 $[n,H]$ 时，这里的长度单位是**行**。往下换算，一次底层发送如果要传 3 行，就是 $3H$ 个元素。收发两端必须事先知道相符的长度，动态路由时可以先交换这些计数。

## MoE 用到了其中哪几步？

一次专家并行前向中，词元从原设备出发。第一次 AllToAll 交换隐藏向量，让每位专家拿到要处理的词元。第二次交换把专家输出送回去，原设备按词元位置和门控权重求和。可以[跟着同一批词元走完两次交换](moe-expert-parallel-ep.md)，对照每张卡的发送长度和接收形状。

## 参考资料

- [NVIDIA NCCL · collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html)
- [NVIDIA NCCL · point-to-point communication](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/p2p.html)
- [PyTorch · all_to_all_single](https://docs.pytorch.org/docs/2.9/distributed.html#torch.distributed.all_to_all_single)
- [How To Scale Your Model · sharded transposition](https://jax-ml.github.io/scaling-book/sharding/#our-final-communication-primitive-the-alltoall)
