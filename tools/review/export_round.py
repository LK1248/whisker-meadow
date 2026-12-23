# turn the posted postcards (tools/sim/out/th_rv2_*.json) into the review page's cards and a contact sheet
import json, glob, base64, sys
from PIL import Image, ImageDraw
pre = sys.argv[1] if len(sys.argv) > 1 else 'rv2'
out = []; ims = []
for p in sorted(glob.glob(f'tools/sim/out/th_{pre}_*.json')):
    j = json.load(open(p)); parts = p.replace('\\', '/').split('/')[-1][:-5].split('_', 3); num = int(parts[2]) + 1; name = parts[3]
    fn = f'tools/review/cards/{num:02d}_{name}.jpg'; open(fn, 'wb').write(base64.b64decode(j['png'].split(',', 1)[1]))
    out.append({'n': num, 'scene': name, 'line': j.get('line', ''), 'img': f'cards/{num:02d}_{name}.jpg'}); ims.append((num, name, fn))
json.dump(out, open('tools/review/cards.json', 'w'), indent=1)
W, H = 320, 240; cols = 5; rows = (len(ims) + cols - 1) // cols; sh = Image.new('RGB', (cols * W, rows * (H + 18)), 'white'); d = ImageDraw.Draw(sh)
for i, (n, nm, fn) in enumerate(ims):
    x, y = (i % cols) * W, (i // cols) * (H + 18); sh.paste(Image.open(fn).resize((W, H)), (x, y + 18)); d.text((x + 4, y + 3), f'{n}. {nm}', fill='black')
sh.save('temp/family_photos_round2.jpg', quality=85); print(len(out), sh.size)
