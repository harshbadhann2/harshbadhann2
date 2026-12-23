import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *
Y, W_, G, R, O = 'marigold', '#7C8CFF', 'green', '#F0246C', 'bone'
ROWS = [[('Python', Y), ('Java', Y), ('JavaScript', Y), ('TypeScript', Y), ('SQL', Y), ('HTML', W_), ('CSS', W_)],
        [('React', W_), ('Next.js', W_), ('Tailwind', W_), ('Vite', W_), ('Node.js', G), ('Express', G)],
        [('Spring Boot', G), ('FastAPI', G), ('Flask', G), ('PostgreSQL', G), ('Flyway', G)],
        [('scikit-learn', R), ('SHAP', R), ('pandas', R), ('OpenCV', R), ('NLTK', R), ('Gemini', R)],
        [('Docker', O), ('C++', Y), ('Testcontainers', O), ('Git', O)]]
TW, D, GAP, SZ = 21.0, 1.62, .13, .57; K = []
for r, row in enumerate(ROWS):
    w = np.array([len(t)*.4+.95 for t, _ in row]); free = TW-GAP*(len(row)-1)
    if r == 4: w[1] = free-w[[0, 2, 3]].sum()
    else: w = w+(free-w.sum())/len(row)
    x = -TW/2
    for (t, c), q in zip(row, w): K.append((t, c, x+q/2, (2-r)*(D+GAP), q)); x += q+GAP
N = len(K); T, FPS = 4.0, 14; NF = int(T*FPS); X = np.array([k[2] for k in K]); Yp = np.array([k[3] for k in K])
order = np.argsort(np.argsort(X*.8-Yp*1.2))/N
def frame(t, sc):
    d = (t-order) % 1; press = np.sin(np.pi*np.clip(d/.16, 0, 1))**1.5; z = .72-.42*press
    sc['b'].set(np.stack([X, Yp, z/2+.2], 1), np.stack([[k[4]/2 for k in K], np.full(N, D/2), z/2], 1), sc['c'], glow=press*.35)
    for o, h in zip(sc['t'], z): o.location.z = h+.2+.005
    a = 2*math.pi*t; aim(sc['cam'], (0, -.25, .3), 38.5, 5*math.sin(a), 50+2*math.cos(a), lens=56)
def build():
    s, cam = setup(*envsize(1200, 480)); studio(); b = Blocks(N, block_mat(.4, .2), bevel=.13, seg=3); tray(0, 0, TW+1, 5*(D+GAP)+.9, .22)
    ink = flat_mat('#14172E', .6); pale = flat_mat('#FFFFFF', .6, .1); T_ = []
    for t, c, x, y, w in K: T_.append(text(t, SZ, (x, y, 1), pale if c in (R, G) else ink, FONT, depth=.03))
    return dict(cam=cam, b=b, t=T_, c=np.array([lin(k[1]) for k in K]))
if __name__ == '__main__': run(frame, build, NF)
