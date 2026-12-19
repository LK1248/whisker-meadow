"""Heart thumbnails (no text): a big pink heart (the newborn-kitten heart from the game:
heartPath shape, #ff5d8f, white shine) behind either a cat family or a kitten in a box.
Styles: A = thick black inner border, B = no black (light cats on pink/magenta/orange),
C = black and white. Writes docs/thumbs3d/h*.svg; rasterize in the browser."""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'thumbs3d')
PINK = '#ff5d8f'


def heart_d(cx, cy, s):
    return (f'M{cx},{cy + s * .9} C{cx - s * 1.6},{cy - s * .1} {cx - s * .7},{cy - s * 1.3} {cx},{cy - s * .45} '
            f'C{cx + s * .7},{cy - s * 1.3} {cx + s * 1.6},{cy - s * .1} {cx},{cy + s * .9}Z')


def heart(uid, cx, cy, s, fill=PINK, fill2=None, border=None, bw=0, ring=None, rw=0, shine=True):
    d = heart_d(cx, cy, s)
    out = ''
    if fill2:
        out += f'<defs><radialGradient id="hg{uid}" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="{fill2}"/><stop offset="1" stop-color="{fill}"/></radialGradient></defs>'
        fill = f'url(#hg{uid})'
    if fill:
        out += f'<path d="{d}" fill="{fill}"/>'
    if border:  # stroke clipped to the heart, so only the inner half shows
        out += f'<clipPath id="hc{uid}"><path d="{d}"/></clipPath><path d="{d}" fill="none" stroke="{border}" stroke-width="{bw * 2}" clip-path="url(#hc{uid})"/>'
    if ring:
        out += f'<path d="{d}" fill="none" stroke="{ring}" stroke-width="{rw}" stroke-linejoin="round"/>'
    if shine:
        out += f'<ellipse cx="{cx - s * .45}" cy="{cy - s * .42}" rx="{s * .2}" ry="{s * .12}" transform="rotate(-34 {cx - s * .45} {cy - s * .42})" fill="#fff" opacity=".55"/>'
    return out


def coat(**k):
    c = dict(fur1='#ffb055', fur2='#f08024', stripe='#c9561a', line='#5a2f16', lw=5, earIn='#ffaabd',
             muzzle='#fff1df', iris1='#c8f26a', iris2='#4f9a2e', pupil='#1e1410', hl='#fff', nose='#ff7f9e',
             feat=None, whisk='#fff', blush='#ff8a9a', ring=None)
    c.update(k)
    if c['feat'] is None:
        c['feat'] = c['line']
    if c['ring'] is None:
        c['ring'] = c['line']
    return c


ORANGE = coat()
GREY = coat(fur1='#c9ccd6', fur2='#9a9fae', stripe='#727889', iris1='#ffe27a', iris2='#e0a020', earIn='#f5b3c4')
CREAM = coat(fur1='#fff3dc', fur2='#f3d7ae', stripe='#e0b47c', iris1='#a9e4ff', iris2='#3f8fd0')


def head(uid, c, x, y, sc, rot=0, eye=1.0, stripes=True):
    L, lw = c['line'], c['lw']
    sk = f'stroke="{L}" stroke-width="{lw}" stroke-linejoin="round"' if lw else ''
    eyelw = lw if lw else 4
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({sc}) translate(-256,-256)">'
    g += (f'<defs><radialGradient id="f{uid}" cx="48%" cy="36%" r="64%"><stop offset="0" stop-color="{c["fur1"]}"/><stop offset="1" stop-color="{c["fur2"]}"/></radialGradient>'
          f'<radialGradient id="e{uid}" cx="50%" cy="62%" r="60%"><stop offset="0" stop-color="{c["iris1"]}"/><stop offset="1" stop-color="{c["iris2"]}"/></radialGradient></defs>')
    F = f'url(#f{uid})'
    g += f'<path d="M112 178 L128 52 Q140 40 152 50 L224 128z" fill="{c["fur2"]}" {sk}/><path d="M138 152 L145 82 L196 128z" fill="{c["earIn"]}"/>'
    g += f'<path d="M400 178 L384 52 Q372 40 360 50 L288 128z" fill="{c["fur2"]}" {sk}/><path d="M374 152 L367 82 L316 128z" fill="{c["earIn"]}"/>'
    g += f'<path d="M82 282 l-22 6 l18 12 l-16 14 l26 0" fill="{c["fur2"]}" {sk}/><path d="M430 282 l22 6 l-18 12 l16 14 l-26 0" fill="{c["fur2"]}" {sk}/>'
    g += f'<path d="M256 108 C372 108 432 170 436 250 C440 312 410 352 380 368 C340 392 300 398 256 398 C212 398 172 392 132 368 C102 352 72 312 76 250 C80 170 140 108 256 108z" fill="{F}" {sk}/>'
    if stripes and c['stripe']:
        s = c['stripe']
        g += (f'<path d="M256 112 Q250 140 256 162 Q262 140 256 112z" fill="{s}"/><path d="M222 116 Q214 138 226 156 Q228 136 236 114z" fill="{s}"/>'
              f'<path d="M290 116 Q298 138 286 156 Q284 136 276 114z" fill="{s}"/><path d="M88 236 Q110 240 124 252 Q106 254 92 252z" fill="{s}"/>'
              f'<path d="M424 236 Q402 240 388 252 Q406 254 420 252z" fill="{s}"/>')
    m = c['muzzle']
    g += f'<ellipse cx="226" cy="318" rx="46" ry="34" fill="{m}"/><ellipse cx="286" cy="318" rx="46" ry="34" fill="{m}"/><ellipse cx="256" cy="352" rx="40" ry="24" fill="{m}"/>'
    if c['blush']:
        g += f'<ellipse cx="150" cy="300" rx="28" ry="15" fill="{c["blush"]}" opacity=".45"/><ellipse cx="362" cy="300" rx="28" ry="15" fill="{c["blush"]}" opacity=".45"/>'
    for ex, sgn in ((182, 1), (330, -1)):
        g += f'<g transform="translate({ex},232) scale({eye}) translate({-ex},-232)">'
        g += f'<ellipse cx="{ex}" cy="232" rx="52" ry="58" fill="url(#e{uid})" stroke="{c["ring"]}" stroke-width="{eyelw}"/>'
        g += f'<ellipse cx="{ex + 2 * sgn}" cy="240" rx="27" ry="40" fill="{c["pupil"]}"/>'
        g += f'<circle cx="{ex + 18}" cy="212" r="15" fill="{c["hl"]}"/><circle cx="{ex - 12}" cy="262" r="7" fill="{c["hl"]}"/></g>'
    fe = c['feat']
    g += f'<path d="M240 296 Q256 290 272 296 Q266 310 256 314 Q246 310 240 296z" fill="{c["nose"]}" stroke="{fe}" stroke-width="3.5" stroke-linejoin="round"/>'
    g += f'<path d="M256 314 L256 326 M256 326 Q244 340 230 330 M256 326 Q268 340 282 330" stroke="{fe}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    if c['whisk']:
        g += (f'<g stroke="{c["whisk"]}" stroke-width="3.5" stroke-linecap="round" fill="none"><path d="M184 322 Q130 312 70 318"/><path d="M186 336 Q130 336 78 350"/>'
              f'<path d="M328 322 Q382 312 442 318"/><path d="M326 336 Q382 336 434 350"/></g>')
    return g + '</g>'


def paws(c, xs, y, r=34):
    L, lw = c['line'], c['lw']
    sk = f'stroke="{L}" stroke-width="{lw}"' if lw else ''
    out = ''
    for x in xs:
        out += f'<path d="M{x - r} {y} Q{x - r} {y - r * 1.15} {x} {y - r * 1.15} Q{x + r} {y - r * 1.15} {x + r} {y} Q{x} {y + r * .4} {x - r} {y}z" fill="{c["fur1"]}" {sk}/>'
        out += f'<path d="M{x - r * .33} {y - r * .5} L{x - r * .33} {y} M{x + r * .33} {y - r * .5} L{x + r * .33} {y}" stroke="{c["feat"]}" stroke-width="3.5" stroke-linecap="round"/>'
    return out


def box_scene(uid, c, box, inner, bline, blw, eye=1.25, hy=272, hs=0.66, boxTop=382):
    sk = f'stroke="{bline}" stroke-width="{blw}" stroke-linejoin="round"' if blw else ''
    s = f'<path d="M70 {boxTop - 40} L442 {boxTop - 40} L462 {boxTop} L50 {boxTop}z" fill="{inner}" {sk}/>'
    s += head(uid, c, 256, hy, hs, 0, eye)
    s += f'<path d="M40 {boxTop} L472 {boxTop} L486 530 L26 530z" fill="{box}" {sk}/>'
    s += f'<path d="M40 {boxTop} L-20 {boxTop + 70} L26 530z" fill="{box}" {sk} opacity=".92"/>'
    s += f'<path d="M472 {boxTop} L532 {boxTop + 70} L486 530z" fill="{box}" {sk} opacity=".92"/>'
    s += paws(c, [196, 316], boxTop + 12, 32)
    return s


def family(uid, a, b, k):
    return (head(uid + 'a', a, 150, 200, 0.6, -12) + head(uid + 'b', b, 362, 200, 0.6, 12)
            + head(uid + 'k', k, 256, 338, 0.5, 0, eye=1.28))


def doc(bg, body, bg2=None):
    defs = ''
    fill = bg
    if bg2:
        defs = f'<defs><radialGradient id="bgg" cx="50%" cy="40%" r="80%"><stop offset="0" stop-color="{bg2}"/><stop offset="1" stop-color="{bg}"/></radialGradient></defs>'
        fill = 'url(#bgg)'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024">{defs}<rect width="512" height="512" fill="{fill}"/>{body}</svg>'


INK = '#141014'
# ---- A: thick black inner border on the heart, cats outlined in black
oA = coat(line=INK, lw=7, feat=INK, pupil=INK)
gA = coat(fur1='#c9ccd6', fur2='#9a9fae', stripe='#727889', iris1='#ffe27a', iris2='#e0a020', earIn='#f5b3c4', line=INK, lw=7, pupil=INK)
cA = coat(fur1='#fff3dc', fur2='#f3d7ae', stripe='#e0b47c', iris1='#a9e4ff', iris2='#3f8fd0', line=INK, lw=7, pupil=INK)
wA = coat(fur1='#ffffff', fur2='#e9e6ef', stripe=None, iris1='#a9e4ff', iris2='#3f8fd0', line=INK, lw=7, pupil=INK, blush='#ff8aa8')

# ---- B: no black. light cats, soft plum features, on pink/magenta/orange
PLUM = '#7a3558'
wB = coat(fur1='#ffffff', fur2='#f1edf3', stripe=None, line=PLUM, lw=0, feat=PLUM, ring='#e6c3d6', pupil='#5a2a48', iris1='#c9f0ff', iris2='#7cc0e8', muzzle='#ffffff', earIn='#ffc2d4', whisk='#f3d6e4', blush='#ff9ab8')
gB = coat(fur1='#f4f3f7', fur2='#d9d7e2', stripe='#c4c0d2', line=PLUM, lw=0, feat=PLUM, ring='#d7c4dc', pupil='#5a2a48', iris1='#fff1a8', iris2='#f0c04a', muzzle='#ffffff', earIn='#ffc2d4', whisk='#ffffff', blush='#ff9ab8')
kB = coat(fur1='#ffffff', fur2='#f6eee9', stripe='#f2d9c8', line=PLUM, lw=0, feat=PLUM, ring='#ecc9d4', pupil='#5a2a48', iris1='#d8f7c0', iris2='#8fd06a', muzzle='#ffffff', earIn='#ffb6cc', whisk='#f3d6e4', blush='#ff9ab8')

# ---- C: black and white
wC = coat(fur1='#ffffff', fur2='#e8e8ec', stripe=None, line='#ffffff', lw=0, feat='#2a2a2e', ring='#2a2a2e', pupil='#111', iris1='#d8dbe0', iris2='#9aa0aa', muzzle='#ffffff', earIn='#d9d9de', nose='#ff8fae', whisk='#bfc2c8', blush=None)
wCc = dict(wC, iris1='#bfe9ff', iris2='#4f9ad8', earIn='#ffc6d6')
gC = dict(wC, fur1='#d4d5da', fur2='#b0b2b9', muzzle='#eeeef1', earIn='#c7c7cd', nose='#9a9aa2')
bC = coat(fur1='#3a3640', fur2='#1c1a20', stripe=None, line='#000', lw=0, feat='#8d8794', ring='#000', pupil='#000', iris1='#f4ff9a', iris2='#9cc63a', muzzle='#2e2b33', earIn='#6b5f6b', nose='#4a444f', whisk='#ffffff', blush=None)
bCg = dict(bC, iris1='#e8e8ea', iris2='#9a9aa0', nose='#5a5560', earIn='#55505a')
bCk = dict(bCg, fur1='#4a4650', fur2='#2a2730')

V = {}
# A1-A4
V['hA1'] = ('A: black border, box kitten', doc('#fff1cc', heart('1', 256, 228, 250, border=INK, bw=16) + box_scene('a1', oA, '#d9955a', '#6b3a1e', INK, 7), '#fffaf0'))
V['hA2'] = ('A: black border, family', doc('#8fd3ff', heart('2', 256, 250, 245, border=INK, bw=16) + family('a2', gA, oA, cA), '#d6f0ff'))
V['hA3'] = ('A: black border, cropped, box kitten', doc('#9ff0cf', heart('3', 256, 250, 330, border=INK, bw=20) + box_scene('a3', wA, '#f2b37a', '#7a4426', INK, 7, eye=1.3, hs=0.74, hy=262), '#e2fff2'))
V['hA4'] = ('A: black border, cropped, family', doc('#ffd84a', heart('4', 256, 255, 330, border=INK, bw=20) + family('a4', oA, gA, wA), '#fff2b0'))
# B1-B4
V['hB1'] = ('B: light on orange, box kitten', doc('#ff7a3d', heart('5', 256, 228, 250, fill=PINK, fill2='#ff9ab9') + box_scene('b1', wB, '#ffe3d3', '#e9a9a8', None, 0), '#ffb36b'))
V['hB2'] = ('B: light on magenta, family', doc('#c92a7d', heart('6', 256, 250, 245, fill='#ff7aa6', fill2='#ffb3cc') + family('b2', gB, wB, kB), '#ef4f9c'))
V['hB3'] = ('B: light on pink, cropped, box kitten', doc('#ffa9c6', heart('7', 256, 250, 330, fill=PINK, fill2='#ff86ad') + box_scene('b3', gB, '#fff4ee', '#f4b6c8', None, 0, eye=1.3, hs=0.74, hy=262), '#ffd3e2'))
V['hB4'] = ('B: light on orange-magenta, cropped, family', doc('#e8417f', heart('8', 256, 255, 330, fill='#ff9a5c', fill2='#ffc08f') + family('b4', wB, gB, kB), '#ff8a4c'))
# C1-C4
V['hC1'] = ('C: white kitten on black, heart ring', doc('#0d0c10', heart('9', 256, 226, 245, fill=None, ring='#ffffff', rw=18, shine=False) + box_scene('c1', wCc, '#f2f2f4', '#3a3a40', None, 0), '#1e1c24'))
V['hC2'] = ('C: white family on black', doc('#0d0c10', heart('10', 256, 250, 250, fill='#2b2a31', shine=False) + family('c2', gC, wC, wC), '#1a1920'))
V['hC3'] = ('C: black kitten on white', doc('#f7f6f3', heart('11', 256, 228, 250, fill='#e9e7e2', shine=False) + box_scene('c3', bC, '#ffffff', '#cfccc6', '#111', 6), '#ffffff'))
V['hC4'] = ('C: black family on white, heart ring', doc('#fbfaf8', heart('12', 256, 250, 250, fill=None, ring='#111', rw=20, shine=False) + family('c4', bCg, bCg, bCk), '#ffffff'))

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
    print({k: v[0] for k, v in V.items()})
