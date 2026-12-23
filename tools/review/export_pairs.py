# turn the posted pair photos (tools/sim/out/pr1.json) into the review page's pictures and a contact sheet
import json, base64
from PIL import Image, ImageDraw
D = json.load(open('tools/sim/out/pr1.json', encoding='utf-8')); CH = json.load(open('tools/review/pairs_changed.json', encoding='utf-8')); out = []; W, H = 320, 240
sh = Image.new('RGB', (3 * W, 4 * (H + 18)), 'white'); d = ImageDraw.Draw(sh)
for i, j in enumerate(D):
    fn = f"tools/review/cards/pair_{i+1:02d}_{j['scene']}.jpg"; open(fn, 'wb').write(base64.b64decode(j['img'].split(',', 1)[1]))
    out.append({'n': i + 1, 'scene': j['scene'], 'line': j['line'], 'changed': CH.get(j['scene'], ''), 'img': fn.replace('tools/review/', '')}); x, y = (i % 3) * W, (i // 3) * (H + 18)
    sh.paste(Image.open(fn).resize((W, H)), (x, y + 18)); d.text((x + 4, y + 3), f"{i+1}. {j['scene']}", fill='black')
json.dump(out, open('tools/review/pairs.json', 'w', encoding='utf-8'), indent=1); sh.save('temp/pair_photos_round2.jpg', quality=90); print(len(out), sh.size)
