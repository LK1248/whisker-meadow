"""Opening pacing from UX bot runs: brushing lesson, strays, first family and first adoption (game seconds).
Usage: python tools/sim/opening.py PREFIX [PREFIX2]   e.g. ten_1 v408_1"""
import glob, json, statistics as st, sys


def runs(prefix):
    out = []
    for f in sorted(glob.glob(f'tools/sim/out/{prefix}*.json')):
        r = json.load(open(f, encoding='utf-8'))
        L = r['log']

        def first(pred):
            return next((e[1] for e in L if pred(e[2], str(e[3]) if len(e) > 3 else '')), None)
        out.append(dict(label=r['cfg']['label'],
                        brush=first(lambda k, d: k == 'lesson' and 'brush end' in d),
                        strays=[e[1] for e in L if e[2] == 'stray' and str(e[3]).startswith('dropoff')],
                        fam=first(lambda k, d: k == 'family' and d.startswith('arrive')),
                        adopt=first(lambda k, d: k == 'family' and d.startswith('adopt')),
                        homes=r['homes'], cats=r['cats']))
    return out


def fmt(x):
    return '-' if x is None else f'{x / 60:.1f}m'


def summary(prefix):
    R = runs(prefix)
    print(f'== {prefix}  ({len(R)} runs)')
    for r in R:
        print(f"  {r['label']:30s} brush {fmt(r['brush']):>5}  strays {' '.join(fmt(x) for x in r['strays'][:3]):16s} family {fmt(r['fam']):>5}  adopt {fmt(r['adopt']):>5}  homes {r['homes']}")
    for k in ('brush', 'fam', 'adopt'):
        v = [r[k] for r in R if r[k] is not None]
        print(f'  {k:6s} n={len(v):2d}/{len(R)}  median {fmt(st.median(v)) if v else "-"}  min {fmt(min(v)) if v else "-"}  max {fmt(max(v)) if v else "-"}'
              + (f'  before 5 min: {sum(1 for x in v if x < 300)}' if k != 'brush' else ''))
    s1 = [r['strays'][0] for r in R if r['strays']]
    print(f'  stray1 n={len(s1):2d}/{len(R)}  median {fmt(st.median(s1)) if s1 else "-"}')


for p in sys.argv[1:]:
    summary(p)
