"""Polished heart thumbnails (round 2). Same heart as the newborn-kitten moment
(heartPath shape, #ff5d8f, white shine), now with shading, gloss and glow; cuter cat
with soft shading, fluffy cheeks and layered eye shine. Writes docs/thumbs3d/p*.svg."""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'thumbs3d')
MIR = '<g transform="matrix(-1 0 0 1 512 0)">{}</g>'


def heart_d(cx, cy, s):
    return (f'M{cx},{cy + s * .9} C{cx - s * 1.6},{cy - s * .1} {cx - s * .7},{cy - s * 1.3} {cx},{cy - s * .45} '
            f'C{cx + s * .7},{cy - s * 1.3} {cx + s * 1.6},{cy - s * .1} {cx},{cy + s * .9}Z')


def heart(uid, cx, cy, s, c1='#ff8db1', c2='#ff5d8f', c3='#e23a74', glow=None, border=None, bw=0, ring=None, rw=0, fill=True, shine=True):
    d = heart_d(cx, cy, s)
    o = (f'<defs><radialGradient id="hg{uid}" cx="38%" cy="28%" r="85%"><stop offset="0" stop-color="{c1}"/><stop offset=".55" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></radialGradient>'
         f'<clipPath id="hc{uid}"><path d="{d}"/></clipPath></defs>')
    if glow:
        o += f'<path d="{d}" fill="{glow}" opacity=".55" filter="url(#glow)" transform="translate({cx},{cy}) scale(1.06) translate({-cx},{-cy})"/>'
    if fill:
        o += f'<path d="{d}" fill="url(#hg{uid})"/>'
        o += f'<g clip-path="url(#hc{uid})"><path d="{d}" fill="none" stroke="{c3}" stroke-width="{s * .16}" opacity=".55" filter="url(#b8)"/></g>'
    if border:
        o += f'<path d="{d}" fill="none" stroke="{border}" stroke-width="{bw * 2}" clip-path="url(#hc{uid})"/>'
    if ring:
        o += f'<path d="{d}" fill="none" stroke="{ring}" stroke-width="{rw}" stroke-linejoin="round"/>'
    if shine and fill:
        hx, hy = cx - s * .47, cy - s * .43
        o += f'<ellipse cx="{hx}" cy="{hy}" rx="{s * .24}" ry="{s * .13}" transform="rotate(-36 {hx} {hy})" fill="#fff" opacity=".35" filter="url(#b4)"/>'
        o += f'<ellipse cx="{hx}" cy="{hy}" rx="{s * .15}" ry="{s * .075}" transform="rotate(-36 {hx} {hy})" fill="#fff" opacity=".8"/>'
        o += f'<circle cx="{hx + s * .2}" cy="{hy - s * .1}" r="{s * .03}" fill="#fff" opacity=".8"/>'
    return o


def sparkle(x, y, r, col='#fff', op=1):
    return (f'<path d="M{x} {y - r} Q{x + r * .18} {y - r * .18} {x + r} {y} Q{x + r * .18} {y + r * .18} {x} {y + r} '
            f'Q{x - r * .18} {y + r * .18} {x - r} {y} Q{x - r * .18} {y - r * .18} {x} {y - r}Z" fill="{col}" opacity="{op}"/>')


def coat(**k):
    c = dict(fur1='#ffbd6b', fur2='#f3882b', shade='#c85a14', stripe='#d0601c', line=None, lw=0, earIn1='#ffc6d3', earIn2='#ff97b0',
             muzzle='#fff6ea', iris1='#d9f77a', iris2='#5aa832', pupil='#1d1512', ring=None, nose='#ff7d9c', feat='#6a3a22',
             whisk='#ffffff', blush='#ff7f9b', hi='#fff')
    c.update(k)
    c['ring'] = c['ring'] or c['line'] or c['feat']
    return c


HEAD = ('M256 112 C364 112 426 168 430 244 C432 274 442 294 452 310 C436 310 430 318 438 332 C422 330 412 342 402 350 '
        'C362 388 306 400 256 400 C206 400 150 388 110 350 C100 342 90 330 74 332 C82 318 76 310 60 310 C70 294 80 274 82 244 C86 168 148 112 256 112Z')
EAR = 'M102 200 C96 146 106 90 130 56 C138 45 151 44 160 52 C188 78 212 104 228 128Z'
EARIN = 'M126 172 C125 132 133 100 146 80 C168 100 186 120 202 138Z'


def head(uid, c, x, y, sc, rot=0, eye=1.0, stripes=True, look=(0, 0), nhl=3, ear=1.0, sy=1.0):
    esc = ear
    L, lw = c['line'], c['lw']
    sk = f' stroke="{L}" stroke-width="{lw}" stroke-linejoin="round"' if lw else ''
    o = f'<g transform="translate({x},{y}) rotate({rot}) scale({sc},{sc * sy}) translate(-256,-256)">'
    o += (f'<defs><radialGradient id="f{uid}" cx="46%" cy="34%" r="68%"><stop offset="0" stop-color="{c["fur1"]}"/><stop offset="1" stop-color="{c["fur2"]}"/></radialGradient>'
          f'<linearGradient id="ei{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["earIn1"]}"/><stop offset="1" stop-color="{c["earIn2"]}"/></linearGradient>'
          f'<radialGradient id="e{uid}" cx="50%" cy="70%" r="70%"><stop offset="0" stop-color="{c["iris1"]}"/><stop offset="1" stop-color="{c["iris2"]}"/></radialGradient>'
          f'<clipPath id="hc{uid}"><path d="{HEAD}"/></clipPath></defs>')
    F = f'url(#f{uid})'
    # soft drop shadow under the head
    o += f'<path d="{HEAD}" fill="#000" opacity=".22" filter="url(#b12)" transform="translate(0 14)"/>'
    ear = f'<path d="{EAR}" fill="{F}"{sk}/><path d="{EARIN}" fill="url(#ei{uid})"/>'
    ear += f'<path d="M150 112 q8 -14 20 -18 M160 126 q10 -10 22 -12" stroke="{c["fur1"]}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".9"/>'
    ear = f'<g transform="translate(170,150) scale({esc}) translate(-170,-150)">{ear}</g>'
    o += ear + MIR.format(ear)
    o += f'<path d="{HEAD}" fill="{F}"{sk}/>'
    o += f'<g clip-path="url(#hc{uid})">'
    o += f'<ellipse cx="256" cy="440" rx="250" ry="120" fill="{c["shade"]}" opacity=".35" filter="url(#b12)"/>'
    o += f'<ellipse cx="216" cy="168" rx="120" ry="52" fill="#fff" opacity=".3" filter="url(#b12)"/>'
    if stripes and c['stripe']:
        s = c['stripe']
        st = (f'<path d="M226 116 Q218 140 230 160 Q232 138 240 116z" fill="{s}"/>'
              f'<path d="M82 236 Q108 236 126 248 Q104 254 84 252z" fill="{s}"/><path d="M84 266 Q104 266 118 274 Q100 280 86 278z" fill="{s}"/>')
        o += f'<path d="M256 114 Q248 142 256 168 Q264 142 256 114z" fill="{s}"/>' + st + MIR.format(st)
    o += '</g>'
    m = c['muzzle']
    o += f'<g filter="url(#b3)" opacity=".25"><ellipse cx="256" cy="344" rx="84" ry="44" fill="{c["shade"]}"/></g>'
    o += f'<ellipse cx="224" cy="322" rx="44" ry="32" fill="{m}"/><ellipse cx="288" cy="322" rx="44" ry="32" fill="{m}"/><ellipse cx="256" cy="352" rx="34" ry="20" fill="{m}"/>'
    if c['blush']:
        o += f'<g filter="url(#b8)" opacity=".6"><ellipse cx="136" cy="306" rx="30" ry="17" fill="{c["blush"]}"/><ellipse cx="376" cy="306" rx="30" ry="17" fill="{c["blush"]}"/></g>'
    for ex in (176, 336):
        ey = 244
        o += f'<g transform="translate({ex},{ey}) scale({eye}) translate({-ex},{-ey})">'
        o += f'<clipPath id="ec{uid}{ex}"><ellipse cx="{ex}" cy="{ey}" rx="54" ry="60"/></clipPath>'
        o += f'<ellipse cx="{ex}" cy="{ey}" rx="54" ry="60" fill="url(#e{uid})"/>'
        o += f'<g clip-path="url(#ec{uid}{ex})"><ellipse cx="{ex}" cy="{ey - 58}" rx="80" ry="40" fill="#000" opacity=".3" filter="url(#b6)"/>'
        lx, ly = look
        o += f'<ellipse cx="{ex + lx}" cy="{ey + 8 + ly}" rx="31" ry="45" fill="{c["pupil"]}"/>'
        o += f'<ellipse cx="{ex}" cy="{ey + 46}" rx="34" ry="12" fill="{c["iris1"]}" opacity=".7" filter="url(#b4)"/></g>'
        o += f'<ellipse cx="{ex}" cy="{ey}" rx="54" ry="60" fill="none" stroke="{c["ring"]}" stroke-width="{max(lw, 4.5)}"/>'
        hx, hy = ex + lx * .5, ey + ly * .5
        hl = [f'<circle cx="{hx + 20}" cy="{hy - 22}" r="{17 if nhl > 1 else 21}" fill="{c["hi"]}"/>', f'<circle cx="{hx - 18}" cy="{hy + 24}" r="8" fill="{c["hi"]}"/>', f'<circle cx="{hx + 28}" cy="{hy + 8}" r="4" fill="{c["hi"]}" opacity=".85"/>']
        o += ''.join(hl[:nhl]) + '</g>'
    fe = c['feat']
    o += f'<path d="M240 300 Q256 293 272 300 Q270 313 256 319 Q242 313 240 300Z" fill="{c["nose"]}"/><ellipse cx="250" cy="301" rx="6" ry="3" fill="#fff" opacity=".7"/>'
    o += f'<path d="M256 319 L256 329 M256 329 Q246 342 235 333 M256 329 Q266 342 277 333" stroke="{fe}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    if c['whisk']:
        w = f'<g stroke="{c["whisk"]}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".9"><path d="M182 316 Q126 304 62 306"/><path d="M182 328 Q124 326 66 336"/><path d="M186 340 Q132 346 80 364"/></g>'
        o += w + MIR.format(w)
    return o + '</g>'


def paws(uid, c, xs, y, r=32):
    L, lw = c['line'], c['lw']
    sk = f' stroke="{L}" stroke-width="{lw}"' if lw else ''
    o = ''
    for x in xs:
        d = f'M{x - r} {y} Q{x - r} {y - r * 1.2} {x} {y - r * 1.2} Q{x + r} {y - r * 1.2} {x + r} {y} Q{x} {y + r * .35} {x - r} {y}z'
        o += f'<path d="{d}" fill="#000" opacity=".2" filter="url(#b4)" transform="translate(0 6)"/>'
        o += f'<path d="{d}" fill="{c["fur1"]}"{sk}/>'
        o += f'<path d="M{x - r * .3} {y - r * .45} L{x - r * .3} {y - 2} M{x + r * .3} {y - r * .45} L{x + r * .3} {y - 2}" stroke="{c["shade"]}" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
    return o


def box(uid, top, b1='#e3a868', b2='#c27c40', inner='#6e3c1c', flap='#d69456', line=None, lw=0, tape='#f3d3a8'):
    sk = f' stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"' if lw else ''
    o = f'<defs><linearGradient id="bx{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></linearGradient></defs>'
    back = o + f'<path d="M78 {top - 34} L434 {top - 34} L452 {top} L60 {top}z" fill="{inner}"{sk}/>'
    front = (f'<path d="M60 {top} L-30 {top + 64} L-30 540 L40 540z" fill="{flap}"{sk}/>'
             f'<path d="M452 {top} L542 {top + 64} L542 540 L472 540z" fill="{flap}"{sk}/>'
             f'<path d="M50 {top} L462 {top} L476 540 L36 540z" fill="url(#bx{uid})"{sk}/>'
             f'<path d="M56 {top + 4} L456 {top + 4}" stroke="#fff" stroke-width="5" opacity=".35"/>'
             f'<rect x="226" y="{top + 2}" width="60" height="{540 - top}" fill="{tape}" opacity=".55"/>')
    return back, front


def box_scene(uid, c, top=388, hy=270, hs=0.68, eye=1.2, rot=0, **bk):
    back, front = box(uid, top, **bk)
    return back + head(uid, c, 256, hy, hs, rot, eye) + front + paws(uid, c, [190, 322], top + 14, 33)


def family(uid, a, b, k, sc=0.54, ky=372):
    def body(cx, cy, rx, ry, c, u):
        sk = f' stroke="{c["line"]}" stroke-width="{c["lw"]}"' if c['lw'] else f' stroke="{c["shade"]}" stroke-width="4" stroke-opacity=".6"'
        return (f'<defs><radialGradient id="bd{u}" cx="50%" cy="20%" r="80%"><stop offset="0" stop-color="{c["fur1"]}"/><stop offset="1" stop-color="{c["fur2"]}"/></radialGradient></defs>'
                f'<path d="M{cx - rx} 530 C{cx - rx} {cy - ry * .4} {cx - rx * .5} {cy - ry} {cx} {cy - ry} C{cx + rx * .5} {cy - ry} {cx + rx} {cy - ry * .4} {cx + rx} 530Z" fill="url(#bd{u})"{sk}/>')
    o = body(150, 430, 92, 120, a, uid + 'A') + body(362, 430, 92, 120, b, uid + 'B')
    o += head(uid + 'a', a, 150, 236, sc, -12) + head(uid + 'b', b, 362, 236, sc, 12)
    o += body(256, 500, 62, 70, k, uid + 'K') + head(uid + 'k', k, 256, ky, sc * .78, 0, eye=1.22)
    return o


FILT = ('<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>'
        '<filter id="b4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>'
        '<filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
        '<filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
        '<filter id="b12" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>')


def doc(bg1, bg2, body, vign=0.0, specks=None):
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024"><defs>{FILT}'
         f'<radialGradient id="bgg" cx="50%" cy="42%" r="78%"><stop offset="0" stop-color="{bg2}"/><stop offset="1" stop-color="{bg1}"/></radialGradient>'
         f'<radialGradient id="vg" cx="50%" cy="50%" r="72%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{vign}"/></radialGradient></defs>'
         f'<rect width="512" height="512" fill="url(#bgg)"/>')
    if specks:
        import random
        R = random.Random(7)
        for _ in range(40):
            o += f'<circle cx="{R.uniform(0, 512):.0f}" cy="{R.uniform(0, 512):.0f}" r="{R.uniform(.6, 2):.1f}" fill="{specks}" opacity="{R.uniform(.2, .7):.2f}"/>'
    o += body
    if vign:
        o += '<rect width="512" height="512" fill="url(#vg)"/>'
    return o + '</svg>'


SPK = lambda col='#fff': sparkle(70, 120, 16, col) + sparkle(448, 90, 11, col, .9) + sparkle(452, 300, 14, col) + sparkle(56, 330, 9, col, .8) + sparkle(400, 40, 7, col, .7)

# coats
ORANGE = coat()
GREY = coat(fur1='#d6d9e2', fur2='#a3a8b8', shade='#6c7186', stripe='#868ba0', iris1='#ffe98a', iris2='#e2a21e', feat='#3e3a48')
CREAM = coat(fur1='#fff8ea', fur2='#f1d6ad', shade='#c69a66', stripe='#e6bd86', iris1='#c4ecff', iris2='#3f8fd0', feat='#6a4a32')
WHITE = coat(fur1='#ffffff', fur2='#e6e3ee', shade='#a9a3bf', stripe=None, iris1='#c4ecff', iris2='#3f8fd0', feat='#4a3a4e', muzzle='#ffffff', blush='#ff8fb0')
WHITE_G = dict(WHITE, iris1='#e4fca0', iris2='#6cb43a')
WHITE_Y = dict(WHITE, iris1='#fff1a0', iris2='#e9a92a')
INK = '#151015'
oA, gA, cA, wA = (dict(x, line=INK, lw=7, ring=INK, pupil=INK) for x in (ORANGE, GREY, CREAM, WHITE))
PLUM = '#7a3558'
wB = dict(WHITE, feat=PLUM, ring='#d9b3c8', pupil='#4c2140', iris1='#d4f3ff', iris2='#78bde6', whisk='#f0d3e2')
gB = dict(GREY, fur1='#f6f5f9', fur2='#d8d6e2', shade='#a29cb8', stripe='#c9c5d6', feat=PLUM, ring='#d3c2da', pupil='#4c2140', iris1='#fff3b0', iris2='#efbf48', muzzle='#ffffff')
kB = dict(CREAM, fur1='#ffffff', fur2='#f7ebe2', shade='#d6b3a6', stripe='#f0d6c4', feat=PLUM, ring='#e8c6d2', pupil='#4c2140', iris1='#dcf8c6', iris2='#8cd068', muzzle='#ffffff')
BLACK = coat(fur1='#47424f', fur2='#1d1a22', shade='#000', stripe=None, muzzle='#3a3542', iris1='#f2ff9a', iris2='#97c23a', feat='#9a93a4', ring='#000', pupil='#050405', nose='#6a5a6a', earIn1='#7a6672', earIn2='#4d424e', blush=None)

V = {}
# --- new: black background, pink heart, white cat
V['pK1'] = ('Black + pink heart: kitten in box', doc('#050406', '#241a26', heart('k1', 256, 232, 250, glow='#ff4f8c') + SPK() + box_scene('k1', WHITE, b1='#f4ece6', b2='#cfc4bf', inner='#3a2f3a', flap='#e3d8d2', tape='#ffffff'), .5))
V['pK2'] = ('Black + pink heart: close-up, cropped heart', doc('#050406', '#241a26', heart('k2', 256, 262, 330, glow='#ff4f8c') + sparkle(60, 70, 14) + sparkle(456, 460, 12) + head('k2', WHITE_G, 256, 292, 0.98, 0, 1.15) + paws('k2', WHITE_G, [178, 334], 512, 44), .5))
V['pK3'] = ('Black + pink heart: white family', doc('#050406', '#241a26', heart('k3', 256, 240, 255, glow='#ff4f8c') + SPK() + family('k3', WHITE_Y, WHITE, WHITE_G), .5))
V['pK4'] = ('Black + pink heart: tilted kitten, small heart', doc('#050406', '#1d1620', heart('k4', 256, 210, 200, glow='#ff4f8c') + SPK() + box_scene('k4', WHITE, top=380, hy=262, hs=0.74, rot=-9, eye=1.25, b1='#f4ece6', b2='#cfc4bf', inner='#3a2f3a', flap='#e3d8d2', tape='#ffffff'), .5))
# --- polished earlier directions
V['pA1'] = ('Polished A: black border, kitten', doc('#ffe9b8', '#fffaf0', heart('a1', 256, 232, 250, border=INK, bw=15) + SPK('#ffb13d') + box_scene('a1', oA, line=INK, lw=7)))
V['pA2'] = ('Polished A: black border, family', doc('#7fcaff', '#e0f4ff', heart('a2', 256, 240, 255, border=INK, bw=15) + SPK() + family('a2', gA, oA, wA)))
V['pB1'] = ('Polished B: light kitten on orange', doc('#ff6f37', '#ffb27a', heart('b1', 256, 232, 250, c1='#ffc2d6', c2='#ff8fb5', c3='#ff5d8f') + SPK() + box_scene('b1', wB, b1='#fff4ec', b2='#ffd9c6', inner='#e9a19c', flap='#ffe6d8', tape='#ffffff')))
V['pB2'] = ('Polished B: light family on magenta', doc('#b81f72', '#f2559f', heart('b2', 256, 240, 255, c1='#ffd0e0', c2='#ff9ec0', c3='#ff6d9c') + SPK() + family('b2', gB, wB, kB)))
V['pC1'] = ('Polished C: black kitten on white', doc('#ecebe7', '#ffffff', heart('c1', 256, 232, 250, c1='#ffffff', c2='#f0eeea', c3='#d8d5cf', shine=False) + SPK('#c9c6c0') + box_scene('c1', BLACK, b1='#ffffff', b2='#e6e3de', inner='#b9b5ae', flap='#f3f1ed', tape='#ffffff', line='#1a1a1a', lw=5)))

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
