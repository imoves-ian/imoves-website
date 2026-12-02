# Compare two folders of screenshots made by screenshots.js. usage: compare-screens.py <before> <after>
import sys, os
from PIL import Image, ImageChops
a, b = sys.argv[1:3]; bad = 0
for n in sorted(os.listdir(a)):
    A = Image.open(os.path.join(a, n)).convert('RGB'); pb = os.path.join(b, n)
    if not os.path.exists(pb): print('MISSING', n); bad += 1; continue
    B = Image.open(pb).convert('RGB')
    if A.size != B.size: print(f'{n}: size {A.size} -> {B.size}'); bad += 1; continue
    d = ImageChops.difference(A, B).convert('L').point(lambda v: 255 if v > 24 else 0)
    px = sum(d.histogram()[255:]); pct = 100 * px / (A.size[0] * A.size[1])
    print(f'{n}: {"same" if px == 0 else f"{pct:.3f}% differs, box {d.getbbox()}"}'); bad += px > 0
print('pages differing:', bad)
