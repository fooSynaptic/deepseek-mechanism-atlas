"""Forward-pass scaling and accumulation, DeepSeek-V3 report, Fig. 7."""
from overview_figures import Plate, BLUE, TEAL, GOLD, INK, MUTED, PALE, MINT, SAND, LINE


def gen_v3_fp8_quant():
    g = Plate("DeepSeek-V3  /  FP8 training", "How a matrix product keeps its precision", 512)
    for i, (name, shape, symbol, color, bg) in enumerate([
        ("Activations", "1 x 128 per tile", "X", BLUE, PALE),
        ("Weights", "128 x 128 per block", "W", TEAL, MINT),
    ]):
        x = 32 + 420 * i
        g.text(x, 132, name, 20, color, 700)
        g.text(x + 396, 132, shape, 17, MUTED, 400, "end")
        for j in range(3):
            cx = x + 62 + 136 * j
            g.rect(cx - 62, 150, 124, 56, bg, 7)
            g.text(cx, 185, f"{symbol}{j+1}", 22, color, 700, "middle")
            g.path(f"M{cx} 206v13", color, 2)
            g.rect(cx - 52, 219, 104, 34, color, 5)
            g.text(cx, 242, f"Scale {symbol}{j+1}", 16, "white", 700, "middle")
    g.text(440, 286, "Each matching pair contributes one partial product. Apply its two scales together.",
           17, INK, 400, "middle")
    g.path("M32 309H848", LINE, 1)
    g.text(32, 345, "One reduction interval", 19, INK, 700)
    g.text(848, 345, "128 elements along K", 17, GOLD, 700, "end")
    for i, (title, sub, fg, bg) in enumerate([
        ("Tensor cores", "Multiply FP8 inputs", BLUE, PALE),
        ("Partial sum", "Restore the tile scales", GOLD, SAND),
        ("CUDA cores", "Accumulate in FP32", TEAL, MINT),
    ]):
        x = 32 + 284*i
        g.rect(x, 365, 248, 84, bg, 8)
        g.text(x+124, 398, title, 20, fg, 700, "middle")
        g.text(x+124, 427, sub, 17, INK, 400, "middle")
        if i < 2:
            g.path(f"M{x+254} 407h23", arrow=True)
    g.text(32, 485, "Repeat for the next 128 elements. Keep the running total in FP32.", 17, MUTED)
    for folder in ["diagrams", "docs/figures/v3"]:
        g.write(f"{folder}/v3-fp8-dynamic-quant.svg")


if __name__ == "__main__":
    gen_v3_fp8_quant()
