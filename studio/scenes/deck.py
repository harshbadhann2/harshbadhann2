import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
L = [('LINKEDIN', '#4C7DFF'), ('LEETCODE', 'marigold'), ('PORTFOLIO', 'rani'), ('EMAIL', 'green')]
PITCH = 5.6; X = (np.arange(4)-1.5)*PITCH; T, FPS = 3.4, 14; NF = int(T*FPS); C = np.array([lin(c) for _, c in L])
def frame(t, sc):
    d = (t-np.arange(4)*.17-.08) % 1; pr = np.sin(np.pi*np.clip(d/.17, 0, 1))**1.4; z = 1.25-.72*pr
    sc['b'].set(np.stack([X, X*0, z/2+.2], 1), np.stack([np.full(4, PITCH/2-.22), np.full(4, 1.25), z/2], 1), C, glow=pr*.35)
    for o, h in zip(sc['t'], z): o.location.z = h+.21
def build():
    s, cam = setup(*envsize(1200, 230)); studio(); b = Blocks(4, block_mat(.4, .2), bevel=.2, seg=3); tray(0, 0, 4*PITCH+.5, 3.4, .22)
    aim(cam, (0, -.12, .35), 62, 0, 47, lens=93)
    return dict(cam=cam, b=b, t=[text(n, .72, (x, 0, 1), flat_mat('#14172E' if c == 'marigold' else '#FFFFFF', .6, .1), FONT, depth=.03) for (n, c), x in zip(L, X)])
if __name__ == '__main__': run(frame, build, NF)
