"""렌더한 낱장에서 움직인 부분만 남겨 친구마다 그림판 한 장으로 묶음.
usage: python pack.py frames_dir site_root"""
import glob, json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter
src, root = sys.argv[1:3]
names = 'wheel signer cane child elder dog cat rabbit bird'.split()
load = lambda f: Image.open(f).convert('RGBA')
published = load(f'{root}/public/assets/research/accessibility-scene.webp')
base = load(f'{src}/base.png'); W, H = base.size

def soften(im):
    """the same shadow treatment the published picture got"""
    a = np.asarray(im).astype(np.float32); f = W * .055; s = lambda t: (lambda t: t * t * (3 - 2 * t))(np.clip(t, 0, 1))
    x = np.minimum(np.arange(W), np.arange(W)[::-1]) / f; y = np.minimum(np.arange(H), np.arange(H)[::-1]) / f
    solid = Image.fromarray(((a[..., 3] >= 250) * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
    shadow = (np.asarray(solid) == 0) & (a[..., :3].max(-1) < 60)
    a[..., 3] = np.where(shadow, np.clip(a[..., 3] * s(x)[None] * s(y)[:, None] * .6 - 4, 0, 255), a[..., 3])
    a[..., :3] = np.where(shadow[..., None] & (a[..., 3:] < 200), a[..., :3] * .5 + np.array([92, 70, 64]) * .5, a[..., :3])
    return a

boxes = json.load(open(f'{src}/boxes.json')); pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
B, P = pre(soften(base)), pre(np.asarray(published).astype(np.float32)); out = {}
os.makedirs(f'{root}/public/assets/friends', exist_ok=True)
for n in names:
    x0, y0, x1, y1 = boxes[n]; cells = []; hull = []
    for f in sorted(glob.glob(f'{src}/{n}-*.png')):
        full = base.copy(); full.paste(load(f), (x0, y0)); F = pre(soften(full))[y0:y1, x0:x1]
        d = np.abs(F - B[y0:y1, x0:x1]).max(-1)
        m = Image.fromarray(((d > 9) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(3))
        m = np.array(m).astype(np.float32) / 255
        r = 6; edge = np.minimum.reduce(np.broadcast_arrays(np.arange(m.shape[1])[None], np.arange(m.shape[1])[::-1][None], np.arange(m.shape[0])[:, None], np.arange(m.shape[0])[::-1][:, None]))
        if (m * (edge < 2)).max() > .5: print('touches the crop edge:', os.path.basename(f))
        m *= np.clip(edge / r, 0, 1)
        c = P[y0:y1, x0:x1] * (1 - m[..., None]) + F * m[..., None]
        c[..., :3] = c[..., :3] * 255 / np.maximum(c[..., 3:], 1)
        cells.append(Image.fromarray(c.clip(0, 255).round().astype('uint8'))); hull.append(m > .01)
    ys, xs = np.where(np.any(hull, 0)); l, t, r_, b = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; w, h = int(r_ - l), int(b - t)
    cols = math.ceil(math.sqrt(len(cells) * h / w)); sheet = Image.new('RGBA', (cols * w, math.ceil(len(cells) / cols) * h))
    for i, c in enumerate(cells): sheet.paste(c.crop((l, t, r_, b)), (i % cols * w, i // cols * h))
    p = f'{root}/public/assets/friends/{n}.webp'; sheet.save(p, quality=82, alpha_quality=88, method=5)
    out[n] = dict(x=int(x0 + l), y=int(y0 + t), w=w, h=h, cols=cols); print(n, out[n], len(cells), os.path.getsize(p) // 1024, 'KB')
json.dump(out, open(f'{root}/src/data/clay-friends.json', 'w'), indent=1)
