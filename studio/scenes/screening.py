import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
# (my verdict, AI verdict) for the 20 applicants in TestSet.csv, in file order. 0 shortlist, 1 maybe, 2 reject
V = [(1,0),(0,0),(2,2),(1,0),(0,2),(2,2),(0,0),(2,0),(2,0),(1,1),(2,2),(0,0),(2,0),(2,2),(2,2),(1,0),(2,2),(2,1),(0,0),(2,2)]
N = 20; B = .6; DX, DY = 4.7, 3.2; rs = np.random.RandomState(2); cnt = {}; end = []
for me, ai in V:
    k = cnt.get((me, ai), 0); cnt[(me, ai)] = k+1
    end.append(((ai-1)*DX+1.9+((k % 2)-.5)*1.32, (1-me)*DY+(.5-(k//2) % 2)*1.32, .32+B+(k//4)*1.23))
end = np.array(end); hit = np.array([a == b for a, b in V]); assert hit.sum() == 12
T, FPS = 6.4, 14; NF = int(T*FPS); t0 = .25+np.arange(N)*.13; spin = rs.uniform(-1, 1, N); tilt = rs.choice([-1, 1], N)*rs.uniform(.25, .5, N)
def frame(t, sc):
    s = t*T; f = np.clip((s-t0)/.5, 0, 1); z = 9.5*(1-f**2); b = np.clip((s-t0-.5)/.28, 0, 1); z = z+.35*np.sin(np.pi*b)*(1-b)
    k = ease((s-3.35)/.4)-ease((s-5.5)/.5); hop = np.sin(np.pi*np.clip((s-3.35-np.where(hit, .0, .25))/.5, 0, 1))
    z = z+hop*np.where(hit, .9, .0); out = ease((s-5.45-np.arange(N)[::-1]*.018)/.55); z = z+out*11
    p = end.copy(); p[:, 2] += z; col = lin('#9AA2C8')*(1-k)+np.where(hit[:, None], lin('green'), lin('rani'))*k
    vis = np.where((f <= 0) | (out >= 1), .001, 1)
    sc['b'].set(p, B*vis[:, None]*np.ones((1, 3)), col, rot=rotz((1-f)*spin*2+np.where(hit, 0, tilt)*k))
    a = 2*math.pi*t; aim(sc['cam'], (-.35, -1.0, 1.0), 36, 7*math.sin(a), 40+2*math.cos(a), lens=54)
def build():
    s, cam = setup(*envsize(1200, 500)); studio(); b = Blocks(N, block_mat(), bevel=.09); tray(-.45, 0, 19.6, 10.4, .22)
    pads = Blocks(9, block_mat(.5, .1, 'pad'), bevel=.05, name='pads'); P = [((ai-1)*DX+1.9, (1-me)*DY, .25) for me in range(3) for ai in range(3)]
    pads.set(np.array(P), np.array([[2.1, 1.38, .07]]), np.array([lin('#4E568C') if i % 4 == 0 else lin('#383E70') for i in range(9)]))
    pale = flat_mat('#C9CEEA', .5, .1)
    for i, w in enumerate(['SHORTLIST', 'MAYBE', 'REJECT']):
        text(w, .6, ((i-1)*DX+1.9, -5.75, 0), flat_mat('#F59300', .4, .1), FONT, rot=(math.radians(50), 0, 0), depth=.08, valign='BOTTOM_BASELINE')
        text(w, .62, (-5.3, (1-i)*DY, .23), pale, FONT, depth=.03, align='RIGHT')
    text('AI SAID', .6, (-7.9, -5.75, 0), flat_mat('#F59300', .4, .1), FONT, rot=(math.radians(50), 0, 0), depth=.08, valign='BOTTOM_BASELINE')
    text('I SAID', .5, (-5.3, 4.62, .23), flat_mat('#8088BC', .5, .1), FONT, depth=.03, align='RIGHT')
    return dict(cam=cam, b=b)
if __name__ == '__main__': run(frame, build, NF)
