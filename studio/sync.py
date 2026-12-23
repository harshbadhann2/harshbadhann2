#!/usr/bin/env python3
"""Keeps the profile true to its sources. Standard library only.
  sync.py        read LeetCode, GitHub and the project repos, then refresh data and README
  sync.py plan D list the scenes whose data or script changed since the renders in folder D
  sync.py mark D S...  record that scenes S were rendered into folder D
A source that fails or looks wrong is skipped with a warning; the last good values stay."""
import csv, datetime as D, hashlib, io, json, os, pathlib, re, sys, urllib.request
import live

ROOT = live.ROOT; SC = ROOT/'studio/scenes'; DATA = SC/'data'; ME = live.USER+'2'
GH = f'https://github.com/{ME}'
SOURCES = {'hero': 'activity.json', 'codf': None, 'reviews': 'reviews.json', 'screening': 'screening.json', 'payledger': 'payledger.json', 'keys': None, 'deck': None}

def get(url, body=None):
    h = {'User-Agent': 'profile-sync'}; tok = os.environ.get('GITHUB_TOKEN')
    if tok and url.startswith('https://api.github.com/'): h['Authorization'] = f'Bearer {tok}'
    return urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body else None, h), timeout=30).read().decode()
def raw(repo, path): return get(f'https://raw.githubusercontent.com/{ME}/{repo}/HEAD/{path}')
def api(path): return json.loads(get('https://api.github.com/'+path))
def load(n): return json.loads((DATA/n).read_text())
def save(n, d):
    s = json.dumps(d, indent=1)+'\n'
    if (DATA/n).read_text() != s: (DATA/n).write_text(s); print('changed:', n)
def put(key, text):
    """replace what stands between <!--key--> and <!--/key--> in the README"""
    p = ROOT/'README.md'; s = p.read_text(); new, n = re.subn(rf'<!--{key}-->.*?<!--/{key}-->', lambda _: f'<!--{key}-->{text}<!--/{key}-->', s, flags=re.S)
    if not n: raise ValueError(f'marker {key} is missing from README.md')
    if new != s: p.write_text(new)

def activity():
    a = load('activity.json'); today = D.datetime.now(D.timezone.utc).date(); gh = dict(a['github'])
    for back in (366, 0):                                   # GitHub answers one year at a time
        to = today-D.timedelta(days=back); fr = to-D.timedelta(days=365)
        q = 'query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
        r = json.loads(get('https://api.github.com/graphql', {'query': q, 'variables': {'u': ME, 'f': f'{fr}T00:00:00Z', 't': f'{to}T23:59:59Z'}}))
        for w in r['data']['user']['contributionsCollection']['contributionCalendar']['weeks']:
            for d in w['contributionDays']:
                if d['contributionCount']: gh[d['date']] = d['contributionCount']
                else: gh.pop(d['date'], None)
    save('activity.json', {'snapshot': today.isoformat(), 'leetcode': json.loads(live.DATA.read_text())['days'], 'github': dict(sorted(gh.items()))})

def screening():
    K = ['shortlist', 'maybe', 'reject']; rows = list(csv.DictReader(io.StringIO(raw('ai-screening-workflow', 'TestSet.csv').lstrip('\ufeff'))))
    v = [[K.index(r['My Verdict'].strip().lower()), K.index(r['AI Verdict'].strip().lower())] for r in rows if (r.get('AI Verdict') or '').strip()]
    if not 5 <= len(v) <= 40: raise ValueError(f'{len(v)} scored applicants, the scene draws 5 to 40')
    save('screening.json', {'verdicts': v})

def payledger():
    t = raw('payledger', 'src/test/java/com/payledger/PaymentTest.java'); m = re.search(r'void concurrentPaymentsNeverOverdraw\(.*?\n    }', t, re.S)[0]
    num = lambda p: int(re.search(p, m)[1].replace('_', ''))
    top, n, each = num(r'topUp\(\w+, ([\d_]+)\)'), num(r'runConcurrently\(([\d_]+)'), num(r'walletId\(\), ([\d_]+)\)'); ok = min(n, top//each)
    if num(r'CREATED\)\)\.isEqualTo\(([\d_]+)') != ok: raise ValueError('the test expects a different number of successes')
    if not (n == 100 and 23 <= ok < 100 and n-ok <= 51 and ok <= 77): raise ValueError(f'{n} requests with {ok} passing do not fit the scene')
    tests = int(re.search(r'(\d+) integration tests', raw('payledger', 'README.md'))[1])
    save('payledger.json', {'topup': top, 'requests': n, 'amount': each, 'tests': tests})

def reviews():
    """the model has to be run again when its files change; the workflow does that when this says so"""
    R = f'repos/{ME}/FAKE-REVIEW-DETECTION-SYSTEM/contents/'; f = {x['name']: x['sha'] for p in ('backend/model/results', 'dataset') for x in api(R+p)}
    src = f['review_pipeline.pkl'][:12]+f['amazon_reviews_2018.csv'][:12]; new = load('reviews.json').get('source') != src
    if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(f'reviews={"true" if new else "false"}\nsource={src}\n')
    print('review model', 'changed' if new else 'unchanged')

def codf():
    try: public = not api(f'repos/{ME}/codf')['private']
    except urllib.error.HTTPError as e:
        if e.code not in (403, 404): raise
        public = False
    put('codf', f'[See the code]({GH}/codf)' if public else f"[First version's code]({GH}/coDF-by-BADHAN-)")

def showcase():
    """any public repo with the topic "showcase" is listed by itself"""
    clean = lambda s: re.sub(r'[\[\]<>`*_|\n\r]', ' ', s or '').strip(); r = api(f'search/repositories?q=user:{ME}+topic:showcase&sort=updated&per_page=8')['items']
    put('showcase', ''.join(f"\n- **[{clean(x['name'])}]({x['html_url']})**"+(f": {clean(x['description'])[:160]}" if x['description'] else '') for x in r if not x['private'])+'\n')

def words():
    v = load('screening.json')['verdicts']; put('sc-n', len(v)); put('sc-ok', sum(a == b for a, b in v)); put('sc-base', sum(a == 2 for a, _ in v))
    p = load('payledger.json'); ok = min(p['requests'], p['topup']//p['amount'])
    for k, x in (('pl-top', p['topup']), ('pl-each', p['amount']), ('pl-ok', ok), ('pl-no', p['requests']-ok), ('pl-left', p['topup']-ok*p['amount'])): put(k, f'{x:,}')
    put('pl-tests', p['tests']); r = load('reviews.json'); put('fr-acc', f"{r['accuracy']*100:.1f}%"); put('fr-n', f"{r['tested']:,}")

def stamp(s):
    h = hashlib.sha256()
    for f in [SC/f'{s}.py', SC/'engine.py', SC/'post.py']+([DATA/SOURCES[s]] if SOURCES[s] else []): h.update(f.read_bytes())
    return h.hexdigest()[:16]
def main():
    if sys.argv[1:2] == ['plan']:
        p = pathlib.Path(sys.argv[2])/'rendered.json'; old = json.loads(p.read_text()) if p.exists() else {}
        due = os.environ.get('GITHUB_EVENT_NAME') != 'schedule' or D.datetime.now(D.timezone.utc).weekday() == 6      # the name: Sundays, or on demand
        print(' '.join(s for s in SOURCES if stamp(s) != old.get(s) and (s != 'hero' or due))); return
    if sys.argv[1:2] == ['mark']:
        p = pathlib.Path(sys.argv[2])/'rendered.json'; old = json.loads(p.read_text()) if p.exists() else {}
        p.write_text(json.dumps({**old, **{s: stamp(s) for s in sys.argv[3:]}}, indent=1)+'\n'); return
    if sys.argv[1:2] == ['words']: words(); return
    live.main()
    for f in (activity, screening, payledger, reviews, codf, showcase, words):
        try: f(); print('ok:', f.__name__)
        except Exception as e: print(f'::warning::{f.__name__} skipped, keeping the last good values: {type(e).__name__} {e}')
if __name__ == '__main__': main()
