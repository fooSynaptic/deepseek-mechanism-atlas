# What does MMA mean in FP8 training?

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Matrix multiply-accumulate takes two matrix fragments, multiplies them and adds the product to an accumulator.

$$
D \leftarrow A \times B + D
$$

The symbols denote tiles. One hardware instruction performs many scalar products. A matrix multiplication kernel distributes larger matrices across thread blocks and warps, then repeatedly updates accumulator tiles along the reduction dimension.

On NVIDIA hardware the tensor cores execute these tile operations. Instructions such as WGMMA coordinate work across a warp group. CUDA cores handle surrounding operations such as scaling and high-precision accumulation. The input precision, the internal accumulation precision and the type of the output tensor can all differ.

When a report specifies a promotion interval, check whether it counts scalar reduction elements, tiles or instructions. The distinctions matter when porting the kernel to a different instruction shape.

## Related notes

- [Mechanism questions](README.md)
- [Why partial sums drift](fp8-partial-sum-drift.md)
- [Where does an SM fit in a GPU?](../../06-inference-systems/qa/gpu-sm-term.md)
- [FP8 scaling and accumulation in V3](../06-v3-fp8-dynamic-quantization.md)
