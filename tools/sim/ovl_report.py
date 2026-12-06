"""Summarize overlap-monitor lines ('ovl') from UX bot runs: which attention items start while another is up, and which
end at the same moment another starts. Player-opened menus are listed separately (they're the player's own choice).
Usage: python tools/sim/ovl_report.py [glob]   (default tools/sim/out/ux_[0-9]*.json)"""
import json, glob, sys, re
from collections import Counter, defaultdict
pat = sys.argv[1] if len(sys.argv) > 1 else 'tools/sim/out/ux_[0-9]*.json'
files = sorted(glob.glob(pat))
start = Counter(); cut = Counter(); ex = defaultdict(list)
PLAYER_MODAL = re.compile(r'^M:(Sanctuary|My meadow|How to play|shop|wall|Shop)')
def norm(x):
    x = re.sub(r'^M:(.*)$', lambda m: 'M:' + re.sub(r'[^A-Za-z ]', '', m.group(1)).strip()[:14], x)
    return x
for f in files:
    r = json.load(open(f, encoding='utf-8'))
    for wall, gt, ev, d in r['log']:
        if ev != 'ovl': continue
        m = re.match(r'(\S+) STARTED-DURING (.*)', d)
        if m:
            new = norm(m.group(1)); olds = [norm(o) for o in m.group(2).split(',')]
            for o in olds:
                k = f'{new}  during  {o}'; start[k] += 1
                if len(ex[k]) < 3: ex[k].append(f"{r['id']}@{gt:.0f}")
            continue
        m = re.match(r'(\S+) ENDED-AS (\S+) STARTED \(after ([\d.]+)s\)', d)
        if m:
            for n in m.group(2).split(','):
                k = f'{norm(m.group(1))}  cut-by  {norm(n)}'; cut[k] += 1
                if len(ex[k]) < 3: ex[k].append(f"{r['id']}@{gt:.0f} after {m.group(3)}s")
print(f'{len(files)} runs')
print('\n== started while another was up ==')
for k, n in start.most_common():
    print(f'{n:4d}  {k}   e.g. {", ".join(ex[k])}')
print('\n== ended in the same frame another started ==')
for k, n in cut.most_common():
    print(f'{n:4d}  {k}   e.g. {", ".join(ex[k])}')
