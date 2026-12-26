"""Round 15: q6 with a 2-3x larger moon on the left, possibly cropped by the edges.
Writes docs/thumbs3d/r*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts9 import scene
from thumb_hearts14 import moon, P2, V as V14


def big(uid, x, y, r, **kw):
    m = moon(x, y, r, uid=uid, **kw).replace(f'r="{r * 3.2}"', f'r="{r * 1.9}"')  # a tighter glow for a big moon
    return scene(uid, skyx=m, **P2)


V = {
    'q6': V14['q6'],
    'r1': ('2x moon, upper left', big('r1', 70, 74, 60)),
    'r2': ('2.5x moon, cropped by the top-left corner', big('r2', 46, 58, 75)),
    'r3': ('3x moon, cropped by the left edge', big('r3', 22, 96, 90)),
    'r4': ('2.5x moon, lower, behind the left ear', big('r4', 74, 118, 75)),
    'r5': ('2.5x crescent, cropped by the top-left corner', big('r5', 46, 58, 75, crescent=.45, tilt=25)),
}
if __name__ == '__main__':
    for k, (label, svg) in V.items():
        open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(svg)
    print(' '.join(V))
