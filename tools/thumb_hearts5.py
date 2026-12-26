"""Round 5: variations on the dusk open-heart tile (dG1): a wider 'heart within a heart'
band in pink-to-purple, plus camera height, gaze, eye size, highlight count, ear size and
paw size. Writes docs/thumbs3d/e*.svg."""
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import heart_d, head, FILT, OUT
from thumb_hearts4 import GINGER, sky, firefly, pawprint

DUSK = ((0, '#211d4e'), (.42, '#4e3c80'), (.72, '#b9728a'), (.86, '#f0a982'))


def band(cx, cy, s, w=22):
    d = heart_d(cx, cy, s)
    g = (f'<defs><linearGradient id="hb" gradientUnits="userSpaceOnUse" x1="0" y1="{cy - s}" x2="0" y2="{cy + s * .9}">'
         f'<stop offset="0" stop-color="#ff8cc0"/><stop offset=".5" stop-color="#e46fd0"/><stop offset="1" stop-color="#9c6cf2"/></linearGradient></defs>')
    return (g + f'<path d="{d}" fill="none" stroke="#ff7fc0" stroke-width="{w * 2.6}" opacity=".35" filter="url(#b8)"/>'
            f'<path d="{d}" fill="none" stroke="url(#hb)" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#3a1f5c" stroke-width="{w * .62}" opacity=".55" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#ffd6ec" stroke-width="{w * .1}" opacity=".5" stroke-linejoin="round"/>')


def cbox(uid, top, depth=34, b1='#e9ae6e', b2='#b06a34', inner='#3e2212', flap='#cf8c50', tape='#f2d2a4'):
    o = f'<defs><linearGradient id="bx{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></linearGradient></defs>'
    back = o + f'<path d="M{60 + depth * .5} {top - depth} L{452 - depth * .5} {top - depth} L452 {top} L60 {top}z" fill="{inner}"/>'
    front = (f'<path d="M60 {top} L-30 {top + 64} L-30 540 L40 540z" fill="{flap}"/>'
             f'<path d="M452 {top} L542 {top + 64} L542 540 L472 540z" fill="{flap}"/>'
             f'<path d="M50 {top} L462 {top} L476 540 L36 540z" fill="url(#bx{uid})"/>'
             f'<path d="M56 {top + 4} L456 {top + 4}" stroke="#fff" stroke-width="5" opacity=".35"/>'
             f'<rect x="226" y="{top + 2}" width="60" height="{540 - top}" fill="{tape}" opacity=".55"/>')
    return back, front


def bigpaws(c, xs, y, r):
    o = ''
    for x in xs:
        d = f'M{x - r} {y} Q{x - r} {y - r * 1.2} {x} {y - r * 1.2} Q{x + r} {y - r * 1.2} {x + r} {y} Q{x} {y + r * .35} {x - r} {y}z'
        o += f'<path d="{d}" fill="#000" opacity=".22" filter="url(#b4)" transform="translate(0 6)"/><path d="{d}" fill="{c["fur1"]}"/>'
        o += f'<path d="M{x - r * .3} {y - r * .45} L{x - r * .3} {y - 2} M{x + r * .3} {y - r * .45} L{x + r * .3} {y - 2}" stroke="{c["shade"]}" stroke-width="{max(3.5, r * .11)}" stroke-linecap="round" opacity=".8"/>'
    return o


def scene(uid, seed=3, hs=0.8, hy=272, top=414, depth=34, rot=0, eye=1.18, nhl=3, ear=1.0, look=(0, 0), sy=1.0,
          hcy=232, hsz=300, bw=22, pr=35, pawx=(194, 318), paw=(118, 476), nfly=14, lure=None, c=GINGER):
    R = random.Random(seed)
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024"><defs>{FILT}{sky(DUSK)}'
    o += '<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0618" stop-opacity=".55"/></radialGradient></defs>'
    o += '<rect width="512" height="512" fill="url(#sky)"/>'
    for _ in range(26):
        o += f'<circle cx="{R.uniform(0, 512):.0f}" cy="{R.uniform(0, 190):.0f}" r="{R.uniform(.6, 1.6):.1f}" fill="#fff6d8" opacity="{R.uniform(.35, .9):.2f}"/>'
    o += '<path d="M0 372 Q90 340 180 356 Q270 372 350 348 Q430 326 512 350 L512 512 L0 512Z" fill="#2f4f48"/>'
    for x in (22, 64, 108, 400, 446, 490):
        h = R.uniform(46, 74)
        o += f'<path d="M{x} {356 - h} L{x + 18} {362} L{x - 18} {362}Z" fill="#24403b"/>'
    o += '<path d="M0 404 Q128 384 256 394 Q384 404 512 388 L512 512 L0 512Z" fill="#3a6345"/>'
    o += band(256, hcy, hsz, bw)
    flies = [(R.uniform(20, 492), R.uniform(150, 420), R.uniform(2.6, 4.4)) for _ in range(nfly)]
    for x, y, r in flies[:nfly // 2] + [f for f in flies[nfly // 2:] if 100 < f[0] < 412 and 90 < f[1] < 420 and not (130 < f[0] < 382)]:
        o += firefly(x, y, r)
    back, front = cbox(uid, top, depth)
    o += back + head(uid, c, 256, hy, hs, rot, eye, look=look, nhl=nhl, ear=ear, sy=sy) + front
    o += pawprint(paw[0], paw[1], 1.25, '#6e3a16', .55)
    o += bigpaws(c, pawx, top + 14, pr)
    for x, y, r in flies[nfly // 2:]:
        if not (100 < x < 412 and 90 < y < 420):  # keep front fireflies off the face
            o += firefly(x, y, r)
    if lure:
        o += firefly(lure[0], lure[1], 6)
    return o + '<rect width="512" height="512" fill="url(#vg)"/></svg>'


V = {
    'e1': ('Wider heart band (base)', scene('e1')),
    'e2': ('High camera, kitten looks up at you', scene('e2', hy=290, top=420, depth=70, look=(0, -14), sy=0.94, hcy=226, hs=0.82)),
    'e3': ('Kitten watches a firefly', scene('e3', look=(-16, -10), rot=-5, lure=(96, 150))),
    'e4': ('Bigger eyes, one highlight', scene('e4', eye=1.36, nhl=1)),
    'e5': ('Smaller eyes, two highlights, bigger ears', scene('e5', eye=1.0, nhl=2, ear=1.22)),
    'e6': ('Big paws', scene('e6', hs=0.76, hy=270, pr=50, pawx=(180, 332))),
    'e7': ('Low camera, kitten stands tall', scene('e7', hy=246, top=420, depth=14, look=(0, 6), sy=1.04, hsz=320, hcy=236)),
    'e8': ('Small ears, rounder look, two highlights', scene('e8', ear=0.82, eye=1.26, nhl=2, hs=0.84)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
