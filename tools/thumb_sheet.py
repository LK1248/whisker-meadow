"""Contact sheet: python tools/thumb_sheet.py out.jpg cols name1 name2 ... (from docs/thumbs3d/*.png)"""
import sys, os
from PIL import Image, ImageDraw
out, cols, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
T, G = 300, 10
rows = (len(names) + cols - 1) // cols
s = Image.new('RGB', (cols * (T + G) - G, rows * (T + G + 22) - G), 'white')
d = ImageDraw.Draw(s)
for i, n in enumerate(names):
    im = Image.open(os.path.join('docs', 'thumbs3d', n + '.png')).convert('RGB').resize((T, T), Image.LANCZOS)
    x, y = (i % cols) * (T + G), (i // cols) * (T + G + 22)
    s.paste(im, (x, y + 22))
    d.text((x + 4, y + 5), n, fill='black')
s.save(out, quality=85)
