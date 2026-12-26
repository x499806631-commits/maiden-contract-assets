"""诸天拾遗的图：抠出祈祷匣，六枚品质徽记裁成圆。用法：python3 loot.py 原图目录（提示词和种子见 README-loot.md）"""
import os, sys
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = sys.argv[1]; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'loot'); os.makedirs(O, exist_ok=True)

def outside(im, tol):          # 只从四边往里灌，百合花瓣里的白留着
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(1))).astype(int); H, W = a.shape[:2]
    bg = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3)]), axis=0); near = np.abs(a - bg).sum(2) < tol
    out = np.zeros((H, W), bool); q = deque([(y, x) for y in range(H) for x in (0, W - 1)] + [(y, x) for x in range(W) for y in (0, H - 1)])
    while q:
        y, x = q.popleft()
        if 0 <= y < H and 0 <= x < W and near[y, x] and not out[y, x]: out[y, x] = True; q.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    return out

im = Image.open(f'{D}/box-943.png').convert('RGB'); out = outside(im, 40)
m = Image.fromarray(((~out) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8))
im = im.convert('RGBA'); im.putalpha(m); im = im.crop(m.point(lambda v: 255 * (v > 40)).getbbox())
im.resize((720, round(720 * im.height / im.width)), Image.LANCZOS).save(f'{O}/casket.webp', quality=88, method=6)
for i in range(6):
    im = Image.open(f'{D}/q{i}-951.png').convert('RGB'); ys, xs = np.where(~outside(im, 60)); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    r = min(x1 - x0, y1 - y0) / 2 - 2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; print(i, x0, x1, y0, y1)
    big = Image.new('L', (im.width * 3, im.height * 3)); ImageDraw.Draw(big).ellipse([(cx - r) * 3, (cy - r) * 3, (cx + r) * 3, (cy + r) * 3], fill=255)
    im = im.convert('RGBA'); im.putalpha(big.resize(im.size, Image.LANCZOS)); im.crop((round(cx - r), round(cy - r), round(cx + r), round(cy + r))).resize((192, 192), Image.LANCZOS).save(f'{O}/seal-{i}.webp', quality=90, method=6)

# 星月配鲜花：右页边框（换成书页的纸色，中间的星星抠出来单放，免得被拉宽）
from scipy import ndimage
PAPER = np.array([244, 236, 212.])
f = np.asarray(Image.open(f'{D}/fa-962.png').convert('RGB')).astype(float); bg = np.median(f[400:800, 200:600].reshape(-1, 3), axis=0); f = (f / bg * PAPER).clip(0, 255)
old = np.asarray(Image.open(os.path.join(os.path.dirname(O), 'frame.webp')).convert('RGB')).astype(float); grain = old[300:900, 100:730] - np.median(old[300:900, 100:730].reshape(-1, 3), axis=0)
for top, cy in ((48, 116), (1016, 1100)):      # 竖着一条、横着一条正好框住整颗星，不碰两边的叶尖
    box = np.zeros(f.shape[:2], bool); box[top:top + 152, 372:462] = True; box[cy - 14:cy + 16, 336:498] = True
    if top == 48: z = f.copy(); m = box & (np.abs(z - PAPER).sum(2) > 40); m = ndimage.binary_fill_holes(m); lab, n = ndimage.label(m); m = lab == lab[cy, 416]; ys, xs = np.where(m); st = Image.fromarray(np.dstack([z, m * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    f[box] = PAPER
    y0 = top if top == 48 else top - 20; w = f[y0:y0 + 172, 325:510]; lab, n = ndimage.label(np.abs(w - PAPER).sum(2) > 30)      # 尖角剩下的小碎点
    for i in range(1, n + 1):
        if (lab == i).sum() < 90: w[ndimage.binary_dilation(lab == i, iterations=2)] = PAPER
a = np.pad(grain, ((300, 316), (100, 102), (0, 0)), mode='reflect'); f = (f + a).clip(0, 255)
Image.fromarray(f.astype(np.uint8)).save(f'{O}/frame.webp', quality=88, method=6)
al = np.asarray(st)[..., 3]; st.putalpha(Image.fromarray(al).filter(ImageFilter.GaussianBlur(.7))); st.save(f'{O}/star.webp', quality=92, method=6); print('star', st.size)
