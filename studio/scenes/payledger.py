import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
# numbers of the test concurrentPaymentsNeverOverdraw, read from the repo by sync.py
import json; Q = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'payledger.json')))
N, TOP, EACH = Q['requests'], Q['topup'], Q['amount']; OK = min(N, TOP//EACH)
S, B, Z = .92, .37, .22; rs = np.random.RandomState(4)
sta = np.array([(-12.9+(i % 10)*S, 4.75-(i//10)*S, Z+B) for i in range(N)]); late = rs.permutation(76)[:N-OK]; order = np.r_[rs.permutation(np.setdiff1d(np.arange(N), late)), late]; rank = np.argsort(order)
end = np.zeros((N, 3))
for i in range(N):
    r = rank[i]
    end[i] = (3.6+(r % 11)*S, 4.6-(r//11)*S*1.12, Z+B) if r < OK else (-11.4+((r-OK) % 17)*S, -3.85-((r-OK)//17)*S, Z+B)
acc = rank < OK; T, FPS = 8.4, 14; NF = int(T*FPS); D1 = .8; t0 = .35+rank*.049; gate = np.array([0, 1.4, Z+B+.35])
v0 = np.stack([np.full(N, 1.), np.zeros(N), np.full(N, 9.)], 1)
def herm(p0, v0, p1, v1, u, d):
    u = u[:, None]; return (2*u**3-3*u**2+1)*p0+(u**3-2*u**2+u)*d*v0+(-2*u**3+3*u**2)*p1+(u**3-u**2)*d*v1
def frame(t, sc):
    s = t*T; u1 = np.clip((s-t0)/D1, 0, 1); D2 = .85; u2 = np.clip((s-t0-D1)/D2, 0, 1); g = np.repeat(gate[None], N, 0)
    face = g-np.array([.75, 0, 0])*(~acc)[:, None]; vin = np.array([13., 0, 0])
    vo = np.where(acc[:, None], np.array([13., 0, 1.5]), np.array([-5., -5., 9.]))
    p = np.where((u2 > 0)[:, None], herm(face, vo, end, np.array([0, 0, -5.]), u2, D2), herm(sta, v0, face, vin, u1, D1))
    back_ = ease((s-7.15-rank*.004)/.8); arc = np.sin(np.pi*back_)
    p = p*(1-back_)[:, None]+sta*back_[:, None]; p[:, 2] += arc*2.2
    k = ease(u2*2.2)*(1-back_); col = lin('#8A92B8')*(1-k)[:, None]+np.where(acc[:, None], lin('green'), lin('rani'))*k[:, None]
    sc['b'].set(p, np.full((1, 3), B), col, rot=roty((ease(u1)*np.pi+ease(u2)*np.pi*np.where(acc, 1, -2))*(1-back_)))
    paid = np.clip((s-t0-D1)/.08, 0, 1)[acc].sum(); fill = ease((s-7.15)/.8); bal = (TOP-EACH*paid)*(1-fill)+TOP*fill; h = 7.9*bal/TOP
    shut = ease((s-(t0[acc].max()+D1+.05))/.12)*(1-fill); door = 1.45*shut
    G = [((0, 1.4-1.0, 1.35), (.28, .28, 1.15)), ((0, 1.4+1.0, 1.35), (.28, .28, 1.15)), ((0, 1.4, 2.65), (.34, 1.35, .3)), ((0, 1.4, 2.35-door*.52), (.12, .72, max(.05, door/2))), ((5.1+h/2, -3.6, Z+.42), (h/2+.02, .42, .42))]
    c = np.array([lin('#C9CEEA')]*3+[lin('rani')]+[lin('marigold')])
    sc['g'].set(np.array([x[0] for x in G]), np.array([x[1] for x in G]), c, glow=np.array([0, 0, 0, .3*shut, .12]))
    a = 2*math.pi*t; aim(sc['cam'], (0, -1.0, .95), 47, -4+6*math.sin(a), 38+2*math.cos(a), lens=54)
def build():
    s, cam = setup(*envsize(1200, 500)); studio(1.1); b = Blocks(N, block_mat(), bevel=.06); g = Blocks(5, block_mat(name='gate'), bevel=.08, name='gate'); tray(0, .1, 27.6, 11.6, Z)
    for w, x, c in ((f'{N} REQUESTS', -8.8, '#717AB4'), (f'{N-OK} \u00d7 422', .4, 'rani'), (f'{OK} \u00d7 201', 9.4, 'green')):
        text(w, .86, (x, -6.55, 0), flat_mat(c, .4, .15), FONT, rot=(math.radians(50), 0, 0), depth=.12, valign='BOTTOM_BASELINE')
    text('BALANCE', .56, (5.1, -4.75, Z), flat_mat('marigold', .5, .1), FONT, depth=.03, align='LEFT')
    return dict(cam=cam, b=b, g=g)
if __name__ == '__main__': run(frame, build, NF)
