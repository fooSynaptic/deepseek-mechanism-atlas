# Where does an SM fit in a GPU?

> [← Atlas contents](../../00-introduction/02-guide.md)

When a GPU launches a kernel, each thread block runs on one of its streaming multiprocessors (SMs). The SM schedules groups of threads and executes their instructions. It can keep several blocks ready at once if they fit within its register and shared-memory limits.

![GPU sm hierarchy](../figures/gpu-sm-hierarchy.svg)

## Follow a matrix tile

A tile starts in high-bandwidth memory (HBM) and may already be in the chip-wide L2 cache. Threads cooperate to stage reusable data in shared memory. Registers hold operands and partial results close to the execution units. Tensor cores execute matrix operations, while other instructions handle addressing, reductions, scaling and control flow.

If a warp is waiting for data, the SM can issue an instruction from another warp that’s ready. Keeping more warps around helps until you run short of something else. For instance, a kernel that needs many registers per thread may fit fewer blocks or have to spill values to memory.

This hierarchy explains why the location of FP32 promotion matters. A register-level handoff within a kernel has a different cost from writing every intermediate result back to HBM.