#!/usr/bin/env python3
"""Daily job: read LeetCode, draw the swaying 3D topic chart as SVG, refresh the line under it.
Standard library only. If LeetCode does not answer, the last good data in data/leetcode.json is used."""
import datetime as D, json, math, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
USER = 'harshbadhann'
DATA = ROOT/'data/leetcode.json'
GLYPHS = json.loads((ROOT/'studio/glyphs.json').read_text())      # Martian Mono outlines, so no viewer needs the font

def ask(query, **v):
    req = urllib.request.Request('https://leetcode.com/graphql', json.dumps({'query': query, 'variables': v}).encode(), {
        'Content-Type': 'application/json', 'Referer': f'https://leetcode.com/u/{USER}/', 'User-Agent': 'Mozilla/5.0 (profile readme updater)'})
    return json.load(urllib.request.urlopen(req, timeout=30))['data']['matchedUser']

def fetch():
    m = ask('''query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}
      languageProblemCount{languageName problemsSolved} userCalendar{activeYears}
      tagProblemCounts{advanced{tagName problemsSolved} intermediate{tagName problemsSolved} fundamental{tagName problemsSolved}}}}''', u=USER)
    days = {}
    for y in m['userCalendar']['activeYears']:
        c = ask('query($u:String!,$y:Int){matchedUser(username:$u){userCalendar(year:$y){submissionCalendar}}}', u=USER, y=y)
        for k, n in json.loads(c['userCalendar']['submissionCalendar']).items():
            days[D.datetime.fromtimestamp(int(k), D.timezone.utc).date().isoformat()] = n
    solved = {x['difficulty']: x['count'] for x in m['submitStatsGlobal']['acSubmissionNum']}
    if not solved.get('All') or not days: raise ValueError('empty answer')
    return dict(updated=D.datetime.now(D.timezone.utc).date().isoformat(), solved=solved,
                cpp=next((x['problemsSolved'] for x in m['languageProblemCount'] if x['languageName'] == 'C++'), 0),
                tags={t['tagName']: t['problemsSolved'] for g in m['tagProblemCounts'].values() for t in g}, days=dict(sorted(days.items())))

def longest(days):
    best = run = 0; prev = None
    for d in sorted(D.date.fromisoformat(k) for k, n in days.items() if n):
        run = run+1 if prev and (d-prev).days == 1 else 1; best = max(best, run); prev = d
    return best

SHORT = {'Dynamic Programming': 'Dynamic prog.', 'Depth-First Search': 'DFS', 'Breadth-First Search': 'BFS', 'Bit Manipulation': 'Bit manip.'}
C = {'marigold': ('#FFB820', '#E08C00', '#A86400'), 'rani': ('#FF3D7F', '#CF0F55', '#8F0A3B'), 'green': ('#2BCB88', '#149A60', '#0C6B42'), 'blue': ('#7F9BFF', '#4C6DF0', '#3049B8')}
W, H, K, DUR = 1200, 610, 24, 9

def lettering(x, y, s, size, fill, anchor='start', move=None):
    """text as outlines; move = [(x, y), ...] makes it follow a looping path"""
    k = size/1000; gap = -.02*1000; s = str(s); w = sum(GLYPHS[c][0]+gap for c in s)-gap; o = {'start': 0, 'middle': -w/2, 'end': -w}[anchor]; g = ''
    for c in s:
        if GLYPHS[c][1]: g += f'<path transform="translate({o:.0f})" d="{GLYPHS[c][1]}"/>'
        o += GLYPHS[c][0]+gap
    an = '' if not move else f'<animateTransform attributeName="transform" type="translate" dur="{DUR}s" repeatCount="indefinite" values="{";".join("%.1f,%.1f" % q for q in move)}"/>'
    return f'<g transform="translate({x:.1f},{y:.1f})" fill="{fill}">{an}<g transform="scale({k:.4f})">{g}</g></g>'

def width(s, size): return sum(GLYPHS[c][0]-20 for c in str(s))*size/1000

def scene(d, th):
    ink, mute, slab = {'dark': ('#F2F4FF', '#A2A9D0', ('#333969', '#232850', '#1A1E40')), 'light': ('#15182B', '#565E88', ('#3C4380', '#2A2F5E', '#20244A'))}[th]
    yaw = [math.radians(8*math.sin(2*math.pi*i/K)) for i in range(K+1)]
    def pt(x, y, z, a, cx=600, cy=492, f=2100):
        X = x*math.cos(a)+y*math.sin(a); Y = -x*math.sin(a)+y*math.cos(a); p = math.radians(22)
        v = Y*math.cos(p)-z*math.sin(p); up = Y*math.sin(p)+z*math.cos(p); s = f/(f+v)
        return cx+X*s, cy-up*s
    def poly(P, fill):
        fr = [' '.join('%.1f,%.1f' % pt(*q, a) for q in P) for a in yaw]
        return f'<polygon points="{fr[0]}" fill="{fill}"><animate attributeName="points" dur="{DUR}s" repeatCount="indefinite" values="{";".join(fr)}"/></polygon>'
    def box(x, y, z, w, dp, h, c):
        x0, x1, y0, y1, z1 = x-w/2, x+w/2, y-dp/2, y+dp/2, z+h
        return ''.join([poly([(x0, y0, z), (x0, y1, z), (x0, y1, z1), (x0, y0, z1)], c[2]), poly([(x1, y0, z), (x1, y1, z), (x1, y1, z1), (x1, y0, z1)], c[2]),
                        poly([(x0, y0, z), (x1, y0, z), (x1, y0, z1), (x0, y0, z1)], c[1]), poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], c[0])])
    def tag(x, y, z, s, size, fill, dy=0, anchor='middle'):
        F = [(p[0], p[1]+dy) for p in (pt(x, y, z, a) for a in yaw)]; return lettering(*F[0], s, size, fill, anchor, F)
    top = sorted(d['tags'].items(), key=lambda t: -t[1])[:10]; mx = top[0][1]; P = 106; g = []
    g.append(box(0, 0, -16, P*len(top)+34, 128, 16, slab))
    for i, (n, v) in enumerate(top):
        x = (i-(len(top)-1)/2)*P; h = 14+246*v/mx; c = C[('marigold', 'rani', 'green', 'blue')[i % 4]]
        g.append(box(x, 0, 0, 66, 66, h, c)); g.append(tag(x, 0, h, v, 27, ink, -20))
        w = SHORT.get(n, n).split(' ', 1)
        for j, s in enumerate(w): g.append(tag(x, -64, -16, s, 16, mute, 24+j*20))
    s = d['solved']; big = ''.join(lettering(52-i*1.2, 140-i*1.2, s['All'], 124, C['marigold'][2]) for i in range(10))+lettering(40, 128, s['All'], 124, C['marigold'][0])
    x0 = 84+width(s['All'], 124); seg = ''; x = x0; full = 1160-x0; tot = max(1, s['Easy']+s['Medium']+s['Hard'])
    for k, c in (('Easy', 'green'), ('Medium', 'blue'), ('Hard', 'rani')):     # one beam, cut by difficulty
        w = full*s[k]/tot; t = C[c]
        seg += f'<path d="M{x:.1f} 54h{w:.1f}l12 -14h-{w:.1f}z" fill="{t[0]}"/><path d="M{x:.1f} 54h{w:.1f}v34h-{w:.1f}z" fill="{t[1]}"/>'
        if k == 'Hard': seg += f'<path d="M{x+w:.1f} 54l12 -14v34l-12 14z" fill="{t[2]}"/>'+lettering(x+w, 118, f'{k} {s[k]}', 18, mute, 'end')
        else: seg += lettering(x, 118, f'{k} {s[k]}', 18, mute)
        x += w
    facts = [(longest(d['days']), 'days, longest streak'), (sum(1 for n in d['days'].values() if n), 'active days'), (d['cpp'], 'solved in C++')]; fx = ''; x = x0
    for v, l in facts:
        fx += lettering(x, 166, v, 26, ink)+lettering(x+width(v, 26)+10, 165, l, 16, mute); x += width(v, 26)+width(l, 16)+46
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="LeetCode topics as 3D towers">'
            f'{big}{seg}{fx}{"".join(g)}</svg>')

def main():
    try:
        d = fetch(); old = json.loads(DATA.read_text())
        if {**d, 'updated': 0} == {**old, 'updated': 0}: d = old          # nothing new: keep the date, so nothing is committed
        else: DATA.write_text(json.dumps(d, indent=0))
        print('fresh data', d['solved'])
    except Exception as e:
        d = json.loads(DATA.read_text()); print('LeetCode did not answer, keeping', d['updated'], '-', e)
    for th in ('dark', 'light'): (ROOT/f'assets/leetcode-{th}.svg').write_text(scene(d, th))
    s = d['solved']; R = ROOT/'README.md'
    if R.exists():
        line = f"<!--live-->**{s['All']}** solved ({s['Easy']} easy, {s['Medium']} medium, {s['Hard']} hard) · longest streak **{longest(d['days'])} days** · {sum(1 for n in d['days'].values() if n)} active days · checked daily, last change {d['updated']}<!--/live-->"
        R.write_text(re.sub(r'<!--live-->.*?<!--/live-->', lambda _: line, R.read_text(), flags=re.S))

if __name__ == '__main__': main()
