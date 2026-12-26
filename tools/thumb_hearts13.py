"""Round 13: o2 and o3 with the ball 50% larger in diameter. Writes docs/thumbs3d/p*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts10 import TOP
from thumb_hearts12 import v, V as V12
V = {
    'o2': V12['o2'], 'o3': V12['o3'],
    'p1': ('Red ball in shadow, 50% larger', v('p1', col='#e0322c', r=21, x=382, y=TOP - 9)),
    'p2': ('Red ball more visible, 50% larger', v('p2', col='#e0322c', r=21, x=382, y=TOP - 9, shade=.35, hl=.5)),
}
if __name__ == '__main__':
    for k, (label, svg) in V.items():
        open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(svg)
    print(' '.join(V))
