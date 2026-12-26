"""Round 4: open heart (thin glowing outline only), the game's dusk sky (same stops as the
splash scene) over a dark meadow with fireflies, kitten in a cardboard box with a paw print.
Writes docs/thumbs3d/d*.svg."""
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import heart_d, sparkle, head, paws, box, FILT, WHITE, ORANGE, OUT

GINGER = dict(ORANGE, fur1='#ffc47a', fur2='#f2862a', iris1='#e4fb8a', iris2='#4f9e2c')
CARD = dict(b1='#e9ae6e', b2='#b06a34', inner='#3e2212', flap='#cf8c50', tape='#f2d2a4')


def sky(stops):
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient>'


def ring(cx, cy, s, col, w, glow=True):
    d = heart_d(cx, cy, s)
    o = ''
    if glow:
        o += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w * 3.5}" opacity=".45" filter="url(#b8)"/>'
    o += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
    o += f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w * .3}" opacity=".6" stroke-linejoin="round"/>'
    return o


def firefly(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r * 4.5}" fill="#ffe46a" opacity=".55" filter="url(#b6)"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffbd0"/>')


def pawprint(x, y, s, col, op):
    o = f'<g fill="{col}" opacity="{op}" transform="translate({x},{y}) rotate(-14) scale({s})">'
    o += '<ellipse cx="0" cy="6" rx="13" ry="11"/>'
    for dx, dy in ((-14, -10), (-5, -17), (5, -17), (14, -10)):
        o += f'<ellipse cx="{dx}" cy="{dy}" rx="4.6" ry="5.8"/>'
    return o + '</g>'


def scene(uid, c, seed=3, hs=0.8, hy=272, top=414, rot=0, eye=1.18, hcy=232, hsz=300, rw=9, rcol='#ff6f9c',
          stops=((0, '#211d4e'), (.42, '#4e3c80'), (.72, '#b9728a'), (.86, '#f0a982')), nfly=14, paw=(118, 476)):
    R = random.Random(seed)
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024"><defs>{FILT}{sky(stops)}'
    o += '<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0618" stop-opacity=".55"/></radialGradient></defs>'
    o += '<rect width="512" height="512" fill="url(#sky)"/>'
    for _ in range(26):  # stars in the upper sky
        o += f'<circle cx="{R.uniform(0, 512):.0f}" cy="{R.uniform(0, 190):.0f}" r="{R.uniform(.6, 1.6):.1f}" fill="#fff6d8" opacity="{R.uniform(.35, .9):.2f}"/>'
    # far hills + pine silhouettes + near meadow
    o += '<path d="M0 372 Q90 340 180 356 Q270 372 350 348 Q430 326 512 350 L512 512 L0 512Z" fill="#2f4f48"/>'
    for x in (22, 64, 108, 400, 446, 490):
        h = R.uniform(46, 74)
        o += f'<path d="M{x} {356 - h} L{x + 18} {362} L{x - 18} {362}Z" fill="#24403b"/>'
    o += '<path d="M0 404 Q128 384 256 394 Q384 404 512 388 L512 512 L0 512Z" fill="#3a6345"/>'
    o += ring(256, hcy, hsz, rcol, rw)
    flies = [(R.uniform(20, 492), R.uniform(150, 420), R.uniform(2.6, 4.4)) for _ in range(nfly)]
    for x, y, r in flies[:nfly // 2]:
        o += firefly(x, y, r)
    back, front = box(uid, top, **CARD)
    o += back + head(uid, c, 256, hy, hs, rot, eye) + front
    o += pawprint(paw[0], paw[1], 1.25, '#6e3a16', .55)
    o += paws(uid, c, [194, 318], top + 14, 35)
    for x, y, r in flies[nfly // 2:]:
        o += firefly(x, y, r)
    o += '<rect width="512" height="512" fill="url(#vg)"/></svg>'
    return o


V = {
    'dG1': ('Open heart, dusk, ginger', scene('g1', GINGER)),
    'dG2': ('Open heart, dusk, ginger, tilt, smaller heart', scene('g2', GINGER, seed=8, rot=-8, hs=0.78, hy=266, hcy=214, hsz=230, rw=8, paw=(394, 480))),
    'dG3': ('Open heart, golden dusk, ginger', scene('g3', GINGER, seed=5, rcol='#ff85ad', stops=((0, '#2a2458'), (.45, '#5a4588'), (.72, '#c9807f'), (.88, '#f3b487')), nfly=18)),
    'dW1': ('Open heart, dusk, white', scene('w1', WHITE)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
