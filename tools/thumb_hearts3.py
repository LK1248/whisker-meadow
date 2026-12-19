"""Round 3: between pK1 and pK2 — cropped pink heart on black, a larger head, cardboard box
in view. White and ginger kittens, two compositions each. Writes docs/thumbs3d/m*.svg."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from thumb_hearts2 import heart, sparkle, head, paws, box, doc, coat, WHITE, ORANGE, OUT

CARD = dict(b1='#e6ab6c', b2='#b8733a', inner='#4a2814', flap='#d18f52', tape='#f2d2a4')
CARD_LT = dict(b1='#f0bf86', b2='#c98647', inner='#4a2814', flap='#dfa266', tape='#f7ddb6')
GINGER = dict(ORANGE, fur1='#ffc176', fur2='#f0862a', iris1='#e0fa86', iris2='#4f9e2c')


def scene(uid, c, hs, hy, top, rot=0, eye=1.18, hcy=250, hsz=320, pawx=(196, 316), card=CARD, sp=True):
    back, front = box(uid, top, **card)
    o = heart(uid, 256, hcy, hsz, glow='#ff4f8c')
    if sp:
        o += sparkle(54, 64, 13) + sparkle(462, 70, 10, '#fff', .9) + sparkle(470, 250, 8, '#fff', .8)
    o += back + head(uid, c, 256, hy, hs, rot, eye) + front + paws(uid, c, list(pawx), top + 14, 36)
    return doc('#050406', '#241a26', o, .5)


V = {
    'mW1': ('Mid: white, straight', scene('w1', WHITE, 0.84, 278, 412)),
    'mW2': ('Mid: white, head tilt, lower box', scene('w2', WHITE, 0.8, 268, 420, rot=-8, hcy=240, pawx=(190, 314))),
    'mG1': ('Mid: ginger, straight', scene('g1', GINGER, 0.84, 278, 412, card=CARD_LT)),
    'mG2': ('Mid: ginger, head tilt, lower box', scene('g2', GINGER, 0.8, 268, 420, rot=-8, hcy=240, pawx=(190, 314), card=CARD_LT)),
}

if __name__ == '__main__':
    for k, (label, svg) in V.items():
        with open(os.path.join(OUT, k + '.svg'), 'w', encoding='utf-8') as f:
            f.write(svg)
    print(' '.join(V))
