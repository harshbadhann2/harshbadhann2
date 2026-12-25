#!/usr/bin/env python3
"""The three panels that are drawn as SVG: the word marquee, the skill drum and the LeetCode year.
Standard library only. Lettering is outlined, so it looks the same on every device. Motion is CSS and stops for reduced motion."""
import datetime as D, json, math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; HERE = ROOT/'studio'; OUT = ROOT/'assets'
FONT = json.loads((HERE/'glyphs.json').read_text())
VOID, BONE, SIGNAL, EMBER, ASH, SEAM, BASH, BLINE = '#08080A', '#EDEAE4', '#D4FF3F', '#FF4D1F', '#8A8A94', '#26262E', '#5C5C66', '#CFCBC2'

class Sheet:
    """Collects each glyph once and reuses it, which keeps the files small"""
    def __init__(s): s.defs = {}
    def width(s, t, size, f, track=0):
        F = FONT[f]; return (sum(F['g'][c][0] for c in t)+sum(F['k'].get(a+b, 0) for a, b in zip(t, t[1:]))+track*1000*(len(t)-1))*size/1000
    def text(s, t, x, y, size, f='body', fill=None, a='start', track=0, extra=''):
        F = FONT[f]; w = s.width(t, size, f, track); x -= {'start': 0, 'middle': w/2, 'end': w}[a]; o = 0; g = ''
        for i, c in enumerate(t):
            if F['g'][c][1]:
                k = f'{f}{ord(c):x}'; s.defs[k] = F['g'][c][1]; g += f'<use href="#{k}" x="{o:.0f}"/>'
            o += F['g'][c][0]+track*1000+F['k'].get(t[i:i+2], 0)
        return f'<g transform="translate({x:.1f} {y:.1f}) scale({size/1000:.4f})"{f" fill={chr(34)}{fill}{chr(34)}" if fill else ""}{extra}>{g}</g>'
    def label(s, t, x, y, fill, a='start', size=13): return s.text(t.upper(), x, y, size, 'mono', fill, a, .18)
    def wrap(s, t, size, f, room):
        L, l = [], ''
        for w in t.split(' '):
            n = f'{l} {w}' if l else w
            if l and s.width(n, size, f) > room: L.append(l); l = w
            else: l = n
        return L+[l]
    def page(s, w, h, body, css, alt, bg):
        d = ''.join(f'<path id="{k}" d="{v}"/>' for k, v in s.defs.items())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}"><defs>{d}</defs><style>{css}'
                f'@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')

def marquee(tall):
    s = Sheet(); w, h, z, gap = (390, 74, 25, 24) if tall else (1280, 122, 43, 48); x = 0; g = ''; y = h/2+z*.35
    for t in ['MACHINE LEARNING', 'FULL-STACK', 'EXPLAINABLE AI', 'NODE.JS', 'PYTHON', 'DOCKER', 'INTERFACE ENGINEERING', 'NLP']:
        g += s.text(t, x, y, z, 'syne', '#BDBAB5', track=-.03); x += s.width(t, z, 'syne', -.03)+gap; r = z*.2
        g += f'<path d="M{x:.1f} {h/2-r}l{r} {r}l-{r} {r}l-{r} -{r}z" fill="#55555D"/>'; x += gap
    n = math.ceil(w/x)+1; body = f'<path d="M0 .5H{w}M0 {h-.5}H{w}" stroke="{SEAM}"/><g class="m">'+''.join(f'<g transform="translate({i*x:.1f} 0)">{g}</g>' for i in range(n))+'</g>'
    return s.page(w, h, body, f'.m{{animation:m 32s linear infinite}}@keyframes m{{to{{transform:translate(-{x:.1f}px)}}}}', 'Machine learning, full-stack, explainable AI, Node.js, Python, Docker, interface engineering, NLP', VOID)

SITE = 'My portfolio'
SKILLS = [('React', f'coDF, Fake Review Detection, Housing Society Management, {SITE}'), ('Next.js', f'AI Car Marketplace, {SITE}'), ('TypeScript', f'Housing Society Management, {SITE}'), ('Tailwind CSS', f'coDF, Fake Review Detection, {SITE}'),
          ('Vite', 'coDF, Fake Review Detection'), ('GSAP', SITE), ('Node.js', 'coDF, MP3 Tuber'), ('Express', 'coDF'), ('Flask', 'Fake Review Detection'), ('Docker', 'coDF'), ('REST APIs', 'PayLedger, coDF'), ('CI', f'coDF, {SITE}'), ('Java', 'PayLedger'),
          ('Spring Boot', 'PayLedger'), ('PostgreSQL', 'PayLedger, Sales Performance Analysis'), ('SQL', 'Sales Performance Analysis'), ('Testcontainers', 'PayLedger'), ('JUnit 5', 'PayLedger'),
          ('Python', 'coDF, Fake Review Detection, Sales Performance Analysis, Face Recognition Attendance'), ('scikit-learn', 'Fake Review Detection'), ('SHAP', 'Fake Review Detection'), ('Pandas', 'Sales Performance Analysis'), ('NumPy', 'Fake Review Detection'), ('Git', 'Every project here')]
def drum(tall):
    """One set of keyframes; every row runs it with its own delay"""
    s = Sheet(); w, h, P = (390, 560, 20) if tall else (1280, 760, 51); n = len(SKILLS); step = .85; R = h*(.3 if tall else .35); big = 58 if tall else 128; mid = h*(.455 if tall else .475); K = 'transform:translate({:.1f}px,{:.1f}px) scale({:.3f},{:.3f});opacity:{:.2f}'; frames = []
    for i in range(-36, 37):
        u = i/10; near = round(u); off = u-near; e = near+math.copysign((abs(off)*2)**2.2/2, off); a = e*.36; c = math.cos(a); on = abs(u) < .5
        if abs(a) > 1.28: continue
        q = .62+c*.38; frames.append((-u % n, K.format((1-c)*R*.22, math.sin(a)*R, q, max(.06, c)*q, 1 if on else max(0, c-.28)*.5)+f';fill:{SIGNAL if on else BONE}'))
    frames.sort(); edge = max(f[0] for f in frames if f[0] < n/2); rim = min(f[0] for f in frames if f[0] > n/2)
    kf = ''.join(f'{f/n*100:.3f}%{{{v}}}' for f, v in frames)+f'{edge/n*100+.01:.3f}%{{opacity:0}}{rim/n*100-.01:.3f}%{{opacity:0}}100%{{{frames[0][1]}}}'
    css = f'.r,.p{{opacity:0;animation:r {n*step:.2f}s linear infinite}}.p{{animation-name:p}}.f{{opacity:1;fill:{SIGNAL}}}@keyframes r{{{kf}}}@keyframes p{{0%,{.36/n*100:.2f}%{{opacity:1;transform:none}}{.52/n*100:.2f}%{{opacity:0;transform:translateY(-10px)}}{.53/n*100:.2f}%,{(1-.52/n)*100:.2f}%{{opacity:0;transform:translateY(10px)}}{(1-.36/n)*100:.2f}%,to{{opacity:1;transform:none}}}}'
    g = pf = ''; ps = 19 if tall else 29
    for i, (t, used) in enumerate(SKILLS):
        T = t.upper(); z = min(big, (w-P*2)*1000/s.width(T, 1000, 'syne', -.045)); d = f'style="animation-delay:-{(n-i)%n*step:.2f}s"'; f = ' f' if not i else ''
        g += f'<g class="r{f}" {d}>{s.text(T, -z*.02, z*.35, z, "syne", track=-.045)}</g>'; L = s.wrap(used, ps, 'body', w-P*2)[:3]
        pf += f'<g class="p{f}" style="animation-delay:-{(n-i)%n*step:.2f}s;fill:{BONE}">'+''.join(s.text(l, 0, k*ps*1.25, ps) for k, l in enumerate(L))+'</g>'
    y = h-(94 if tall else 84); body = s.text('Every skill, and where I used it', P, 44 if tall else 72, 17 if tall else 21, 'syne7', BONE)+f'<g transform="translate({P} {mid})">{g}</g>'+s.text('Used in', P, y, 15 if tall else 18, 'body', ASH)+f'<g transform="translate({P} {y+(26 if tall else 38)})">{pf}</g>'
    return s.page(w, h, body, css, 'Every skill, and where I used it: '+'; '.join(f'{a} in {b}' for a, b in SKILLS), VOID)

def longest(days):
    """(length, first day, last day) of the longest daily streak"""
    best = (0, None, None); run = 0; prev = first = None
    for d in sorted(D.date.fromisoformat(k) for k, n in days.items() if n):
        run, first = (run+1, first) if prev and (d-prev).days == 1 else (1, d); prev = d
        if run > best[0]: best = (run, first, d)
    return best
def leetcode(d, tall):
    s = Sheet(); w, h, P = (390, 690, 20) if tall else (1280, 730, 51); S = d['solved']; n, a, b = longest(d['days']); today = D.datetime.now(D.timezone.utc).date(); active = sum(1 for v in d['days'].values() if v)
    T = str(S['All']); z = min(92 if tall else 236, (w-P*2)*(.62 if tall else .5)*1000/s.width(T, 1000, 'syne', -.045)); base = (76 if tall else 104)+z*.72; q = 'body'
    g = s.text('LeetCode', P, 44 if tall else 72, 17 if tall else 21, 'syne7', VOID)+s.label('Foundation · Daily', w-P, 43 if tall else 71, BASH, 'end', 9 if tall else 13)
    g += s.text(T, P-z*.02, base, z, 'syne', VOID, track=-.045)+s.text('problems solved', P, base+(38 if tall else 72), 15 if tall else 21, q, BASH)
    st = [(n, 'days in a row, my longest streak'), (active, 'days with a solve'), (d['cpp'], 'solved in C++')]
    if tall: y = base+92; [None for _ in st]; X = [P, P+118, P+236]; SH = ['days in a row', 'active days', 'solved in C++']; g += ''.join(s.text(str(v), x, y, 30, 'syne', VOID, track=-.045)+s.text(l, x, y+20, 12.5, q, BASH) for x, (v, _), l in zip(X, st, SH)); by = y+58
    else: g += ''.join(s.text(str(v), 846, 176+i*70, 50, 'syne', VOID, 'end', -.045)+s.text(l, 868, 172+i*70, 21, q, BASH) for i, (v, l) in enumerate(st)); by = base+128
    tot = S['Easy']+S['Medium']+S['Hard']; x = P; room = w-P*2-(8 if tall else 16); bh = 12 if tall else 18; fs = 13 if tall else 19
    for k, c in (('Easy', None), ('Medium', VOID), ('Hard', EMBER)):
        bw = room*S[k]/tot; g += f'<rect x="{x+(0 if c else 1):.1f}" y="{by+(0 if c else 1)}" width="{bw-(0 if c else 2):.1f}" height="{bh-(0 if c else 2)}" fill="{c or "none"}"{"" if c else f" stroke={chr(34)}{VOID}{chr(34)} stroke-width={chr(34)}2{chr(34)}"}/>'
        g += s.text(f'{S[k]} {k.lower()}', w-P if k == 'Hard' else x, by+bh+(20 if tall else 30), fs, q, EMBER if c == EMBER else VOID, 'end' if k == 'Hard' else 'start'); x += bw+(4 if tall else 8)
    wk, half = (52, 26) if tall else (53, 53); end = today+D.timedelta((5-today.weekday()) % 7); start = end-D.timedelta(wk*7-1); px = (w-P*2)/half; py = px*(1 if tall else .92); y0 = by+(66 if tall else 98); rm = px*.41
    for c in range(wk):
        dots = ''
        for r in range(7):
            e = start+D.timedelta(c*7+r); v = d['days'].get(e.isoformat(), 0)
            cx, cy = P+px*(c%half+.5), y0+py*r+(c//half)*py*8.2; hot = a and a <= e <= b
            dots += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{px*.09:.1f}" fill="{BLINE}"/>' if not v else f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{min(rm, rm*(.62+.13*math.sqrt(v))):.1f}" fill="{SIGNAL if hot else VOID}"'+(f' stroke="{VOID}" stroke-width="{1.3 if tall else 2}"' if hot else '')+'/>'
        g += f'<g class="w" style="animation-delay:{c%half*(.09 if tall else .05):.2f}s">{dots}</g>'
    seen = a and b >= start; line = f'Every dot is a day. {"The lime ones are" if a and a >= start else "The lime ones are part of" if seen else "My longest run was"} {n} in a row.'
    zf = 21 if tall else 30; L = s.wrap(line, zf, q, w-P*2); g += ''.join(s.text(l, P, h-(34 if tall else 44)-(len(L)-1-i)*zf*1.22, zf, q, VOID) for i, l in enumerate(L))
    return s.page(w, h, g, f'.w{{animation:w 6s ease-in-out infinite}}@keyframes w{{0%,16%,to{{transform:none}}8%{{transform:translateY(-{4 if tall else 8}px)}}}}', f'{S["All"]} LeetCode problems solved: {S["Easy"]} easy, {S["Medium"]} medium, {S["Hard"]} hard. Longest streak {n} days.', BONE)

def draw(d):
    OUT.mkdir(exist_ok=True)
    for tall in (False, True):
        f = 'tall' if tall else 'wide'; (OUT/f'marquee-{f}.svg').write_text(marquee(tall)); (OUT/f'drum-{f}.svg').write_text(drum(tall)); (OUT/f'leetcode-{f}.svg').write_text(leetcode(d, tall))
if __name__ == '__main__': draw(json.loads((HERE/'data/leetcode.json').read_text()))
