"""Round 6: the box seen from above (camera high, looking down at a stray on the ground):
front face narrows toward the bottom, the opening is a dark shape with a narrower back edge,
flaps open outward and up behind the cat. Eyes a touch smaller than e4, kitten looks up.
Writes docs/thumbs3d/f*.svg."""
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import head, FILT, OUT
from thumb_hearts4 import GINGER, sky, firefly, pawprint
from thumb_hearts5 import DUSK, band, bigpaws


def topbox(uid, top=400, w=380, depth=60, taper=34, flaps=True, b1='#e9ae6e', b2='#a8622e', inner='#2e170a'):
    """Box seen from above. top = y of the front rim; w = front rim width; depth = how much
    of the opening shows (higher camera = deeper); taper = how much the front face narrows
    toward the bottom; back rim is narrower than the front rim (it is farther away)."""
    x0, x1 = 256 - w / 2, 256 + w / 2
    bi = w * .1                     # back rim inset: farther edge looks narrower
    bx0, bx1, by = x0 + bi, x1 - bi, top - depth
    d = (f'<defs><linearGradient id="bx{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></linearGradient>'
         f'<linearGradient id="bi{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c0d05"/><stop offset="1" stop-color="{inner}"/></linearGradient>'
         f'<linearGradient id="fl{uid}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d9955a"/><stop offset="1" stop-color="#f2c08a"/></linearGradient></defs>')
    back = d
    if flaps:
        fh = depth * .7 + 26
        # back flap: stands up behind the opening
        back += f'<path d="M{bx0} {by} L{bx1} {by} L{bx1 - 14} {by - fh * .75} L{bx0 + 14} {by - fh * .75}z" fill="url(#fl{uid})"/>'
        back += f'<path d="M{bx0} {by} L{bx1} {by}" stroke="#8a4c22" stroke-width="3" opacity=".5"/>'
        # side flaps: hinge on the side rims, open outward and up
        back += f'<path d="M{bx0} {by} L{x0} {top} L{x0 - fh * .7} {top - fh * .55} L{bx0 - fh * .55} {by - fh * .8}z" fill="url(#fl{uid})"/>'
        back += f'<path d="M{bx1} {by} L{x1} {top} L{x1 + fh * .7} {top - fh * .55} L{bx1 + fh * .55} {by - fh * .8}z" fill="url(#fl{uid})"/>'
        back += f'<path d="M{bx0} {by} L{x0} {top} M{bx1} {by} L{x1} {top}" stroke="#8a4c22" stroke-width="3" opacity=".45"/>'
    # the opening (dark inside), cat comes out of it
    back += f'<path d="M{bx0} {by} L{bx1} {by} L{x1} {top} L{x0} {top}z" fill="url(#bi{uid})"/>'
    # inner side walls catch a little light
    back += f'<path d="M{bx0} {by} L{x0} {top} L{x0 + 20} {top} L{bx0 + 10} {by + 4}z" fill="#5a2f14" opacity=".8"/>'
    back += f'<path d="M{bx1} {by} L{x1} {top} L{x1 - 20} {top} L{bx1 - 10} {by + 4}z" fill="#4a2510" opacity=".8"/>'
    # front face: narrows toward the bottom (looking down at it)
    front = f'<path d="M{x0} {top} L{x1} {top} L{x1 - taper} 540 L{x0 + taper} 540z" fill="url(#bx{uid})"/>'
    # front flap folded down over the face
    front += f'<path d="M{x0} {top} L{x1} {top} L{x1 + 6} {top + 46} L{x0 - 6} {top + 46}z" fill="#d38e52"/>'
    front += f'<path d="M{x0 - 6} {top + 46} L{x1 + 6} {top + 46}" stroke="#7d421a" stroke-width="3" opacity=".45"/>'
    front += f'<path d="M{x0 + 4} {top + 3} L{x1 - 4} {top + 3}" stroke="#fff" stroke-width="4" opacity=".35"/>'
    front += f'<rect x="232" y="{top + 46}" width="48" height="{540 - top}" fill="#f2d2a4" opacity=".5"/>'
    return back, front


def scene(uid, seed=3, hs=0.78, hy=300, top=410, w=340, depth=62, taper=34, rot=0, eye=1.24, nhl=2, ear=1.0,
          look=(0, -13), sy=0.93, hcy=228, hsz=300, bw=22, pr=34, pawx=(206, 306), paw=(128, 490), nfly=14,
          flaps=True, c=GINGER):
    R = random.Random(seed)
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024"><defs>{FILT}{sky(DUSK)}'
    o += '<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0618" stop-opacity=".55"/></radialGradient></defs>'
    o += '<rect width="512" height="512" fill="url(#sky)"/>'
    for _ in range(26):
        o += f'<circle cx="{R.uniform(0, 512):.0f}" cy="{R.uniform(0, 170):.0f}" r="{R.uniform(.6, 1.6):.1f}" fill="#fff6d8" opacity="{R.uniform(.35, .9):.2f}"/>'
    # higher camera: the horizon sits higher, more ground shows
    o += '<path d="M0 300 Q90 272 180 286 Q270 300 350 278 Q430 258 512 280 L512 512 L0 512Z" fill="#2f4f48"/>'
    for x in (22, 64, 108, 400, 446, 490):
        h = R.uniform(40, 64)
        o += f'<path d="M{x} {288 - h} L{x + 16} {292} L{x - 16} {292}Z" fill="#24403b"/>'
    o += '<path d="M0 330 Q128 312 256 322 Q384 332 512 316 L512 512 L0 512Z" fill="#3a6345"/>'
    for _ in range(40):  # grass tufts on the ground around the box
        x, y = R.uniform(0, 512), R.uniform(340, 512)
        o += f'<path d="M{x:.0f} {y:.0f} l-3 -9 M{x:.0f} {y:.0f} l0 -11 M{x:.0f} {y:.0f} l3 -9" stroke="#4f8058" stroke-width="2" stroke-linecap="round" opacity=".6"/>'
    o += band(256, hcy, hsz, bw)
    flies = [(R.uniform(20, 492), R.uniform(130, 420), R.uniform(2.6, 4.4)) for _ in range(nfly)]
    for x, y, r in flies[:nfly // 2]:
        o += firefly(x, y, r)
    back, front = topbox(uid, top, w, depth, taper, flaps)
    o += f'<ellipse cx="256" cy="{top + 132}" rx="{w * .62}" ry="26" fill="#000" opacity=".3" filter="url(#b8)"/>'
    o += back + head(uid, c, 256, hy, hs, rot, eye, look=look, nhl=nhl, ear=ear, sy=sy) + front
    o += pawprint(paw[0], paw[1], 1.15, '#6e3a16', .5)
    o += bigpaws(c, pawx, top + 12, pr)
    for x, y, r in flies[nfly // 2:]:
        if not (90 < x < 422 and 60 < y < 520):
            o += firefly(x, y, r)
    return o + '<rect width="512" height="512" fill="url(#vg)"/></svg>'


V = {
    'f1': ('Box from above, looks up, medium eyes', scene('f1')),
    'f2': ('Higher camera, deeper box, head foreshortened', scene('f2', depth=92, top=420, hy=318, sy=0.88, look=(0, -16), taper=46, hcy=222)),
    'f3': ('One big highlight, eyes between e1 and e4', scene('f3', eye=1.3, nhl=1)),
    'f4': ('Head tilt, looking up', scene('f4', rot=-7, look=(-4, -14), eye=1.22)),
    'f5': ('Small and lost: box lower and smaller', scene('f5', hs=0.68, top=430, w=300, depth=70, hy=338, pawx=(212, 300), pr=30, hcy=236, eye=1.26)),
    'f6': ('No flaps, three highlights', scene('f6', flaps=False, nhl=3, eye=1.2)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
