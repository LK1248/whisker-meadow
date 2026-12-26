"""Round 11: m5 (dusty-pink blanket) with a tidy box interior (no blanket inside, or the blanket
filling the whole opening) and grass confined strictly to the dark bottom corners, drawn under the
box with a dark gap along the box and flap edges. Writes docs/thumbs3d/n*.svg."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import OUT
from thumb_hearts4 import firefly
from thumb_hearts9 import scene
from thumb_hearts10 import defs, flap, DUSTY, TOP, X0, X1, BX0, BX1, BY

B = dict(dark=.3, bright=1.12, sat=1.12, outline=3, inner='#4a2814', vig=.45, defs=defs(DUSTY))


def wall():
    return f'<path d="M{BX0} {BY} L{BX1} {BY} L{X1} {TOP} L{X0} {TOP}z" fill="url(#wall)"/>'


def fill_blanket(knit=.45):
    """The blanket fills the whole opening, tucked up against the back and side walls."""
    d = (f'M{BX0 + 3} {BY + 4} Q{(BX0 + BX1) / 2} {BY - 4} {BX1 - 3} {BY + 4} '
         f'L{X1 - 2} {TOP} L{X0 + 2} {TOP}z')
    g = ('<linearGradient id="bin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4860"/>'
         '<stop offset=".45" stop-color="#b47a92"/><stop offset="1" stop-color="#c98aa3"/></linearGradient>')
    o = f'<defs>{g}</defs><path d="{d}" fill="url(#bin)"/><path d="{d}" fill="url(#zz)" opacity="{knit}"/>'
    for cx, cy, rx in ((150, 384, 34), (362, 384, 34)):   # two soft bunched folds beside the kitten
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="13" fill="#e8b3c6" opacity=".35" filter="url(#b8)"/>'
    o += f'<path d="M{BX0 + 3} {BY + 4} Q{(BX0 + BX1) / 2} {BY - 4} {BX1 - 3} {BY + 4}" stroke="#3a1a10" stroke-width="5" opacity=".45" fill="none"/>'  # tucked edge at the back wall
    o += f'<path d="M{X0} {TOP - 2} L{X1} {TOP - 2}" stroke="#4a1a30" stroke-width="7" opacity=".35"/>'
    return o


# the dark bottom-left corner, beside the box (screen coordinates), inset so a dark gap remains
LEFT = [(0, 404), (33, 432), (27, 494), (52, 494), (58, 512), (0, 512)]


def tuft(x, y, s):
    o = ''
    for dx, h, lean in ((-5, 18, -6), (0, 24, 1), (5, 17, 7), (-2, 14, -3), (3, 20, 4)):
        bx, tipx, tipy = x + dx * s, x + (dx + lean) * s, y - h * s
        o += f'<path d="M{bx - 2.4 * s:.1f} {y:.1f} Q{bx:.1f} {y - h * s * .5:.1f} {tipx:.1f} {tipy:.1f} Q{bx + .5:.1f} {y - h * s * .45:.1f} {bx + 2.4 * s:.1f} {y:.1f}z" fill="#2f5a3c"/>'
        o += f'<path d="M{bx - 1.6 * s:.1f} {y - 2:.1f} Q{bx - .5:.1f} {y - h * s * .5:.1f} {tipx:.1f} {tipy:.1f}" stroke="#9fd4a6" stroke-width="1.2" opacity=".6" fill="none"/>'
    return o


def flower(x, y, col):
    o = ''.join(f'<circle cx="{x + 4 * math.cos(a * 1.257):.1f}" cy="{y + 4 * math.sin(a * 1.257):.1f}" r="3" fill="{col}" opacity=".85"/>' for a in range(5))
    return o + f'<circle cx="{x}" cy="{y}" r="2" fill="#ffcf5a"/>'


def corners(full=False, patch=True):
    """Grass patches confined to the two dark corners (clipped), drawn under the box."""
    spots = [(9, 452, 1.3), (22, 480, 1.4), (7, 506, 1.5), (42, 514, 1.4)]
    if full:
        spots += [(18, 434, 1.1), (30, 508, 1.2), (14, 520, 1.5)]
    out = ''
    for side in (0, 1):
        mx = (lambda x: x) if side == 0 else (lambda x: 512 - x)
        poly = ' '.join(f'{mx(x)},{y}' for x, y in LEFT)
        out += f'<clipPath id="cc{side}"><polygon points="{poly}"/></clipPath><g clip-path="url(#cc{side})">'
        if patch:  # a slightly lighter moonlit ground, so the patch reads as grass, not a hole
            out += f'<polygon points="{poly}" fill="#2a4a36"/>'
            out += f'<ellipse cx="{mx(14)}" cy="440" rx="40" ry="26" fill="#4f8a5e" opacity=".35" filter="url(#b8)"/>'
        for x, y, s in spots:
            out += tuft(mx(x), y, s)
        if full:
            out += flower(mx(20), 468 if side == 0 else 492, '#ffd6ea' if side == 0 else '#fff4dc')
        out += '</g>'
    if full:
        out += firefly(22, 420, 3) + firefly(492, 446, 2.8)
    return out


V = {
    'n1': ('m5 as it was', None),
    'n2': ('No blanket inside, grass in the corners', scene('n2', mid=wall(), post=flap(.45), pre=corners(), **B)),
    'n3': ('Blanket fills the inside, grass in the corners', scene('n3', mid=fill_blanket(), post=flap(.45), pre=corners(), **B)),
    'n4': ('No blanket inside, fuller corners', scene('n4', mid=wall(), post=flap(.45), pre=corners(True), **B)),
    'n5': ('Blanket fills the inside, fuller corners', scene('n5', mid=fill_blanket(), post=flap(.45), pre=corners(True), **B)),
    'n6': ('Blanket fills the inside, no grass', scene('n6', mid=fill_blanket(), post=flap(.45), **B)),
}
from thumb_hearts10 import V as V10
V['n1'] = (V['n1'][0], V10['m5'][1].replace('id="cc', 'id="xx'))

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
