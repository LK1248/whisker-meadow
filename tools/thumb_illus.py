"""Write 2D illustrated thumbnail SVGs (big cat head peeking from a box, no text).
Rasterize in the browser; see docs/thumbs3d/grid.html."""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'docs', 'thumbs3d')

BGS = {
    'iDusk': ('#2c2560', '#6b56b8', '#9c82e0', True),   # night lavender, stars
    'iPeach': ('#ffb98f', '#ffd6b8', '#fff0e2', False),  # warm peach glow
    'iPink': ('#f77fae', '#ffb3cf', '#ffe3ee', False),
}

LINE = '#5a2f16'


def svg(top, mid, glow, stars):
    st = ''
    if stars:
        pts = [(60, 70, 3), (130, 40, 2), (440, 60, 3), (470, 140, 2), (380, 30, 2), (40, 170, 2), (90, 120, 1.5), (420, 100, 1.5)]
        st = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6d8" opacity="0.9"/>' for x, y, r in pts)
        st += '<path d="M455 205 l5 -14 l5 14 l14 5 l-14 5 l-5 14 l-5 -14 l-14 -5z" fill="#ffe9a8"/>'
        st += '<path d="M58 235 l3 -9 l3 9 l9 3 l-9 3 l-3 9 l-3 -9 l-9 -3z" fill="#ffe9a8"/>'
    # knit pattern: rows of small chevrons
    knit = ''
    for row in range(6):
        y = 432 + row * 14
        for i in range(-1, 28):
            x = i * 20 + (10 if row % 2 else 0)
            knit += f'<path d="M{x} {y} l10 8 l10 -8" stroke="#e86f9b" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="1024" height="1024">
<defs>
 <radialGradient id="bg" cx="50%" cy="42%" r="75%"><stop offset="0" stop-color="{glow}"/><stop offset="0.45" stop-color="{mid}"/><stop offset="1" stop-color="{top}"/></radialGradient>
 <radialGradient id="fur" cx="48%" cy="38%" r="62%"><stop offset="0" stop-color="#ffb055"/><stop offset="0.7" stop-color="#f6892c"/><stop offset="1" stop-color="#e06d1c"/></radialGradient>
 <radialGradient id="eye" cx="50%" cy="62%" r="60%"><stop offset="0" stop-color="#c8f26a"/><stop offset="0.65" stop-color="#7cc43a"/><stop offset="1" stop-color="#3f8a2a"/></radialGradient>
 <linearGradient id="box" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a52"/><stop offset="1" stop-color="#a86a3a"/></linearGradient>
 <linearGradient id="blk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb7cf"/><stop offset="1" stop-color="#f794b6"/></linearGradient>
 <clipPath id="blkclip"><path d="M-10 420 Q120 395 256 412 Q390 398 522 418 L522 522 L-10 522z"/></clipPath>
</defs>
<rect width="512" height="512" fill="url(#bg)"/>
{st}
<!-- box back flaps -->
<path d="M30 300 L70 205 L215 222 L200 310z" fill="#b97b45" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>
<path d="M482 300 L448 200 L300 220 L312 310z" fill="#c4874f" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>
<rect x="20" y="300" width="472" height="40" rx="6" fill="#8e5730"/>
<!-- ears -->
<path d="M112 178 L128 52 Q140 40 152 50 L224 128z" fill="#f6892c" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
<path d="M138 152 L145 82 L196 128z" fill="#ffaabd"/>
<path d="M400 178 L384 52 Q372 40 360 50 L288 128z" fill="#f6892c" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>
<path d="M374 152 L367 82 L316 128z" fill="#ffaabd"/>
<!-- head -->
<path d="M256 108 C372 108 432 170 436 250 C440 312 410 352 380 368 C340 392 300 398 256 398 C212 398 172 392 132 368 C102 352 72 312 76 250 C80 170 140 108 256 108z" fill="url(#fur)" stroke="{LINE}" stroke-width="5"/>
<!-- cheek tufts -->
<path d="M82 282 l-22 6 l18 12 l-16 14 l26 0" fill="#f6892c" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>
<path d="M430 282 l22 6 l-18 12 l16 14 l-26 0" fill="#f6892c" stroke="{LINE}" stroke-width="4" stroke-linejoin="round"/>
<!-- stripes -->
<path d="M256 112 Q250 140 256 162 Q262 140 256 112z" fill="#c9561a"/>
<path d="M222 116 Q214 138 226 156 Q228 136 236 114z" fill="#c9561a"/>
<path d="M290 116 Q298 138 286 156 Q284 136 276 114z" fill="#c9561a"/>
<path d="M88 236 Q110 240 124 252 Q106 254 92 252z" fill="#c9561a"/>
<path d="M424 236 Q402 240 388 252 Q406 254 420 252z" fill="#c9561a"/>
<!-- muzzle -->
<ellipse cx="226" cy="318" rx="46" ry="34" fill="#fff1df"/>
<ellipse cx="286" cy="318" rx="46" ry="34" fill="#fff1df"/>
<ellipse cx="256" cy="352" rx="40" ry="24" fill="#fff1df"/>
<!-- blush -->
<ellipse cx="150" cy="300" rx="28" ry="15" fill="#ff8a9a" opacity="0.45"/>
<ellipse cx="362" cy="300" rx="28" ry="15" fill="#ff8a9a" opacity="0.45"/>
<!-- eyes -->
<g stroke="{LINE}" stroke-width="5">
 <ellipse cx="182" cy="232" rx="52" ry="58" fill="url(#eye)"/>
 <ellipse cx="330" cy="232" rx="52" ry="58" fill="url(#eye)"/>
</g>
<ellipse cx="184" cy="240" rx="27" ry="40" fill="#1e1410"/>
<ellipse cx="328" cy="240" rx="27" ry="40" fill="#1e1410"/>
<circle cx="200" cy="212" r="15" fill="#fff"/><circle cx="170" cy="262" r="7" fill="#fff"/>
<circle cx="346" cy="212" r="15" fill="#fff"/><circle cx="316" cy="262" r="7" fill="#fff"/>
<!-- nose and mouth -->
<path d="M240 296 Q256 290 272 296 Q266 310 256 314 Q246 310 240 296z" fill="#ff7f9e" stroke="{LINE}" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M256 314 L256 326 M256 326 Q244 340 230 330 M256 326 Q268 340 282 330" stroke="{LINE}" stroke-width="4" fill="none" stroke-linecap="round"/>
<!-- whiskers -->
<g stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity="0.95">
 <path d="M184 322 Q130 312 70 318"/><path d="M186 336 Q130 336 78 350"/>
 <path d="M328 322 Q382 312 442 318"/><path d="M326 336 Q382 336 434 350"/>
</g>
<!-- box front + blanket -->
<path d="M0 392 L512 392 L512 512 L0 512z" fill="url(#box)"/>
<path d="M0 392 L512 392" stroke="{LINE}" stroke-width="5"/>
<g clip-path="url(#blkclip)">
 <rect x="-10" y="390" width="532" height="140" fill="url(#blk)"/>
 {knit}
</g>
<path d="M-10 420 Q120 395 256 412 Q390 398 522 418" stroke="{LINE}" stroke-width="5" fill="none"/>
<!-- paws -->
<g stroke="{LINE}" stroke-width="5" stroke-linejoin="round">
 <path d="M150 420 Q148 382 190 380 Q232 382 230 420 Q190 434 150 420z" fill="#ffa24a"/>
 <path d="M282 420 Q280 382 322 380 Q364 382 362 420 Q322 434 282 420z" fill="#ffa24a"/>
</g>
<g stroke="{LINE}" stroke-width="3.5" stroke-linecap="round">
 <path d="M177 404 L177 420 M203 404 L203 420 M309 404 L309 420 M335 404 L335 420"/>
</g>
</svg>'''


for name, (top, mid, glow, stars) in BGS.items():
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg(top, mid, glow, stars))
    print('wrote', name)
