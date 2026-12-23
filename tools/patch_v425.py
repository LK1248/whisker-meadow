# v425: cats climb the cat tree and the cat gym again. Two functions were called freeSpot; the later one (room for a cat
#       back from the fair) hid the one that finds a free perch, so no perch ever looked free. The perch one is now perchFree.
import io
import re
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
assert s.count('function freeSpot(') == 2
s = s.replace('function freeSpot(it){', 'function perchFree(it){', 1)
s, n = re.subn(r'\bfreeSpot\((i|it|t)\)', r'perchFree(\1)', s)
print('perch calls', n, 'left', re.findall(r'.{25}freeSpot\(.{30}', s))
io.open(P, 'w', encoding='utf-8').write(s)
# any other functions defined twice?
names = re.findall(r'^function\*? (\w+)\(', s, re.M)
print('defined twice:', sorted({x for x in names if names.count(x) > 1}))
