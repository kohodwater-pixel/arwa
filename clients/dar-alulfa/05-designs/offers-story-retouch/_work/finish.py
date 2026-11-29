#!/usr/bin/env python3
"""Verification, 300% before/after crops and 2x classical upscale."""
import os, numpy as np, cv2
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(os.path.dirname(OUT)), '_originals', 'dar-alulfa_offers-story_original_ar.jpg')
STEM = 'dar-alulfa_offers-story_no-logo-no-prices-'
o = Image.open(SRC).convert('RGB'); O = np.asarray(o).astype(int)
# neighbours that must stay identical: (riyal symbol box, word box) per line
KEEP = {'80': [(376, 500, 400, 545), (444, 500, 505, 548)],
        '130': [(360, 885, 391, 932), (449, 885, 512, 934)],
        '200': [(368, 1188, 400, 1236), (463, 1188, 528, 1238)]}
LINES = {'80': (360, 496, 520, 548), '130': (350, 882, 520, 934), '200': (360, 1186, 530, 1238)}
LOGO = (236, 84, 566, 276)

def pair(a, b, box, s, path):
    ca, cb = a.crop(box), b.crop(box)
    w, h = ca.width * s, ca.height * s
    im = Image.new('RGB', (w, h * 2 + 6), (255, 0, 0))
    im.paste(ca.resize((w, h), Image.BICUBIC), (0, 0)); im.paste(cb.resize((w, h), Image.BICUBIC), (0, h + 6))
    im.save(path)

for tag, mfile in (('rays-kept', 'mask_a.npy'), ('rays-removed', 'mask_b.npy')):
    p1 = os.path.join(OUT, f'{STEM}{tag}-1x_ar_v01.png')
    e = Image.open(p1).convert('RGB'); E = np.asarray(e).astype(int)
    mask = np.load(os.path.join(HERE, mfile))
    d = np.abs(E - O).max(2)
    print(f'== {tag}: size {e.size}; changed px {int((d>0).sum())}; mask px {int(mask.sum())}')
    print('   max difference outside the masks:', int(d[~mask].max()), '| changed px outside masks:', int(((d > 0) & ~mask).sum()))
    n, lab, st, _ = cv2.connectedComponentsWithStats((d > 0).astype(np.uint8), 8)
    # merge components into regions by proximity (dilate 6)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(cv2.dilate((d > 0).astype(np.uint8), np.ones((13, 13), np.uint8)), 8)
    for i in range(1, n2):
        ys, xs = np.nonzero((lab2 == i) & (d > 0))
        print(f'   changed region: x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()}  ({len(xs)} px, max diff {int(d[ys, xs].max())})')
    for k, boxes in KEEP.items():
        for nm, (x0, y0, x1, y1) in zip(('riyal symbol', 'word'), boxes):
            print(f'   line {k} {nm} box x {x0}-{x1-1} y {y0}-{y1-1}: max diff {int(d[y0:y1, x0:x1].max())}')
    dm = np.zeros(O.shape, np.uint8) + 255
    dm[d > 0] = (255, 0, 0)
    dm = (0.75 * dm + 0.25 * np.asarray(o.convert('L').convert('RGB'))).astype(np.uint8); dm[d > 0] = (255, 0, 0)
    Image.fromarray(dm).save(os.path.join(HERE, f'diffmap_{tag}.png'))
    pair(o, e, LOGO, 3, os.path.join(HERE, f'ba300_{tag}_logo.png'))
    for k, box in LINES.items():
        pair(o, e, box, 3, os.path.join(HERE, f'ba300_{tag}_price-{k}.png'))
    # upscale 2x: Lanczos, no sharpening (see notes.md for the comparison)
    up = e.resize((e.width * 2, e.height * 2), Image.LANCZOS)
    up.save(os.path.join(OUT, f'{STEM}{tag}_ar_v01.png'), optimize=True)
    up.save(os.path.join(OUT, f'{STEM}{tag}_ar_v01.jpg'), quality=95, subsampling=0, optimize=True)
    if tag == 'rays-kept':   # resampler comparison at 300% of the 2x file
        usm = up.filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=0))
        bic = e.resize((e.width * 2, e.height * 2), Image.BICUBIC)
        for nm, b2 in (('name', (680, 540, 1120, 730)), ('price130', (700, 1764, 1040, 1868)), ('body', (840, 2180, 1250, 2270))):
            crops = [x.crop(b2) for x in (bic, up, usm)]
            w, h = crops[0].width * 3, crops[0].height * 3
            im = Image.new('RGB', (w, h * 3 + 12), (255, 0, 0))
            for i, c in enumerate(crops):
                im.paste(c.resize((w, h), Image.NEAREST), (0, i * (h + 6)))
            im.save(os.path.join(HERE, f'upscale-compare_{nm}_bicubic-lanczos-usm.png'))
        # overshoot measure on the name text (dark brown on light panel)
        for nm, x in (('bicubic', bic), ('lanczos', up), ('lanczos+usm', usm)):
            c = np.asarray(x.crop((680, 540, 1120, 730))).astype(int); s = np.asarray(e.crop((340, 270, 560, 365))).astype(int)
            print(f'   {nm}: max over source max {c.max() - s.max()}, min under source min {c.min() - s.min()}')
for f in sorted(os.listdir(OUT)):
    if f.endswith(('.png', '.jpg')):
        im = Image.open(os.path.join(OUT, f)); print(f, im.size, im.mode, os.path.getsize(os.path.join(OUT, f)), 'bytes', getattr(im, 'layer', ''))
