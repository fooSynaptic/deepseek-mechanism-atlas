"""Rebuild the README chart and the reader's three budget views from the public grid."""
import json
from math import log10

if __package__:
    from .overview_figures import Plate, ROOT, BLUE, TEAL, GOLD, LINE, INK, MUTED
else:
    from overview_figures import Plate, ROOT, BLUE, TEAL, GOLD, LINE, INK, MUTED

LAB = ROOT / "experiments/v1-isoflop"
BUDGETS = [(3e18, '3 x 10¹⁸', BLUE), (1e19, '1 x 10¹⁹', TEAL), (3e19, '3 x 10¹⁹', GOLD)]


def series():
    records = json.loads((LAB / "published_grid.json").read_text())["jobs"]
    valid = [r for r in records if r["ok"] and r["best_val_bpb"] is not None]
    return [sorted((r for r in valid if r["c_flops"] == c), key=lambda r: r["M"])
            for c, _, _ in BUDGETS]


def draw(destination, focus=None):
    groups = series()
    chosen = 0 if focus is None else focus
    g = Plate("Scaling laws  /  IsoFLOP experiment", "A shallow slope and a steep climb", 488)

    def mark(x, y, i, r=4.5):
        color = BUDGETS[i][2]
        if i == 0:
            g.dot(x, y, r, color)
        elif i == 1:
            g.rect(x-r, y-r, 2*r, 2*r, color, 1)
        else:
            g.s.append(f'<path d="M{x} {y-r-1}l{r+1} {2*r+1}h{-2*r-2}Z" fill="{color}"/>')

    def plot(left, right, lo, hi, ymin, ymax, xticks, yticks, indexes, decimals):
        def sx(m):
            return left + (right-left)*log10(m/lo)/log10(hi/lo)

        def sy(v):
            return 376 - (v-ymin)/(ymax-ymin)*188

        for v in yticks:
            g.path(f'M{left} {sy(v)}H{right}', LINE, 1)
            g.text(left-10, sy(v)+5, f'{v:.{decimals}f}', 15, MUTED, 400, 'end')
        for v in xticks:
            g.text(sx(v), 401, str(v), 15, MUTED, 400, 'middle')
        g.path(f'M{left} 184V376H{right}', MUTED, 1)
        for i in indexes:
            points = [(sx(r["M"]/1e9), sy(r["best_val_bpb"]), r["unique_train_tokens"])
                      for r in groups[i] if lo <= r["M"]/1e9 <= hi]
            for (x1,y1,a), (x2,y2,b) in zip(points, points[1:]):
                dash = ' stroke-dasharray="4 5"' if a != b else ''
                g.s.append(f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{BUDGETS[i][2]}" stroke-width="2.4"{dash}/>')
            for x,y,_ in points:
                mark(x,y,i,4.2 if left < 100 else 5.5)

    g.text(32, 128, 'Training FLOPs', 17, INK, 700)
    for i, (_, budget, color) in enumerate(BUDGETS):
        x = 207 + i*131
        if focus is None or focus == i:
            mark(x,122,i,5)
            g.text(x+14,128,budget,17,color,700)
    g.text(848,128,f'{sum(map(len,groups)) if focus is None else len(groups[focus])} measured runs',17,MUTED,400,'end')
    g.text(32, 164, 'Held-out bits per byte  ↓', 17, INK, 700)
    g.text(574, 164, f'Near the low point  /  {BUDGETS[chosen][1]}', 17, BUDGETS[chosen][2], 700)
    plot(69, 527, .145, 56, .6, 2.5, [.2,.5,1,2,5,10,20,45], [.6,1,1.5,2,2.5],
         range(3) if focus is None else [focus], 1)
    zoom = [
        (.16,.9,.97,1.07,[.2,.4,.8],[.98,1.02,1.06]),
        (.31,6.7,.74,1.1,[.4,.8,1.6,3.2,6.4],[.8,.9,1,1.1]),
        (.84,10,.69,.97,[1,2,4,8],[.7,.8,.9]),
    ]
    plot(620,840,*zoom[chosen],[chosen],2)
    g.text(440, 438, 'Model cost in billions of FLOPs per token  /  log scale', 17, INK, 700, 'middle')
    g.text(440, 469, 'Each mark is a training run. Dashed segments connect different corpus snapshots.', 16, MUTED, 400, 'middle')
    g.write(destination)


def reader_views(out):
    folder = out / 'isoflop'
    folder.mkdir(exist_ok=True)
    for i in range(3):
        draw(folder / f'budget-{i}.svg', i)
    rows = [[{k: r[k] for k in ('arch_id','M','D_tokens','best_val_bpb','unique_train_tokens')}
             for r in group] for group in series()]
    (folder / 'runs.json').write_text(json.dumps(rows), encoding='utf-8')


if __name__ == '__main__':
    draw(LAB / 'isoflop.svg')
