"""Summarize clip monitor results from ux bot runs: python tools/sim/clipsum.py prefix"""
import json, sys, glob, collections
pre = sys.argv[1]
tot = collections.Counter(); fr = 0; allf = 0
for f in sorted(glob.glob(f'tools/sim/out/{pre}*.json')):
    d = json.load(open(f, encoding='utf8')); fr += d.get('clipFrames', 0); allf += d.get('clipAll', 0)
    print(f, 'cats', d['cats'], 'simT', round(d['simT']), 'clipFrames', d.get('clipFrames'), '/', d.get('clipAll'), 'events', len(d['clips']))
    for e in d['clips']:
        k = ' | '.join(sorted([e['a']['st'] + (' kit' if e['a']['sc'] < 0.9 else '') + (' use:' + e['a']['use'] if e['a']['use'] else '') + (' pin' if e['a']['pin'] else ''),
                               e['b']['st'] + (' kit' if e['b']['sc'] < 0.9 else '') + (' use:' + e['b']['use'] if e['b']['use'] else '') + (' pin' if e['b']['pin'] else '')])) + f" [{e['kind']}] P={e['P']}"
        tot[k] += e.get('frames', 8)
print('TOTAL clip frames', fr, '/', allf)
for k, n in tot.most_common(25): print(n, k)
