# Where does an SM fit in a GPU?

> [← Atlas](../../README.md) · [Release history](../../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A streaming multiprocessor (SM) schedules groups of threads and executes their instructions. A GPU has many SMs. A thread block runs on one SM, which can keep multiple blocks resident if register and shared-memory usage permit.

![GPU sm hierarchy](../figures/gpu-sm-hierarchy.svg)

## Follow a matrix tile

A tile starts in high-bandwidth memory (HBM) and may already be in the chip-wide L2 cache. Threads cooperate to stage reusable data in shared memory. Registers hold operands and partial results close to the execution units. Tensor cores execute matrix operations, while other instructions handle addressing, reductions, scaling and control flow.

A warp waiting for a memory dependency can yield execution opportunities to another ready warp. Adding resident warps helps only until another resource becomes limiting. Excessive register pressure can reduce the number of resident blocks or trigger spills.

This hierarchy explains why the location of FP32 promotion matters. A register-level handoff within a kernel has a different cost from writing every intermediate result back to HBM.

## Related notes

- [Reading Jiangzijun on DSpark](../../reports/zhihu-jiangzijun-dspark-highlights-20260627.md)
- [Speculative decoding and DSpark](../dspark-speculative-decoding.md)
- [Mechanism questions](README.md)
- [What does MMA mean in FP8 training?](fp8-mma-term.md)
- [Is speculative decoding limited by memory or arithmetic?](spec-decode-compute-vs-memory-bound.md)
