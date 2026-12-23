"""How bot players get on with money. Usage: python tools/sim/money.py PREFIX [PREFIX2...]"""
import glob, json, re, statistics as st, sys

ECON = re.compile(r'\$(-?\d+) earned (\d+) lvl (\d+) cats (\d+).*groom (\d+)')


def load(prefix):
    out = []
    for f in sorted(glob.glob(f'tools/sim/out/{prefix}_[0-9]*.json')):
        r = json.load(open(f, encoding='utf-8'))
        L = r['log']
        ec = [(e[1],) + tuple(int(x) for x in ECON.match(e[3]).groups()) for e in L if e[2] == 'econ' and str(e[3]).startswith('$')]
        lv = {}
        for t, m, ea, l, c, g in ec:
            lv.setdefault(l, t / 60)
        out.append(dict(label=r['cfg']['label'], T=r['simT'] / 60, lv=lv,
                        fairs=[e[1] / 60 for e in L if e[2] == 'act' and e[3].startswith('shows')],
                        buys=r['stat'].get('buys', 0), brush=r['stat'].get('brush', 0), earned=ec[-1][2], money=ec[-1][1],
                        cats=r['cats'], homes=r['homes'], gift=any(e[2] == 'gift' for e in L),
                        groom=[x[5] for x in ec][::4], bad=[e[3] for e in L if e[2] in ('stuck', 'boterr')]))
    return out


def tm(x):
    return '  - ' if x is None else f'{x:4.1f}'


for p in sys.argv[1:]:
    R = load(p)
    print(f'== {p} ({len(R)} runs)')
    for r in R:
        lv = r['lv']
        print(f"  {r['label'][:28]:28s} {r['T']:.0f}m lvl2 {tm(lv.get(2))} lvl3 {tm(lv.get(3))} lvl4 {tm(lv.get(4))} fairs {len(r['fairs']):2d} [{' '.join('%.0f' % x for x in r['fairs'][:8])}]"
              f" buys {r['buys']} brush {r['brush']} earned ${r['earned']} left ${r['money']} cats {r['cats']} homes {r['homes']} groom {r['groom']}{' GIFT' if r['gift'] else ''} {r['bad'][:1] or ''}")
    if R:
        med = lambda k: st.median(k(r) for r in R)
        print(f"  MEDIAN fairs {med(lambda r: len(r['fairs']))} earned ${med(lambda r: r['earned']):.0f} homes {med(lambda r: r['homes'])} | lvl2 {sum(2 in r['lv'] for r in R)}/{len(R)} lvl3 {sum(3 in r['lv'] for r in R)}/{len(R)}")
