# What does MMA mean in FP8 training?

> [← Atlas contents](../../00-introduction/02-guide.md)

Matrix multiply-accumulate takes two matrix fragments, multiplies them and adds the product to an accumulator.

$$
D \leftarrow A \times B + D
$$

Each symbol here stands for a tile, so a single instruction can perform many scalar products. For a larger matrix, the kernel divides the work among thread blocks and warps. Each pass along the reduction dimension adds another contribution to the same accumulator tile.

On NVIDIA hardware the tensor cores execute these tile operations. Instructions such as WGMMA coordinate work across a warp group. CUDA cores handle surrounding operations such as scaling and high-precision accumulation. The input precision, the internal accumulation precision and the type of the output tensor can all differ.

When a report specifies a promotion interval, check whether it counts scalar reduction elements, tiles or instructions. The distinctions matter when porting the kernel to a different instruction shape.