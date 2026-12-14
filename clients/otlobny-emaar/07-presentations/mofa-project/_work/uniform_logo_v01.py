"""Place the real OTLOBNY wordmark (v01, wordmark alone) as a chest logo on the
uniform sample photos kept for the MOFA proposal v01.

Wearer's right chest = viewer's LEFT on a front view. Front views only.
Size: ~8 cm wide in garment terms, estimated from the visible front body width
(taken as ~50-55 cm across the chest).

Method: the SVG is rasterised large and downsampled (no live text), then the
fabric's own shading (luminance relative to its local mean) is multiplied into
the logo so folds and light fall run through it; a light blur matches the
photo's softness. No halo: the logo is composited by its own alpha only.
"""
import io, sys
import numpy as np
import cairosvg
from PIL import Image, ImageFilter

ROOT = '/home/user/arwa/clients/otlobny-emaar'
LOGO = ROOT + '/04-identity/02-logo/otlobny-emaar_logo_wordmark-{}_ar_v01.svg'
SRC = ROOT + '/07-presentations/mofa-project/_work/source_images/'
OUT = ROOT + '/07-presentations/mofa-project/assets/img/'
WORK = ROOT + '/07-presentations/mofa-project/_work/uniform-logo/'

ASPECT = 307.711 / 124.597


def flat(path):
    im = Image.open(path).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255))
    bg.alpha_composite(im)
    return bg.convert('RGB')


def logo_raster(version, width_px):
    big = int(width_px * 8)
    png = cairosvg.svg2png(url=LOGO.format(version), output_width=big)
    im = Image.open(io.BytesIO(png)).convert('RGBA')
    h = round(width_px / ASPECT)
    return im.resize((round(width_px), h), Image.LANCZOS)


def place(img, version, cx, cy, width_px, blur=0.5, opacity=0.94, angle=0.0):
    img = img.copy()
    logo = logo_raster(version, width_px)
    if angle:
        logo = logo.rotate(angle, resample=Image.BICUBIC, expand=True)
    w, h = logo.size
    x0, y0 = round(cx - w / 2), round(cy - h / 2)
    region = img.crop((x0, y0, x0 + w, y0 + h))
    # fabric shading: luminance relative to a heavily blurred version of itself
    L = np.asarray(region.convert('L')).astype(float)
    Lb = np.asarray(region.convert('L').filter(ImageFilter.GaussianBlur(max(w, h) / 3))).astype(float)
    shade = np.clip(L / np.maximum(Lb, 1), 0.75, 1.15)
    arr = np.asarray(logo).astype(float)
    arr[..., :3] = np.clip(arr[..., :3] * shade[..., None], 0, 255)
    arr[..., 3] = arr[..., 3] * opacity
    lg = Image.fromarray(arr.astype('uint8'), 'RGBA')
    if blur:
        lg = lg.filter(ImageFilter.GaussianBlur(blur))
    base = region.convert('RGBA')
    base.alpha_composite(lg)
    img.paste(base.convert('RGB'), (x0, y0))
    return img, (x0, y0, x0 + w, y0 + h)


def before_after(before, after, box, name, pad=40, scale=4):
    x0, y0, x1, y1 = box
    c = (max(0, x0 - pad), max(0, y0 - pad), min(before.width, x1 + pad), min(before.height, y1 + pad))
    a = before.crop(c); b = after.crop(c)
    a = a.resize((a.width * scale, a.height * scale), Image.LANCZOS)
    b = b.resize((b.width * scale, b.height * scale), Image.LANCZOS)
    s = Image.new('RGB', (a.width * 2 + 20, a.height), 'white')
    s.paste(a, (0, 0)); s.paste(b, (a.width + 20, 0))
    s.save(WORK + f'before-after_{name}.png')


if __name__ == '__main__':
    import os
    os.makedirs(WORK, exist_ok=True)
    version_m = sys.argv[1] if len(sys.argv) > 1 else 'white'

    # 1. Male cleaners - two-piece orange (old p18). Body ~370 px across the
    #    chest -> ~6.9 px/cm -> 8 cm ~ 55 px. On the wearer's right pocket,
    #    below the flap (the flap carries a button and a reflective strip above).
    m = flat(SRC + 'p18_x381_478x1044.png')
    m2, box = place(m, version_m, cx=181, cy=172, width_px=55, blur=0.6)
    m2.save(OUT + 'uniform_cleaner-male_front_logo.png')
    before_after(m, m2, box, 'cleaner-male')
    flat(SRC + 'p18_x383_444x971.png').save(OUT + 'uniform_cleaner-male_back.png')

    # 2. Maintenance technician - one-piece coverall (old p22). Low resolution:
    #    upscaled x3 first (body ~90 px -> 270 px across; 8 cm ~ 40 px).
    t = flat(SRC + 'p22_x444_201x352.png')
    t = t.resize((t.width * 3, t.height * 3), Image.LANCZOS)
    t2, box = place(t, 'white', cx=73 * 3, cy=79 * 3, width_px=40, blur=0.9, opacity=0.9)
    t2.save(OUT + 'uniform_technician_front_logo.png')
    before_after(t, t2, box, 'technician', pad=60, scale=2)
    tb = flat(SRC + 'p22_x443_190x351.png')
    tb.resize((tb.width * 3, tb.height * 3), Image.LANCZOS).save(OUT + 'uniform_technician_back.png')

    # 3. Female cleaners - long beige jacket (old p25; the more modest of the
    #    two samples). Upscaled x2 (body ~230 px -> 460 px; 8 cm ~ 74 px).
    f = flat(SRC + 'p25_x486_280x447.png')
    f = f.resize((f.width * 2, f.height * 2), Image.LANCZOS)
    f2, box = place(f, 'colour', cx=76 * 2, cy=84 * 2, width_px=74, blur=1.3, opacity=0.93)
    f2.save(OUT + 'uniform_cleaner-female_front_logo.png')
    before_after(f, f2, box, 'cleaner-female', pad=60, scale=2)
    fb = flat(SRC + 'p25_x487_321x548.png')
    fb.resize((fb.width * 2, fb.height * 2), Image.LANCZOS).save(OUT + 'uniform_cleaner-female_back.png')
    print('done')
