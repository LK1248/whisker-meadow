"""Round 12: n4 plus a small toy ball in the right side of the box, deep in the box's shadow
so it's barely noticeable. Writes docs/thumbs3d/o*.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts9 import scene
from thumb_hearts10 import flap, TOP
from thumb_hearts11 import B, wall, corners


def ball(col, x=384, y=TOP - 6, r=14, shade=.55, hl=.35, yarn=False):
    """A ball sitting in the box, its lower part hidden by the front wall; lit softly from the
    upper left, darkened by the box's shadow."""
    o = (f'<defs><radialGradient id="ball" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{col}"/>'
         f'<stop offset="1" stop-color="#1a0606"/></radialGradient></defs>')
    o += f'<ellipse cx="{x + 3}" cy="{y + r * .85}" rx="{r * 1.1}" ry="{r * .35}" fill="#120804" opacity=".5"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#ball)"/>'
    if yarn:  # a few wraps of thread
        for i, a in enumerate((-.6, .1, .8)):
            o += (f'<ellipse cx="{x}" cy="{y}" rx="{r * .95}" ry="{r * (.35 + .12 * i)}" transform="rotate({math.degrees(a):.0f} {x} {y})" '
                  f'fill="none" stroke="#000" stroke-width="1.2" opacity=".35"/>')
        o += f'<path d="M{x + r * .7} {y + r * .5} q8 2 12 10" stroke="{col}" stroke-width="2" fill="none" opacity=".6"/>'
    else:
        o += f'<path d="M{x - r} {y - 2} Q{x} {y + r * .45} {x + r} {y - 2}" stroke="#fff" stroke-width="2.2" fill="none" opacity=".18"/>'  # a stripe
    o += f'<circle cx="{x - r * .38}" cy="{y - r * .42}" r="{r * .22}" fill="#fff" opacity="{hl}"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#0b0402" opacity="{shade}"/>'  # in the box's shadow
    return o


def v(uid, **kw):
    return scene(uid, mid=wall() + ball(**kw), post=flap(.45), pre=corners(True), **B)


V = {
    'o1': ('n4 as it was', scene('o1', mid=wall(), post=flap(.45), pre=corners(True), **B)),
    'o2': ('Red ball, deep in shadow', v('o2', col='#e0322c')),
    'o3': ('Red ball, a little more visible', v('o3', col='#e0322c', shade=.35, hl=.5)),
    'o4': ('Blue ball', v('o4', col='#3d7ee8')),
    'o5': ('Mustard-yellow ball', v('o5', col='#e8b23a')),
    'o6': ('Red yarn ball', v('o6', col='#d8403a', yarn=True)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
