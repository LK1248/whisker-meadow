"""Round 16: r2 (big moon cropped by the top-left corner) with a more detailed moon: soft
darker seas, craters with lit and shaded rims, darkening toward the edge, a faint texture.
Writes docs/thumbs3d/s*.svg."""
import os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts9 import scene
from thumb_hearts14 import P2
from thumb_hearts15 import V as V15


def dmoon(x, y, r, uid, seas=.5, craters=.55, glow=1.0):
    R = random.Random(11)
    o = (f'<defs><radialGradient id="mg{uid}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c4" stop-opacity=".5"/>'
         f'<stop offset=".5" stop-color="#ffe9a8" stop-opacity=".14"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="md{uid}" cx="60%" cy="60%" r="62%"><stop offset="0" stop-color="#fffbea"/><stop offset=".7" stop-color="#f4e4b4"/><stop offset="1" stop-color="#d8c08a"/></radialGradient>'
         f'<clipPath id="mc{uid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>'
         f'<filter id="mb{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{r * .05:.1f}"/></filter>'
         f'<filter id="mt{uid}"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="4"/>'
         f'<feColorMatrix values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .25  0 0 0 .6 -.25"/></filter></defs>')
    o += f'<circle cx="{x}" cy="{y}" r="{r * 1.9}" fill="url(#mg{uid})" opacity="{glow}"/>'
    o += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#md{uid})"/><g clip-path="url(#mc{uid})">'
    # seas: soft, irregular darker patches
    for dx, dy, rx, ry, a in ((.1, .15, .42, .3, 20), (.35, -.2, .28, .22, -30), (-.25, .42, .25, .16, 10), (.45, .35, .2, .14, 40)):
        o += f'<ellipse cx="{x + dx * r:.1f}" cy="{y + dy * r:.1f}" rx="{rx * r:.1f}" ry="{ry * r:.1f}" transform="rotate({a} {x + dx * r:.1f} {y + dy * r:.1f})" fill="#c4a870" opacity="{seas}" filter="url(#mb{uid})"/>'
    o += f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" filter="url(#mt{uid})" opacity=".35"/>'
    # craters: a shaded bowl with a lit lower-right rim (light from the upper left)
    for dx, dy, cr in ((.55, .05, .12), (.2, .55, .09), (.62, .5, .07), (.0, -.05, .06), (.35, .25, .05), (.72, -.25, .06), (-.05, .7, .05)) + tuple((R.uniform(-.2, .8), R.uniform(-.3, .8), R.uniform(.02, .035)) for _ in range(8)):
        cx, cy, rr = x + dx * r, y + dy * r, cr * r
        o += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="#b89a62" opacity="{craters}"/>'
        o += f'<circle cx="{cx - rr * .2:.1f}" cy="{cy - rr * .2:.1f}" r="{rr * .78:.1f}" fill="#d6bd86" opacity="{craters}"/>'
        o += f'<path d="M{cx - rr * .7:.1f} {cy + rr * .7:.1f} A{rr:.1f} {rr:.1f} 0 0 1 {cx + rr * .7:.1f} {cy - rr * .7:.1f}" stroke="#fffbe8" stroke-width="{max(.8, rr * .18):.1f}" fill="none" opacity=".7"/>'
    o += '</g>'
    # a thin bright rim on the lit side
    o += f'<path d="M{x - r * .2:.1f} {y + r * .98:.1f} A{r} {r} 0 0 0 {x + r * .98:.1f} {y - r * .2:.1f}" stroke="#fffdf2" stroke-width="2" fill="none" opacity=".45"/>'
    return o


V = {
    'r2': V15['r2'],
    's1': ('Detailed moon', scene('s1', skyx=dmoon(46, 58, 75, 's1'), **P2)),
    's2': ('Detailed moon, softer markings', scene('s2', skyx=dmoon(46, 58, 75, 's2', seas=.32, craters=.38), **P2)),
}
if __name__ == '__main__':
    for k, (label, svg) in V.items():
        open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8').write(svg)
    print(' '.join(V))
