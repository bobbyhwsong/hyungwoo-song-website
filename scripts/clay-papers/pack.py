"""배경을 비운 채 그림자를 옅게 하고 여백을 잘라 webp로 저장한다. usage: python pack.py frames_dir ../../public/assets/research"""
import glob, os, sys
import numpy as np
from PIL import Image, ImageFilter
src, dst = sys.argv[1:3]
def soften(im):
    a = np.asarray(im.convert('RGBA')).astype(np.float32); h, w = a.shape[:2]
    solid = np.asarray(Image.fromarray(((a[..., 3] >= 250) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))) > 0
    ys, xs = np.where(solid); m = int(w * .05)
    x0, y0, x1, y1 = max(xs.min() - m, 0), max(ys.min() - m, 0), min(xs.max() + m, w), min(ys.max() + m, h)
    a, solid = a[y0:y1, x0:x1], solid[y0:y1, x0:x1]; h, w = solid.shape
    s = lambda t: t * t * (3 - 2 * t); ramp = lambda n, f: s(np.clip(np.minimum(np.arange(n), np.arange(n)[::-1]) / f, 0, 1))
    shadow = ~solid & (a[..., :3].max(-1) < 60)          # the soft shadow is gone before the edge of the picture
    a[..., 3] = np.where(shadow, np.clip(a[..., 3] * ramp(h, m * 1.6)[:, None] * ramp(w, m * 2.2)[None] * .5 - 7, 0, 255), a[..., 3])
    return Image.fromarray(a.round().astype('uint8'))
if __name__ == '__main__':
    for p in sorted(glob.glob(f'{src}/*.png')):
        n = os.path.basename(p)[:-4]
        if n == 'card': continue
        im = soften(Image.open(p)); im.thumbnail((640, 640), Image.LANCZOS); im.save(f'{dst}/clay-{n}.webp', quality=86, method=6); print(n, im.size)
