# Lays each beat's line onto its own frames (exact to the frame): fades in over 9 frames, holds, fades out over 9.
#   python3 tools/trailer/bake_words.py ALLDIR WORDSDIR id:from:to ...
import sys, os
from PIL import Image
A, W = sys.argv[1], sys.argv[2]
for spec in sys.argv[3:]:
    wid, a, b = spec.split(':'); a, b = int(a), int(b); png = Image.open(f'{W}/{wid}.png').convert('RGBA'); box = png.getbbox(); crop = png.crop(box)
    for n in range(a, b + 1):
        k = min(1.0, (n - a + 1) / 9, (b - n + 1) / 9); p = f'{A}/a{n:05d}.jpg'
        if not os.path.exists(p): continue   # a patch folder holds only the changed shots' frames (cut3.sh)
        im = Image.open(p).convert('RGB')
        ov = crop.copy(); ov.putalpha(ov.getchannel('A').point(lambda v: int(v * k))); im.paste(ov, box[:2], ov)
        if os.path.islink(p): os.unlink(p)
        im.save(p, quality=95, subsampling=0)
print('words baked')
