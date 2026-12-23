"""Readable trace of one bot run. Usage: trace.py ID FROM_S TO_S"""
import json, sys
sys.stdout.reconfigure(encoding='utf-8')
r = json.load(open(f'tools/sim/out/{sys.argv[1]}.json', encoding='utf-8')); last = None; n = 0
for e in r['log']:
    if float(sys.argv[2]) <= e[1] <= float(sys.argv[3]) and e[2] not in ('ovl', 'gates', 'vault', 'hop', 'down', 'up', 'pace', 'storage'):
        k = (e[2], str(e[3])[:60]); n += 1
        if k != last: print(round(e[1]), e[2], str(e[3])[:230])
        last = k
