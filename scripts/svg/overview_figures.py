"""Render the overview plates. Full tensor diagrams stay with the detailed chapters."""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
INK, MUTED, LINE = "#162c42", "#4a6176", "#d5e1e9"
BLUE, TEAL, GOLD = "#245ab9", "#087766", "#aa521b"
PALE, MINT, SAND = "#e5edff", "#dcf3eb", "#fff0dc"
GREY = "#e7edf2"


class Plate:
    def __init__(self, topic, title, height=330):
        self.s = ['<?xml version="1.0" encoding="UTF-8"?>',
                  f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}" role="img" aria-labelledby="label">',
                  f'<title id="label">{escape(title)}</title>',
                  '<style>text{font-family:Arial,Helvetica,sans-serif}</style>',
                  '<defs><marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#526e82"/></marker></defs>']
        self.rect(0, 0, 880, height, '#fbfdff', 0)
        self.text(32, 35, topic.upper(), 14, BLUE, 700)
        self.text(32, 72, title, 26, INK, 700)
        self.path("M32 94H848",LINE,1)

    def text(self,x,y,label,size=17,color=INK,weight=400,anchor='start'):
        self.s.append(f'<text class="plate-label" x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(label))}</text>')

    def rect(self,x,y,w,h,fill,r=4):
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>')

    def path(self,points,color=MUTED,width=2,arrow=False):
        end=' marker-end="url(#arrow)"' if arrow else ''
        self.s.append(f'<path d="{points}" stroke="{color}" stroke-width="{width}" fill="none" stroke-linecap="round"{end}/>')

    def dot(self,x,y,r,color):
        self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def write(self,filename):
        target = ROOT / filename
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text('\n'.join(self.s+['</svg>','']),encoding='utf-8')


def token_flow():
    g=Plate('01    /    Decoder','One more token, one pass through the model',320)
    for i,(name,sub,color,bg) in enumerate([
        ('Embed','Token ID',BLUE,PALE),('Attend','Read context',TEAL,MINT),
        ('Route','Mix experts',GOLD,SAND),('Predict','Next-token scores',BLUE,PALE)]):
        x=32+214*i
        g.rect(x,120,174,128,bg,10)
        if i==0:
            for j,h in enumerate([24,13,31,19,27,11,23]):
                g.rect(x+47+12*j,169-h,8,h,color,2)
        elif i==1:
            for j in range(7):
                g.rect(x+39+14*j,141,10,27,color if j in (0,3,6) else '#a6d6c9',2)
            for j in (0,3,6):
                g.path(f'M{x+44+j*14} 139L{x+86} 130',color,1.6)
        elif i==2:
            for j in range(6):
                g.dot(x+42+j*18,165,6,color if j in (1,4) else '#efc9a9')
            g.path(f'M{x+60} 158L{x+87} 138L{x+114} 158',color)
            g.dot(x+87,138,5,color)
        else:
            for j,w in enumerate([84,51,24]):
                g.rect(x+45,138+12*j,w,7,color if not j else '#87a9e1',2)
        g.text(x+87,201,name,21,INK,700,'middle')
        g.text(x+87,228,sub,16,MUTED,400,'middle')
        if i<3:g.path(f'M{x+181} 184h25',arrow=True)
    g.path('M246 259v8h388v-8',TEAL,1.6)
    g.text(440,295,'Repeat across transformer blocks',16,TEAL,700,'middle')
    g.write('diagrams/deepseek-version-quick.svg')


def map_of_costs():
    g=Plate('07    /    Measurement','Four questions for a slow request',380)
    for i,(tag,q,a,c) in enumerate([
        ('State','How much history stays resident?','KV bytes per token',BLUE),
        ('Compute','Which experts run for this token?','Active weights and dispatch',TEAL),
        ('Generation','How much of the draft survives?','Accepted tokens per pass',GOLD),
        ('Training','How long is a successful solution?','Tokens per verified answer',BLUE)]):
        y=139+i*62
        g.rect(32,y-21,5,27,c,2)
        g.text(51,y,tag,17,c,700)
        g.text(181,y,q,18)
        g.text(602,y,a,16,MUTED,600)
        if i!=3:g.path(f'M32 {y+23}H848',LINE,1)
    g.write('diagrams/deepseek-version-lineage.svg')


def memory():
    g=Plate('02    /    Multi-head latent attention','What survives the current step?',347)
    g.text(32,132,'Stored per position and layer',18,TEAL,700)
    g.text(848,132,'576 scalars',20,TEAL,700,'end')
    g.rect(32,151,721,55,TEAL,6)
    g.rect(757,151,91,55,BLUE,6)
    g.text(54,185,'Joint KV latent     512',20,'white',700)
    g.text(802,185,'64',20,'white',700,'middle')
    g.path('M802 211v19H680',BLUE,1.6)
    g.text(667,236,'Rotary key shared by all heads',16,BLUE,600,'end')
    g.rect(32,262,816,58,GREY,7)
    g.text(52,297,'Current step only',18,INK,700)
    g.text(258,297,'Query projections and attention scores can be discarded.',17,MUTED)
    g.write('docs/figures/overview/mla-cache.svg')


def selection():
    g=Plate('03    /    Sparse attention','A small index chooses the full vectors to read',364)
    xs=[247+j*51 for j in range(12)]
    g.text(32,145,'Index scores',18,INK,700)
    g.text(32,169,'All 12 positions',16,MUTED)
    g.text(32,226,'Selected keys',18,INK,700)
    g.text(32,250,'Top 3 in this example',16,MUTED)
    for j,(x,h) in enumerate(zip(xs,[20,39,62,17,30,14,52,26,11,37,68,19])):
        on=j in (2,6,10)
        g.rect(x,180-h,36,h,BLUE if on else '#c3d2e4',3)
        if on:g.path(f'M{x+18} 185v25',arrow=True)
        g.rect(x,218,36,38,TEAL if on else GREY,5)
        g.text(x+18,243,j+1,16,'white' if on else MUTED,600,'middle')
    g.path('M32 282H848',LINE,1)
    g.text(32,316,'Main attention',18,TEAL,700)
    g.text(207,316,'Fetch positions 3, 7 and 11, then compute new attention weights.',17)
    g.write('docs/figures/overview/dsa-selection.svg')


def kv():
    g=Plate('04    /    DeepSeek-V4 memory','How two layer types store the same 128 tokens',366)
    for i,(left,right,n,c) in enumerate([('Input','128 tokens',128,MUTED),('CSA layer','32 entries',32,BLUE),('HCA layer','1 entry',1,TEAL)]):
        y=121+65*i
        g.text(32,y+23,left,18,INK,700)
        for j in range(n):
            pitch=544/n
            g.rect(167+j*pitch,y,pitch-(1.25 if n==128 else 2.5),32,c,1 if n==128 else 3)
        g.text(848,y+23,right,18,c,600,'end')
    g.text(32,329,'The exact local window is stored separately. Bar divisions show groups of input tokens.',17,MUTED)
    g.write('docs/figures/overview/kv-groups.svg')


def experts():
    g=Plate('05    /    Mixture of experts','A larger pool with a small active subset',372)
    for row,(v,n,active,shared) in enumerate([('DeepSeek-V2',160,6,2),('DeepSeek-V3',256,8,1)]):
        y=119+108*row
        g.text(32,y+35,v,20,INK,700)
        g.text(32,y+61,'Routed experts',15,MUTED)
        for j in range(n):
            g.dot(184+13*(j%32),y+8+10*(j//32),4,BLUE if j in [4,12,17,30,44,137,188,245][:active] else '#cddbe8')
        g.text(634,y+32,f'{active} of {n} selected',19,BLUE,700)
        g.text(634,y+60,f'+ {shared} shared '+('expert' if shared==1 else 'experts'),16,MUTED)
    g.text(32,345,'One dot per routed expert. The example highlights a possible selection for one token.',17,MUTED)
    g.write('docs/figures/overview/expert-routing.svg')


def reward():
    g=Plate('06    /    Policy optimization','Where does the baseline come from?',346)
    for i,(method,one,two,a,b,c,bg) in enumerate([
        ('PPO','Value model','Predict a state value','Advantage estimate','Use returns and values',BLUE,PALE),
        ('GRPO','Group of completions','Score the same prompt','Relative advantage','Compare within the group',TEAL,MINT)]):
        y=119+i*108
        g.text(32,y+49,method,22,c,700)
        for x,t,detail in [(153,one,two),(532,a,b)]:
            g.rect(x,y,316,84,bg,8)
            g.text(x+18,y+33,t,19,c,700)
            g.text(x+18,y+60,detail,16,MUTED)
        g.path(f'M480 {y+42}h40',arrow=True)
    g.write('docs/figures/overview/advantage.svg')


if __name__ == '__main__':
    token_flow()
    memory()
    selection()
    kv()
    experts()
    reward()
    map_of_costs()
