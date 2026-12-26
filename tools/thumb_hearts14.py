"""Round 14: p2 plus a moon in the sky (behind the heart line, unaffected by the darkening).
Writes docs/thumbs3d/q*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts9 import scene
from thumb_hearts10 import flap, TOP
from thumb_hearts11 import B, wall, corners
from thumb_hearts12 import ball
from thumb_hearts13 import V as V13

P2 = dict(mid=wall() + ball('#e0322c', r=21, x=382, y=TOP - 9, shade=.35, hl=.5), post=flap(.45), pre=corners(True), **B)


def moon(x, y, r, crescent=0.0, glow=1.0, tilt=-25, uid='m'):
    """A soft moon. crescent > 0 cuts it with an offset circle (fraction of r)."""
    o = (f'<defs><radialGradient id="mg{uid}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3c4" stop-opacity=".55"/>'
         f'<stop offset=".45" stop-color="#ffe9a8" stop-opacity=".18"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="md{uid}" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#fffbe8"/><stop offset="1" stop-color="#eed9a0"/></radialGradient>')
    if crescent:
        o += (f'<mask id="mk{uid}"><rect x="{x - r - 2}" y="{y - r - 2}" width="{2 * r + 4}" height="{2 * r + 4}" fill="#fff"/>'
              f'<circle cx="{x + r * crescent}" cy="{y - r * crescent * .35}" r="{r * .92}" fill="#000" transform="rotate({tilt} {x} {y})"/></mask>')
    o += '</defs>'
    o += f'<circle cx="{x}" cy="{y}" r="{r * 3.2}" fill="url(#mg{uid})" opacity="{glow}"/>'
    m = f' mask="url(#mk{uid})"' if crescent else ''
    o += f'<g{m}><circle cx="{x}" cy="{y}" r="{r}" fill="url(#md{uid})"/>'
    if not crescent:  # a few soft craters
        for dx, dy, cr in ((-.3, -.15, .2), (.25, .25, .14), (.15, -.4, .1), (-.1, .4, .09)):
            o += f'<circle cx="{x + dx * r:.1f}" cy="{y + dy * r:.1f}" r="{cr * r:.1f}" fill="#d9c288" opacity=".45"/>'
    return o + '</g>'


V = {
    'p2': V13['p2'],
    'q1': ('Crescent moon inside the heart, upper right', scene('q1', skyx=moon(390, 62, 20, crescent=.55, uid='1'), **P2)),
    'q2': ('Small full moon inside the heart, upper right', scene('q2', skyx=moon(392, 64, 17, uid='2'), **P2)),
    'q3': ('Crescent inside the heart, upper left', scene('q3', skyx=moon(124, 62, 20, crescent=.55, tilt=25, uid='3'), **P2)),
    'q4': ('Bigger full moon inside the heart, upper right', scene('q4', skyx=moon(386, 66, 25, uid='4'), **P2)),
    'q5': ('Big soft moon behind the kitten (halo)', scene('q5', skyx=moon(256, 175, 120, glow=.7, uid='5').replace('fill="url(#md5)"', 'fill="url(#md5)" opacity=".55"'), **P2)),
    'q6': ('Moon partly behind the heart line, upper left', scene('q6', skyx=moon(86, 64, 30, uid='6'), **P2)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
