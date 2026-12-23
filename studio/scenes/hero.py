import sys, json, datetime as D, numpy as np, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(f'{HERE}/data/activity.json'))
F5 = {'H': ['10001','10001','10001','11111','10001','10001','10001'], 'A': ['01110','10001','10001','11111','10001','10001','10001'],
      'R': ['11110','10001','10001','11110','10100','10010','10001'], 'S': ['01111','10000','10000','01110','00001','00001','11110']}
F4 = {'B': ['1110','1001','1001','1110','1001','1001','1110'], 'A': ['0110','1001','1001','1111','1001','1001','1001'],
      'D': ['1110','1001','1001','1001','1001','1001','1110'], 'H': ['1001','1001','1001','1111','1001','1001','1001'],
      'N': ['1001','1101','1101','1011','1011','1001','1001']}
def word(w, F):
    rows = ['0'.join(F[c][r] for c in w) for r in range(7)]
    return np.array([[int(x) for x in r] for r in rows])
W1, W2 = word('HARSH', F5), word('BADHAN', F4); assert W1.shape == W2.shape == (7, 29)
today = D.date.fromisoformat(A['snapshot']); end = today+D.timedelta(days=(5-today.weekday()) % 7); start = end-D.timedelta(days=58*7-1)
day = lambda d: f'{d.day} {d:%b %Y}'.upper()
pos, act, src, let, ph = [], [], [], [], []
P = 1.08
for band, W in enumerate((W1, W2)):
    for c in range(29):
        for r in range(7):
            d = start+D.timedelta(days=(band*29+c)*7+r); k = d.isoformat()
            l, g = A['leetcode'].get(k, 0), A['github'].get(k, 0)
            pos.append(((c-14)*P, -((r-3)*P + (band-.5)*P*8.1))); act.append(l+g); src.append(0 if l >= g else 1)
            let.append(W[r, c]*(band+1)); ph.append(c/29*.75 + band*.12 + r*.012)
pos, act, src, let, ph = map(np.array, (pos, act, src, let, ph)); N = len(pos)
H0 = .16
hA = np.where(act > 0, .55+1.25*np.sqrt(act), H0); hB = np.where(let > 0, 1.15, H0)
quiet, lc, gh = lin('#4A5080'), lin('marigold'), lin('green')
cA = np.where((act > 0)[:, None], np.where((src == 0)[:, None], lc, gh), quiet)
cB = np.where((let > 0)[:, None], np.where((let == 1)[:, None], lin('marigold'), lin('rani')), quiet)
FPS = 14; T = 8.6; NF = int(FPS*T)
def state(t):
    """t in 0..1 : name -> wave -> year -> wave -> name"""
    s = t*T
    up = ease((s-2.7-ph*1.2)/.95); dn = ease((s-6.3-ph*1.2)/.95)
    return up-dn                      # 0 = name, 1 = year of work
def frame(t, sc):
    k = state(t); mid = np.sin(np.pi*k)
    h = hB*(1-k)+hA*k + mid*.3; col = cB*(1-k)[:, None]+cA*k[:, None]
    p = np.stack([pos[:, 0], pos[:, 1], h/2+.22], 1); half = np.stack([np.full(N, .47), np.full(N, .47), h/2], 1)
    sc['b'].set(p, half, col)
    a = 2*math.pi*(t-.05); g = float(ease(k.mean())); aim(sc['cam'], (0, -1.25+.5*g, .4+.6*g), 55+2.8*g, -4+5*math.sin(a), 50+3.5*math.cos(a), lens=52)
def build():
    s, cam = setup(*envsize(1200, 600)); studio()
    b = Blocks(N, block_mat(), bevel=.075); tray(0, -.55, 29*P+.9, 16.4*P+1.1)
    ink = flat_mat('#AEB6E8', .5, .12)
    text('ONE BLOCK = ONE DAY', .52, (-14.5*P, -9.32, .2), ink, FONT, depth=.03, align='LEFT')
    text(f'{day(start)} - {day(today)}', .52, (14.5*P, -9.32, .2), ink, FONT, depth=.03, align='RIGHT')
    return dict(cam=cam, b=b)
if __name__ == '__main__': run(frame, build, NF)
