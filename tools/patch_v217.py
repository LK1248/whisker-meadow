"""v217: the health icon is a green plus, like a European pharmacy sign (was a leaf)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = '''const ICO_H='<svg viewBox="0 0 24 24"><path d="M4.5 19.5C4.5 10.5 10.5 4 20 4c0 9.5-6.5 15.5-15.5 15.5z" fill="#5fb35a"/><path d="M5 19L14 10" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></svg>';'''
new = '''const ICO_H='<svg viewBox="0 0 24 24"><path d="M9 2.5h6a1 1 0 0 1 1 1V8h4.5a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1H16v4.5a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V16H3.5a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1H8V3.5a1 1 0 0 1 1-1z" fill="#3fae4a"/></svg>';'''
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('v217 applied')
