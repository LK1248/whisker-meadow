"""Summarise collision runs: python tools/sim/sum_col.py RUN [detail-regex] [n]"""
import sys, json, glob, re, collections, pathlib
OUT = pathlib.Path(__file__).resolve().parent / 'out'; run = sys.argv[1]; pat = sys.argv[2] if len(sys.argv) > 2 else None; N = int(sys.argv[3]) if len(sys.argv) > 3 else 45
D = [json.loads(open(f, encoding='utf-8').read()) for f in glob.glob(str(OUT / f'col_{run}_*.json'))]
bad = [d for d in D if d.get('fatal')]
for d in bad[:3]: print('FATAL', d['seed'], d['fatal'][:400])
D = [d for d in D if not d.get('fatal')]; 
if not D: sys.exit('no usable sessions')
ev = [(d['seed'], *e) for d in D for e in d['ev']]
hrs = sum(d['time'] for d in D) / 3600
print(f"{len(D)} sessions, {hrs:.1f} game hours, avg cats {sum(d['catAvg'] for d in D)/max(1,len(D)):.1f}, end cats {sum(d['cats'][-1] for d in D)/max(1,len(D)):.0f}, homes {sum(d['homes'] for d in D)}, found {sum(d['found'] for d in D)}, fairs {sum(d['shows']-9 for d in D)}, slowest {max(d['wall'] for d in D)/1000:.0f}s, errors {sum(sum(d['errs'].values()) for d in D)}")
E2 = collections.Counter()
for d in D:
    for k, n in d['errs'].items(): E2[k[:200]] += n
for k, n in E2.most_common(4): print('  ERR', n, k)
print('episodes', len(ev), dict(collections.Counter(e[1] for e in ev)))
clean = sum(1 for d in D if not d['ev']); print('clean sessions', clean)
def short(t): return re.sub(r' (pin|glide|kit)\b', '', t)
C = collections.defaultdict(list)
for e in ev: C[(e[1], short(e[2]), short(e[3]))].append(e)
rows = sorted(C.items(), key=lambda x: -len(x[1]))
if pat:
    for e in [e for e in ev if re.search(pat, ' '.join(map(str, e[1:4])))][:N]: print(e)
else:
    for (k, a, b), L in rows[:N]: print(f"{len(L):4} {k:12} {a} || {b}   maxpen {max(e[4] for e in L):.2f} avgdur {sum(e[5] for e in L)/len(L):.1f} gate {sum('GATE' in e[8] for e in L)}")
