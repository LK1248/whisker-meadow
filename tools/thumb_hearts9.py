"""Round 9: k5 (camera x1.24, heart line 34) with more contrast: darker background, brighter
kitten, a glow behind the kitten, a dark sticker outline, a black border, a punchier heart.
Writes docs/thumbs3d/l*.svg."""
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import head, FILT, OUT
from thumb_hearts4 import GINGER, sky, firefly, pawprint
from thumb_hearts5 import DUSK, band, bigpaws
from thumb_hearts6 import topbox


def scene(uid, k=1.24, bw=34, ay=330, seed=3, hs=0.78, hy=300, top=410, w=340, depth=62, taper=34, eye=1.24,
          nhl=2, look=(0, -13), sy=0.93, hcy=228, hsz=300, pr=34, pawx=(206, 306), nfly=14, c=GINGER,
          dark=0.0, bright=1.0, sat=1.0, glow=0.0, outline=0, border=0, heartk=1.0, contrast=1.0, vig=.55, mid='', post='', corner='', inner='#2e170a', defs='', pre='', skyx=''):
    bk = 1 + (k - 1) * 0.25
    R = random.Random(seed)
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024"><defs>{FILT}{sky(DUSK)}{defs}'
    o += f'<radialGradient id="vg" cx="50%" cy="45%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0618" stop-opacity="{vig}"/></radialGradient>'
    o += '<radialGradient id="cg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe6b8" stop-opacity="1"/><stop offset=".55" stop-color="#ffb07a" stop-opacity=".45"/><stop offset="1" stop-color="#ff7ac0" stop-opacity="0"/></radialGradient>'
    # kitten: brightness + saturation
    o += (f'<filter id="fg" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">'
          f'<feColorMatrix type="saturate" values="{sat}"/>'
          f'<feComponentTransfer><feFuncR type="linear" slope="{bright}"/><feFuncG type="linear" slope="{bright}"/><feFuncB type="linear" slope="{bright}"/></feComponentTransfer><feOffset dx="0" dy="0" result="c"/>')
    if outline:
        o += (f'<feMorphology in="SourceAlpha" operator="dilate" radius="{outline}" result="d"/>'
              f'<feFlood flood-color="#1a0f24"/><feComposite in2="d" operator="in" result="ol"/>'
              f'<feMerge><feMergeNode in="ol"/><feMergeNode in="c"/></feMerge>')
    o += '</filter>'
    o += (f'<filter id="all" color-interpolation-filters="sRGB"><feComponentTransfer>'
          f'<feFuncR type="linear" slope="{contrast}" intercept="{(1 - contrast) / 2}"/><feFuncG type="linear" slope="{contrast}" intercept="{(1 - contrast) / 2}"/>'
          f'<feFuncB type="linear" slope="{contrast}" intercept="{(1 - contrast) / 2}"/></feComponentTransfer></filter></defs>')
    o += '<g filter="url(#all)">'
    o += '<rect width="512" height="512" fill="url(#sky)"/>'
    o += f'<g transform="translate(256 {ay}) scale({bk}) translate(-256 -{ay})">'
    for _ in range(26):
        o += f'<circle cx="{R.uniform(0, 512):.0f}" cy="{R.uniform(-40, 170):.0f}" r="{R.uniform(.6, 1.6):.1f}" fill="#fff6d8" opacity="{R.uniform(.35, .9):.2f}"/>'
    o += '<path d="M-60 300 Q90 272 180 286 Q270 300 350 278 Q430 258 572 280 L572 600 L-60 600Z" fill="#2f4f48"/>'
    for x in (22, 64, 108, 400, 446, 490):
        h = R.uniform(40, 64)
        o += f'<path d="M{x} {288 - h} L{x + 16} {292} L{x - 16} {292}Z" fill="#24403b"/>'
    o += '<path d="M-60 330 Q128 312 256 322 Q384 332 572 316 L572 600 L-60 600Z" fill="#3a6345"/>'
    for _ in range(40):
        x, y = R.uniform(0, 512), R.uniform(340, 512)
        o += f'<path d="M{x:.0f} {y:.0f} l-3 -9 M{x:.0f} {y:.0f} l0 -11 M{x:.0f} {y:.0f} l3 -9" stroke="#4f8058" stroke-width="2" stroke-linecap="round" opacity=".6"/>'
    if dark:  # darken the sky and ground, but not the heart, the fireflies or the kitten
        o += f'<rect x="-100" y="-100" width="712" height="712" fill="#0b0618" opacity="{dark}"/>'
    o += skyx
    hb = band(256, hcy, hsz, bw)
    if heartk != 1.0:  # a stronger neon: brighter glow, lighter inner line
        hb = hb.replace('opacity=".35" filter="url(#b8)"', f'opacity="{min(1, .35 * heartk):.2f}" filter="url(#b8)"').replace('opacity=".55" stroke-linejoin', f'opacity="{.55 / heartk:.2f}" stroke-linejoin')
    o += hb
    flies = [(R.uniform(20, 492), R.uniform(130, 420), R.uniform(2.6, 4.4)) for _ in range(nfly)]
    for x, y, r in flies[:nfly // 2]:
        o += firefly(x, y, r)
    o += '</g>'
    if glow:
        o += f'<ellipse cx="256" cy="{ay - 50}" rx="{230 * k}" ry="{200 * k}" fill="url(#cg)" opacity="{glow}"/>'
    o += pre
    back, front = topbox(uid, top, w, depth, taper, True, inner=inner)
    o += f'<g filter="url(#fg)"><g transform="translate(256 {ay}) scale({k}) translate(-256 -{ay})">'
    o += f'<ellipse cx="256" cy="{top + 132}" rx="{w * .62}" ry="26" fill="#000" opacity=".3" filter="url(#b8)"/>'
    o += back + mid + head(uid, c, 256, hy, hs, 0, eye, look=look, nhl=nhl, ear=1.0, sy=sy) + front
    o += pawprint(128, 490, 1.15, '#6e3a16', .5) + post
    o += bigpaws(c, pawx, top + 12, pr)
    o += '</g></g>' + corner
    for x, y, r in flies[nfly // 2:]:
        if not (60 < x < 452 and 40 < y < 520):
            o += firefly(x, y, r)
    o += '<rect width="512" height="512" fill="url(#vg)"/>'
    if border:
        o += f'<rect x="{border / 2}" y="{border / 2}" width="{512 - border}" height="{512 - border}" rx="{30}" fill="none" stroke="#120a1c" stroke-width="{border}"/>'
    return o + '</g></svg>'


B = dict(dark=.3, bright=1.12, sat=1.12)
V = {
    'l1': ('k5 as it is', scene('l1')),
    'l2': ('Darker background', scene('l2', dark=.3)),
    'l3': ('Darker background, brighter kitten', scene('l3', **B)),
    'l4': ('+ warm glow behind the kitten', scene('l4', glow=.55, **B)),
    'l5': ('+ black border', scene('l5', border=14, **B)),
    'l6': ('+ dark sticker outline on the kitten', scene('l6', outline=3, **B)),
    'l7': ('+ brighter neon heart', scene('l7', heartk=2.2, **B)),
    'l8': ('Whole image more contrast', scene('l8', contrast=1.18, sat=1.1)),
    'l9': ('Loud: all of the above', scene('l9', dark=.4, bright=1.16, sat=1.25, glow=.55, outline=3, border=14, heartk=2.2, contrast=1.08)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
