"""Round 10: l6 plus detail in the dark areas: a pink knit blanket bunched inside the box with a
flap hanging over the front rim on the left (like the web icon), a warmer box interior, and
moonlit grass, flowers and fireflies in the bottom corners. Writes docs/thumbs3d/m*.svg."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts4 import firefly
from thumb_hearts9 import scene

TOP, X0, X1, BX0, BX1, BY = 410, 86, 426, 120, 392, 348   # box geometry (l6 defaults, pre-zoom)
L6 = dict(dark=.3, bright=1.12, sat=1.12, outline=3)


def defs(p):  # p: (light, mid, dark, knit) blanket colours
    lt, md, dk, kn = p
    return (f'<linearGradient id="bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset=".55" stop-color="{md}"/><stop offset="1" stop-color="{dk}"/></linearGradient>'
            f'<linearGradient id="bf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset=".25" stop-color="{md}"/><stop offset="1" stop-color="{md}"/></linearGradient>'
            f'<pattern id="zz" width="14" height="9" patternUnits="userSpaceOnUse"><path d="M0 6 L3.5 2 L7 6 L10.5 2 L14 6" stroke="{kn}" stroke-width="1.6" fill="none" stroke-linejoin="round"/></pattern>'
            '<linearGradient id="bsh" x1="0" y1="0" x2="1" y2="1"><stop offset=".3" stop-color="#5a1838" stop-opacity="0"/><stop offset="1" stop-color="#5a1838" stop-opacity=".35"/></linearGradient>'
            '<radialGradient id="wall" cx="50%" cy="20%" r="70%"><stop offset="0" stop-color="#8a5228" stop-opacity=".75"/><stop offset="1" stop-color="#3a1d0c" stop-opacity="0"/></radialGradient>')


def inside(knit=.55, warm=True):
    """Warm back wall + blanket bunched in the box (behind the kitten)."""
    o = ''
    if warm:
        o += f'<path d="M{BX0} {BY} L{BX1} {BY} L{X1} {TOP} L{X0} {TOP}z" fill="url(#wall)"/>'
    # wavy top edge, higher (more bunched) toward the sides
    pts = []
    for i in range(0, 41):
        x = X0 + 4 + (X1 - X0 - 8) * i / 40
        side = abs(x - 256) / 170
        y = 392 - 20 * side ** 1.5 + 5 * math.sin(i * 1.3) + 3 * math.sin(i * .55)
        pts.append((x, y))
    d = f'M{X0 + 2} {TOP + 2} ' + ' '.join(f'L{x:.1f} {y:.1f}' for x, y in pts) + f' L{X1 - 2} {TOP + 2}z'
    o += f'<path d="{d}" fill="url(#bk)"/><path d="{d}" fill="url(#zz)" opacity="{knit}"/>'
    # fold shadows between the bumps
    o += f'<path d="M{X0} {TOP - 2} L{X1} {TOP - 2}" stroke="#4a1a30" stroke-width="7" opacity=".35"/>'  # the front wall's shadow on it
    return o


def flap(knit=.55, drop=96, w0=104, w1=236):
    """Blanket hanging over the front rim on the left: a soft, slightly slanted drape."""
    t = TOP - 3
    bl, br = (w0 - 8, t + drop), (w1 - 18, t + drop * .78)   # bottom corners: the left one hangs lower
    n = 9
    edge = ' '.join(f'L{br[0] + (bl[0] - br[0]) * i / n:.1f} {br[1] + (bl[1] - br[1]) * i / n + 6 * math.sin(i * 2.1):.1f}' for i in range(1, n))
    d = (f'M{w0 + 4} {t} L{w1} {t} Q{w1 + 4} {t + drop * .4} {br[0]} {br[1]} {edge} L{bl[0]} {bl[1]} '
         f'Q{w0 - 14} {t + drop * .45} {w0 + 4} {t}z')
    o = f'<path d="{d}" transform="translate(6 9)" fill="#3a1a08" opacity=".35" filter="url(#b8)"/>'
    o += f'<path d="{d}" fill="url(#bf)"/><path d="{d}" fill="url(#zz)" opacity="{knit}"/>'
    o += f'<path d="{d}" fill="url(#bsh)"/>'   # soft shading: darker toward the bottom-right
    o += f'<path d="M{w0 + 2} {t + 2} Q{(w0 + w1) / 2} {t - 9} {w1 + 2} {t + 2}" stroke="#ffd6e6" stroke-width="7" opacity=".5" fill="none" stroke-linecap="round"/>'
    return o


def corners(n=10, flowers=4, flies=3, seed=7):
    """Moonlit grass at the bottom corners (screen coordinates, beside the box)."""
    R = random.Random(seed)
    o = ''
    spots = [(R.uniform(-6, 44), R.uniform(380, 520)) for _ in range(n // 2)] + [(R.uniform(468, 518), R.uniform(380, 520)) for _ in range(n - n // 2)]
    for x, y in spots:
        s = R.uniform(.9, 1.5)
        for dx, h, lean in ((-5, 18, -6), (0, 24, 1), (5, 17, 7), (-2, 14, -3)):
            bx, tipx, tipy = x + dx * s, x + (dx + lean) * s, y - h * s
            o += f'<path d="M{bx - 2.4 * s:.1f} {y:.1f} Q{bx:.1f} {y - h * s * .5:.1f} {tipx:.1f} {tipy:.1f} Q{bx + .5:.1f} {y - h * s * .45:.1f} {bx + 2.4 * s:.1f} {y:.1f}z" fill="#2f5a3c"/>'
            o += f'<path d="M{bx - 1.6 * s:.1f} {y - 2:.1f} Q{bx - .5:.1f} {y - h * s * .5:.1f} {tipx:.1f} {tipy:.1f}" stroke="#9fd4a6" stroke-width="1.2" opacity=".6" fill="none"/>'
    for i in range(flowers):
        x = R.uniform(4, 40) if i % 2 == 0 else R.uniform(472, 508)
        y = R.uniform(400, 500)
        col = R.choice(['#ffd6ea', '#fff4dc', '#e6d4ff'])
        for a in range(5):
            o += f'<circle cx="{x + 4 * math.cos(a * 1.257):.1f}" cy="{y + 4 * math.sin(a * 1.257):.1f}" r="3" fill="{col}" opacity=".85"/>'
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="#ffcf5a"/>'
    for i in range(flies):
        o += firefly(R.uniform(8, 44) if i % 2 == 0 else R.uniform(468, 504), R.uniform(360, 470), R.uniform(2.6, 3.6))
    return o


PINK = ('#f7b3cf', '#e58ab0', '#b05680', '#ffd2e3')     # like the web icon
DUSTY = ('#e8b3c6', '#c98aa3', '#8e5670', '#f2cfdc')    # muted
B = dict(L6, inner='#4a2814')
V = {
    'm1': ('l6 as it is', scene('m1', **L6)),
    'm2': ('Pink blanket inside + hanging on the left', scene('m2', defs=defs(PINK), mid=inside(), post=flap(), **B)),
    'm3': ('Blanket + a hint of grass in the corners', scene('m3', defs=defs(PINK), mid=inside(), post=flap(), corner=corners(6, 2, 2), vig=.45, **B)),
    'm4': ('Blanket + fuller grass, flowers, fireflies', scene('m4', defs=defs(PINK), mid=inside(), post=flap(), corner=corners(12, 5, 4), vig=.32, **B)),
    'm5': ('Muted dusty-pink blanket + hint of grass', scene('m5', defs=defs(DUSTY), mid=inside(.45), post=flap(.45), corner=corners(6, 2, 2), vig=.45, **B)),
    'm6': ('Longer blanket flap + hint of grass', scene('m6', defs=defs(PINK), mid=inside(), post=flap(drop=128, w0=96, w1=244), corner=corners(6, 2, 2), vig=.45, **B)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
