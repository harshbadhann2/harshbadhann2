import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
rs = np.random.RandomState(11)
PW, PH, X = 5.6, 7.4, [-10.2, -3.4, 3.4, 10.2]; HB, Z0 = .13, .34
def fit(rows):
    """rows of (x0, x1, y, h, color[, z]) in page units 0..1 -> arrays"""
    p, hf, c = [], [], []
    for x0, x1, y, h, col in rows:
        p.append(((x0+x1)/2*PW-PW/2, PH/2-y*PH, 0)); hf.append(((x1-x0)/2*PW, h/2*PH, HB)); c.append(lin(col))
    return np.array(p), np.array(hf), np.array(c)
def words(y0, lines, dy, h, col, x0=.1, x1=.9, last=.55, n=(3, 5)):
    R = []
    for i in range(lines):
        k = rs.randint(*n); end = x1 if i < lines-1 else last
        cut = np.sort(rs.dirichlet(np.ones(k)*6).cumsum()[:-1]); cut = np.r_[0, cut, 1]*(end-x0)+x0
        for a, b in zip(cut[:-1], cut[1:]): R.append((a+.007, b-.007, y0+i*dy, h, col))
    return R
Mg, Gr, Rn, Sk, Bo, Ik = '#FFAE00', '#22B877', '#F0246C', '#6C93FF', '#C9CEEA', '#3A3F63'
def code():
    R = []; ind = [0, 1, 1, 2, 2, 3, 2, 1, 0, 0, 1, 2, 2, 1]; pal = [Mg, Bo, Gr, Sk, Bo, Rn]
    for i, d in enumerate(ind):
        x = .1+d*.09; k = [3, 2, 4, 3, 2, 3, 2, 2, 1, 3, 3, 2, 3, 2][i]
        for j in range(k):
            w = rs.uniform(.08, .2); w = min(w, .92-x)
            if w < .04: break
            R.append((x, x+w, .09+i*.063, .034, pal[0] if j == 0 and rs.rand() < .6 else pal[rs.randint(1, 6)])); x += w+.02
    return R
def pdf():
    return [(.1, .66, .1, .06, Rn), (.1, .4, .165, .026, '#8F95B8')] + words(.25, 6, .05, .024, Ik) + [(.1, .48, .62, .17, Sk), (.52, .9, .575, .03, Ik), (.52, .84, .625, .03, Ik), (.52, .7, .675, .03, Ik)] + words(.77, 4, .05, .024, Ik)
def word():
    R = [(.1, .55, .1, .055, '#2F62E8')] + words(.19, 4, .05, .024, Ik)
    for r in range(5):
        for c in range(4): R.append((.1+c*.2+.006, .1+(c+1)*.2-.006, .45+r*.056, .044, '#2F62E8' if r == 0 else '#B9BFDC'))
    return R + words(.77, 4, .05, .024, Ik, last=.4)
def md():
    R = [(.1, .15, .1, .06, Mg), (.18, .7, .1, .06, Bo)] + words(.2, 2, .05, .024, '#8F97C9', last=.6)
    for i in range(4): R += [(.1, .135, .34+i*.06, .03, Gr)] + words(.34+i*.06, 1, .05, .026, Bo, x0=.18, last=rs.uniform(.6, .9), n=(2, 4))
    return R + [(.1, .13, .64, .1, Rn)] + words(.615, 2, .05, .024, '#8F97C9', x0=.17, last=.7) + words(.79, 3, .05, .026, Bo, last=.5)
L = [code(), pdf(), word(), md()]; M = max(map(len, L)); print('blocks per page', list(map(len, L)))
def pad(R):
    R = list(R)
    while len(R) < M:            # split the widest bar so every page uses the same number of blocks
        i = max(range(len(R)), key=lambda i: R[i][1]-R[i][0]); a, b, y, h, c = R.pop(i); m = (a+b)/2
        R += [(a, m-.004, y, h, c), (m+.004, b, y, h, c)]
    return sorted(R, key=lambda r: (round(r[2], 2), r[0]))
PG = [fit(pad(r)) for r in L]
T, FPS = 4.2, 14; NF = int(T*FPS)
dl = np.linspace(0, 1, M)*.75 + rs.rand(M)*.25
def frame(t, sc):
    s = t*T; P, Hf, C, R = [], [], [], []
    for k in range(3):                                     # page k flies to page k+1
        u = np.clip((s-.75-k*.16-dl*1.05)/1.15, 0, 1); e = ease(u); w = np.sin(np.pi*u)
        a, b = PG[k], PG[k+1]
        p = a[0]*(1-e)[:, None]+b[0]*e[:, None]; p[:, 0] += X[k]*(1-e)+X[k+1]*e
        p[:, 2] = Z0+HB+w*(1.7+1.6*dl); P.append(p); Hf.append(a[1]*(1-e)[:, None]+b[1]*e[:, None])
        C.append(a[2]*(1-e)[:, None]+b[2]*e[:, None]); R.append(e*2*np.pi)
    # code types itself again; the old markdown page sinks into its slab
    g = back((s-2.2-dl*1.0)/.5, 1.2); p = PG[0][0].copy(); p[:, 0] += X[0]; p[:, 2] = Z0-HB*1.2+HB*2.2*g; P.append(p); Hf.append(PG[0][1]*np.clip(g, .02, 1.1)[:, None]); C.append(PG[0][2]); R.append(g*0)
    g = 1-ease((s-.9-dl*1.0)/.45); p = PG[3][0].copy(); p[:, 0] += X[3]; p[:, 2] = Z0-HB*1.2+HB*2.2*g; P.append(p); Hf.append(PG[3][1]*np.clip(g, .02, 1)[:, None]); C.append(PG[3][2]); R.append(g*0)
    sc['b'].set(np.concatenate(P), np.concatenate(Hf), np.concatenate(C), rot=roty(np.concatenate(R)))
    a = 2*math.pi*t; aim(sc['cam'], (0, -.6, .55), 41.6, 5*math.sin(a), 49+2*math.cos(a), lens=54)
def build():
    s, cam = setup(*envsize(1200, 450)); studio()
    b = Blocks(M*5, block_mat(.42, .15), bevel=.05)
    for x, c in zip(X, ['#1A1D38', '#EFE9DD', '#EFE9DD', '#1A1D38']): tray(x, 0, PW, PH, Z0, c, .14)
    for x, n in zip(X, ['CODE', 'PDF', 'WORD', 'MARKDOWN']): text(n, .74, (x, -PH/2-.75, .0), flat_mat('#F59300', .4, .1), FONT, rot=(math.radians(35), 0, 0), depth=.12)
    return dict(cam=cam, b=b)
if __name__ == '__main__': run(frame, build, NF)
