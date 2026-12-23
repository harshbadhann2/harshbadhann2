import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'reviews.json')))
sc_, u, v, real, pred = (np.array(D[k], float) for k in ('score', 'u', 'v', 'real', 'pred')); N = len(sc_); rs = np.random.RandomState(5)
end = np.stack([np.sign(sc_)*.55+sc_*1.42, u*3.1, 3.3+v*2.45], 1)               # x = the model's own score
r = rs.rand(N)**(1/3); th = rs.rand(N)*2*np.pi; ph = np.arccos(rs.uniform(-1, 1, N))
sta = np.stack([r*np.sin(ph)*np.cos(th)*3.4, r*np.sin(ph)*np.sin(th)*3.1, 3.3+r*np.cos(ph)*2.7], 1)   # unread pile
cN, cC = lin('#8A92B8'), np.where((real > 0)[:, None], lin('green'), lin('rani'))
T, FPS = 6.0, 14; NF = int(T*FPS); dl = rs.rand(N)*.6; ax = rs.rand(N)*2*np.pi; HS = .17+.05*rs.rand(N)
def frame(t, sc):
    s = t*T; k = back((s-.7-dl)/1.1, .9)-ease((s-4.6-dl*.7)/1.0); kc = ease((s-.7-dl)/.7)-ease((s-4.7-dl*.7)/.8)
    p = sta*(1-k)[:, None]+end*k[:, None]; a = 2*math.pi*t
    p[:, 2] += .1*np.sin(a*2+ax)
    sc['b'].set(p, HS[:, None]*np.ones((1, 3)), cN*(1-kc)[:, None]+cC*kc[:, None], rot=np.einsum('nij,njk->nik', rotz(ax+a*np.sign(ax-3)), rotx(ax*.7)))
    g = float(np.mean(kc)); sc['pane'].scale = (1, 1, max(.02, ease(np.array(g*1.3)).item())); sc['pane'].location.z = .22
    aim(sc['cam'], (0, -.55, 2.1), 37, -14+12*math.sin(a+.6), 19+3*math.cos(a), lens=50)
def build():
    s, cam = setup(*envsize(1200, 500), world=.7); studio()
    b = Blocks(N, block_mat(.35, .3), bevel=.045); tray(0, 0, 22, 8.4, .22)
    gy, gz = np.linspace(-3.8, 3.8, 9), np.linspace(0, 6.6, 8); bars = [((0, y, 3.3), (.035, .035, 3.3)) for y in gy]+[((0, 0, z), (.035, 3.8, .035)) for z in gz]
    q = Blocks(len(bars), block_mat(.3, .3, 'fence'), bevel=.02, name='fence'); q.set(np.array([x[0] for x in bars]), np.array([x[1] for x in bars]), np.tile(lin('marigold'), (len(bars), 1)), glow=np.full(len(bars), .5)); q = q.ob
    text('GENERATED', .8, (-6.2, -4.85, .0), flat_mat('rani', .4, .15), FONT, rot=(math.radians(60), 0, 0), depth=.12, valign='BOTTOM_BASELINE')
    text('GENUINE', .8, (6.2, -4.85, .0), flat_mat('green', .4, .15), FONT, rot=(math.radians(60), 0, 0), depth=.12, valign='BOTTOM_BASELINE')
    return dict(cam=cam, b=b, pane=q)
if __name__ == '__main__': run(frame, build, NF)
