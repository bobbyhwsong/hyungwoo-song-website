"""렌더한 낱장을 그림판 두 장으로 묶음. usage: sheet.py frames_dir out_dir"""
import sys
from PIL import Image
src, out = sys.argv[1:3]
for name, blink, cols in (('look', 0, range(13)), ('blink', 1, range(3, 10))):
    sheet = None
    for r in range(5):
        for i, c in enumerate(cols):
            im = Image.open(f'{src}/{blink}-{r}-{c}.png').convert('RGBA'); s = im.width
            sheet = sheet or Image.new('RGBA', (s * len(cols), s * 5))
            sheet.paste(im, (i * s, r * s))
    sheet.save(f'{out}/{name}.webp', quality=80, alpha_quality=85, method=4)
