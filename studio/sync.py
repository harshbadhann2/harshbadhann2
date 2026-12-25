#!/usr/bin/env python3
"""Keeps the profile true to its sources. Standard library only.
  sync.py            read LeetCode and the project repos, refresh data, SVG panels and README numbers
  sync.py plan D     list the panels whose data or script changed since the films in folder D
  sync.py mark D S.. record that panels S were filmed into folder D, and drop files nothing uses
A source that fails or looks wrong is skipped with a warning; the last good values stay."""
import csv, datetime as D, hashlib, io, json, os, pathlib, re, sys, urllib.error, urllib.request
import svg

ROOT = svg.ROOT; ST = ROOT/'studio'; DATA = ST/'data'; ME, LC = 'harshbadhann2', 'harshbadhann'; GH = f'https://github.com/{ME}'
PANELS = {'hero': ['hero.js', 'profile.json', 'hero'], **{f'links-{i}': ['links.js', None, None] for i in (1, 2, 3, 4)}, 'payledger': ['payledger.js', 'payledger.json', None],
          'codf': ['codf.js', None, None], 'reviews': ['reviews.js', 'reviews.json', None], 'screening': ['screening.js', 'screening.json', None], 'contact': ['contact.js', 'profile.json', 'contact']}

def get(url, body=None, **h):
    h = {'User-Agent': 'Mozilla/5.0 (profile readme updater)', **h}; tok = os.environ.get('GITHUB_TOKEN')
    if tok and url.startswith('https://api.github.com/'): h['Authorization'] = f'Bearer {tok}'
    return urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body else None, h), timeout=30).read().decode()
def raw(repo, path): return get(f'https://raw.githubusercontent.com/{ME}/{repo}/HEAD/{path}')
def api(path): return json.loads(get('https://api.github.com/'+path))
def load(n): return json.loads((DATA/n).read_text())
def save(n, d, **k):
    s = json.dumps(d, **k)+'\n'
    if (DATA/n).read_text() != s: (DATA/n).write_text(s); print('changed:', n)
def put(key, text):
    """replace what stands between <!--key--> and <!--/key--> in the README"""
    p = ROOT/'README.md'; s = p.read_text(); new, n = re.subn(rf'<!--{key}-->.*?<!--/{key}-->', lambda _: f'<!--{key}-->{text}<!--/{key}-->', s, flags=re.S)
    if not n: raise ValueError(f'marker {key} is missing from README.md')
    if new != s: p.write_text(new)

def leetcode():
    ask = lambda q, **v: json.loads(get('https://leetcode.com/graphql', {'query': q, 'variables': v}, **{'Content-Type': 'application/json', 'Referer': f'https://leetcode.com/u/{LC}/'}))['data']['matchedUser']
    try:
        m = ask('query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}} languageProblemCount{languageName problemsSolved} userCalendar{activeYears}}}', u=LC); days = {}
        for y in m['userCalendar']['activeYears']:
            for k, n in json.loads(ask('query($u:String!,$y:Int){matchedUser(username:$u){userCalendar(year:$y){submissionCalendar}}}', u=LC, y=y)['userCalendar']['submissionCalendar']).items():
                days[D.datetime.fromtimestamp(int(k), D.timezone.utc).date().isoformat()] = n
        solved = {x['difficulty']: x['count'] for x in m['submitStatsGlobal']['acSubmissionNum']}
        if not solved.get('All') or not days: raise ValueError('empty answer')
        new = {'solved': solved, 'cpp': next((x['problemsSolved'] for x in m['languageProblemCount'] if x['languageName'] == 'C++'), 0), 'days': dict(sorted(days.items()))}; old = load('leetcode.json')
        if any(old.get(k) != v for k, v in new.items()): save('leetcode.json', {'updated': D.datetime.now(D.timezone.utc).date().isoformat(), **new}, indent=0)
    finally:
        d = load('leetcode.json'); svg.draw(d); s = d['solved']; put('live', f"**{s['All']}** solved · **{svg.longest(d['days'])[0]}** days in a row at best · checked every day, last change {d['updated']}")

def screening():
    K = ['shortlist', 'maybe', 'reject']; rows = list(csv.DictReader(io.StringIO(raw('ai-screening-workflow', 'TestSet.csv').lstrip('\ufeff'))))
    v = [[K.index(r['My Verdict'].strip().lower()), K.index(r['AI Verdict'].strip().lower())] for r in rows if (r.get('AI Verdict') or '').strip()]
    if not 5 <= len(v) <= 28: raise ValueError(f'{len(v)} scored applicants, the panel draws 5 to 28')
    save('screening.json', {'verdicts': v}, indent=1)

def payledger():
    t = raw('payledger', 'src/test/java/com/payledger/PaymentTest.java'); m = re.search(r'void concurrentPaymentsNeverOverdraw\(.*?\n    }', t, re.S)[0]
    num = lambda p: int(re.search(p, m)[1].replace('_', '')); top, n, each = num(r'topUp\(\w+, ([\d_]+)\)'), num(r'runConcurrently\(([\d_]+)'), num(r'walletId\(\), ([\d_]+)\)'); ok = min(n, top//each)
    if num(r'CREATED\)\)\.isEqualTo\(([\d_]+)') != ok: raise ValueError('the test expects a different number of successes')
    if not (n <= 120 and 10 <= ok <= 88 and n-ok <= 42): raise ValueError(f'{n} requests with {ok} passing do not fit the panel')
    save('payledger.json', {'topup': top, 'requests': n, 'amount': each, 'tests': int(re.search(r'(\d+) integration tests', raw('payledger', 'README.md'))[1])}, indent=1)

def reviews():
    """the model has to be run again when its files change; the workflow does that when this says so"""
    R = f'repos/{ME}/FAKE-REVIEW-DETECTION-SYSTEM/contents/'; f = {x['name']: x['sha'] for p in ('backend/model/results', 'dataset') for x in api(R+p)}
    src = f['review_pipeline.pkl'][:12]+f['amazon_reviews_2018.csv'][:12]; new = load('reviews.json')['source'] != src
    if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(f'reviews={"true" if new else "false"}\nsource={src}\n')
    print('review model', 'changed' if new else 'unchanged')

def showcase():
    """any public repo with the topic "showcase" is listed by itself"""
    clean = lambda s: re.sub(r'[\[\]<>`*_|\n\r]', ' ', s or '').strip(); r = api(f'search/repositories?q=user:{ME}+topic:showcase&sort=updated&per_page=8')['items']
    put('showcase', ''.join(f"\n- [{clean(x['name'])}]({x['html_url']})"+(f" — {clean(x['description'])[:160]}" if x['description'] else '') for x in r if not x['private'])+'\n')

def words():
    v = load('screening.json')['verdicts']; n, ok, no = len(v), sum(a == b for a, b in v), sum(a == 2 for a, _ in v)
    for k, x in (('sc-n', n), ('sc-ok', ok), ('sc-okp', f'{ok/n:.0%}'), ('sc-no', no), ('sc-nop', f'{no/n:.0%}')): put(k, x)
    p = load('payledger.json'); ok = min(p['requests'], p['topup']//p['amount'])
    for k, x in (('pl-n', p['requests']), ('pl-top', p['topup']), ('pl-each', p['amount']), ('pl-ok', ok), ('pl-no', p['requests']-ok), ('pl-tests', p['tests'])): put(k, f'{x:,}')
    r = load('reviews.json')
    for k, x in (('fr-acc', f"{r['accuracy']*100:.2f}%"), ('fr-n', f"{r['tested']:,}"), ('fr-all', f"{r['corpus']:,}"), ('fr-miss', f"{r['missed']:,}")): put(k, x)

def stamp(p):
    js, data, blip = PANELS[p]; h = hashlib.sha256(); F = ST/'film'
    for f in [F/'scenes'/js, F/'core.js', F/'film.py']+([DATA/data] if data else [])+([F/f'blip/{blip}.webp'] if blip else []): h.update(f.read_bytes())
    return h.hexdigest()[:16]
def main():
    cmd = sys.argv[1:2]
    if cmd in (['plan'], ['mark']):
        d = pathlib.Path(sys.argv[2]); f = d/'filmed.json'; old = json.loads(f.read_text()) if f.exists() else {}
        if cmd == ['plan']: print(' '.join(p for p in PANELS if stamp(p) != old.get(p))); return
        f.write_text(json.dumps({**old, **{p: stamp(p) for p in sys.argv[3:]}}, indent=1)+'\n'); keep = {f'{p}-{w}{s}.webp' for p in PANELS for w in ('wide', 'tall') for s in ('', '-still')}
        for x in d.iterdir():
            if x.is_file() and x.name not in keep | {'filmed.json'}: x.unlink()
        return
    if cmd == ['words']: words(); return
    for f in (leetcode, screening, payledger, reviews, showcase, words):
        try: f(); print('ok:', f.__name__)
        except Exception as e: print(f'::warning::{f.__name__} skipped, keeping the last good values: {type(e).__name__} {e}')
if __name__ == '__main__': main()
