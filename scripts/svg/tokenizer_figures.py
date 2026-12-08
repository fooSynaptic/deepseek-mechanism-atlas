"""A small, reproducible byte-pair example shared by both V1 chapters."""
from overview_figures import Plate, BLUE, TEAL, GOLD, INK, MUTED, PALE, MINT, SAND, LINE


def gen_bbpe_process_example():
    g = Plate("DeepSeek LLM (V1)  /  Byte-level BPE", "How six bytes become two tokens", 442)
    g.text(32, 132, "Example text", 18, MUTED)
    g.text(236, 132, "banban", 21, INK, 700)
    g.text(848, 132, "Illustrative merge order", 16, MUTED, 400, "end")
    for i, (label, tokens, color, bg) in enumerate([
        ("UTF-8 bytes", ["b", "a", "n"] * 2, BLUE, PALE),
        ("Merge b + a", ["ba", "n"] * 2, TEAL, MINT),
        ("Merge ba + n", ["ban"] * 2, GOLD, SAND),
    ]):
        y = 152 + 73*i
        g.text(32, y+35, label, 19, color, 700)
        x = 236
        for token in tokens:
            w = 103 * len(token) - 6
            g.rect(x, y, w, 56, bg, 7)
            if i == 0:
                g.text(x+w/2, y+24, token, 20, INK, 700, "middle")
                g.text(x+w/2, y+45, f"0x{ord(token):02X}", 15, color, 400, "middle")
            else:
                g.text(x+w/2, y+35, token, 21, color, 700, "middle")
            x += w+6
    g.path("M32 376H848", LINE, 1)
    g.text(32, 414, "Vocabulary", 17, INK, 700)
    g.text(236, 414, "100,000 ordinary tokens  +  15 special tokens  =  100,015 IDs", 17, MUTED)
    g.write("docs/figures/v1/bbpe/bbpe-process-example.svg")


if __name__ == "__main__":
    gen_bbpe_process_example()
