"""v04: replace the generated chest-badge content on the client's female-cleaner
uniform image with the real OTLOBNY colour wordmark (wordmark alone).

1. The badge interior is repainted with a smooth white surface. It is fitted
   (2nd-order polynomial per channel) to the badge's own light pixels, so the
   badge keeps its light fall-off and no trace of the garbled text survives.
2. The wordmark is rasterised from the SVG and fitted to the badge rectangle
   via a perspective transform from the badge corners (inset by the margin).
   It is multiplied by the same shading field, then lightly softened to match
   the photo.
"""
import io
import numpy as np
import cairosvg
from PIL import Image, ImageFilter

ROOT = '/home/user/arwa/clients/otlobny-emaar'
SRC = ROOT + '/07-presentations/mofa-project/assets/img/photo_uniform-female-cleaner_front.png'
OUT = ROOT + '/07-presentations/mofa-project/assets/img/photo_uniform-female-cleaner_front_logo.png'
WORK = ROOT + '/07-presentations/mofa-project/_work/uniform-logo/'
LOGO = ROOT + '/04-identity/02-logo/otlobny-emaar_logo_wordmark-colour_ar_v01.svg'

# badge corners in source px (TL, TR, BR, BL), measured on an 8x zoom
TL, TR, BR, BL = (554.5, 338.5), (628.0, 339.0), (628.0, 383.0), (555.0, 382.5)
# interior (inside the thin grey edge) to repaint
IX0, IY0, IX1, IY1 = 557, 340, 626, 381

im = Image.open(SRC).convert('RGB')
a = np.asarray(im).astype(float)

# --- 1. smooth white surface fitted to the badge's own light pixels
ys, xs = np.mgrid[IY0:IY1, IX0:IX1]
reg = a[IY0:IY1, IX0:IX1]
lum = reg.mean(axis=2)
mask = lum > np.percentile(lum, 55)  # light pixels only (not the old ink)
X = xs[mask].astype(float); Y = ys[mask].astype(float)
A = np.stack([np.ones_like(X), X, Y, X * X, Y * Y, X * Y], 1)
Af = np.stack([np.ones(xs.size), xs.ravel(), ys.ravel(), xs.ravel() ** 2, ys.ravel() ** 2, (xs * ys).ravel()], 1).astype(float)
surf = np.zeros_like(reg)
for ch in range(3):
    coef, *_ = np.linalg.lstsq(A, reg[..., ch][mask], rcond=None)
    surf[..., ch] = (Af @ coef).reshape(xs.shape)
rng = np.random.default_rng(1)
surf += rng.normal(0, 0.8, surf.shape)  # keep a little of the photo's grain
clean = a.copy()
clean[IY0:IY1, IX0:IX1] = np.clip(surf, 0, 255)
# feather the repaint 1 px into the original edge so no seam shows
cimg = Image.fromarray(clean.astype('uint8'))
m = Image.new('L', im.size, 0)
m.paste(255, (IX0, IY0, IX1, IY1))
m = m.filter(ImageFilter.GaussianBlur(0.6))
cleaned = Image.composite(cimg, im, m)

# --- 2. wordmark fitted into the badge with its slight perspective
W_LOGO = 307.711 / 124.597
margin_x, margin_y = 0.07, 0.16
def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
# usable quad inside the badge
top_l = lerp(TL, TR, margin_x); top_r = lerp(TL, TR, 1 - margin_x)
bot_l = lerp(BL, BR, margin_x); bot_r = lerp(BL, BR, 1 - margin_x)
qtl = lerp(top_l, bot_l, margin_y); qbl = lerp(top_l, bot_l, 1 - margin_y)
qtr = lerp(top_r, bot_r, margin_y); qbr = lerp(top_r, bot_r, 1 - margin_y)
qw = qtr[0] - qtl[0]; qh = qbl[1] - qtl[1]
# keep the wordmark's aspect: fit by width or height, centre in the quad
lw = min(qw, qh * W_LOGO); lh = lw / W_LOGO
cx = (qtl[0] + qtr[0] + qbl[0] + qbr[0]) / 4; cy = (qtl[1] + qtr[1] + qbl[1] + qbr[1]) / 4
S = 12  # supersample
png = cairosvg.svg2png(url=LOGO, output_width=int(lw * S))
logo = Image.open(io.BytesIO(png)).convert('RGBA')
# target quad = centred rectangle skewed like the badge (corner offsets scaled)
dx_top = (TR[1] - TL[1]) * (lw / (TR[0] - TL[0]))
dst = [(cx - lw / 2, cy - lh / 2), (cx + lw / 2, cy - lh / 2 + dx_top),
       (cx + lw / 2, cy + lh / 2 + dx_top), (cx - lw / 2, cy + lh / 2)]
# render into a supersampled canvas then downsample
pad = 4
ox, oy = int(min(p[0] for p in dst)) - pad, int(min(p[1] for p in dst)) - pad
cw = int(lw + 2 * pad + 4); ch_ = int(lh + abs(dx_top) + 2 * pad + 4)
dst_s = [((x - ox) * S, (y - oy) * S) for x, y in dst]
src_s = [(0, 0), (logo.width, 0), (logo.width, logo.height), (0, logo.height)]
def coeffs(pa, pb):
    M = []
    for (x, y), (u, v) in zip(pa, pb):
        M.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); M.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    return np.linalg.solve(np.array(M, float), np.array(pb, float).ravel())
warped = logo.transform((cw * S, ch_ * S), Image.PERSPECTIVE, coeffs(dst_s, src_s), Image.BICUBIC)
warped = warped.resize((cw, ch_), Image.LANCZOS)
# shading from the fitted white surface (relative to its max)
shade_full = np.ones((im.height, im.width))
sl = surf.mean(axis=2); shade_full[IY0:IY1, IX0:IX1] = sl / sl.max()
sh = shade_full[oy:oy + ch_, ox:ox + cw]
w = np.asarray(warped).astype(float)
w[..., :3] *= sh[..., None]
w[..., 3] *= 0.96
lg = Image.fromarray(np.clip(w, 0, 255).astype('uint8'), 'RGBA').filter(ImageFilter.GaussianBlur(0.35))
out = cleaned.convert('RGBA'); out.alpha_composite(lg, (ox, oy)); out = out.convert('RGB')
out.save(OUT)

# --- before / after at high zoom
box = (530, 320, 650, 405)
b = im.crop(box).resize(((box[2] - box[0]) * 8, (box[3] - box[1]) * 8), Image.LANCZOS)
c = out.crop(box).resize(b.size, Image.LANCZOS)
s = Image.new('RGB', (b.width * 2 + 20, b.height), 'white'); s.paste(b, (0, 0)); s.paste(c, (b.width + 20, 0))
s.save(WORK + 'before-after_v04_female-badge_8x.png')
big = (430, 200, 760, 560)
s2 = Image.new('RGB', ((big[2] - big[0]) * 4 + 20, (big[3] - big[1]) * 2), 'white')
s2.paste(im.crop(big).resize(((big[2]-big[0]) * 2, (big[3]-big[1]) * 2), Image.LANCZOS), (0, 0))
s2.paste(out.crop(big).resize(((big[2]-big[0]) * 2, (big[3]-big[1]) * 2), Image.LANCZOS), ((big[2]-big[0]) * 2 + 20, 0))
s2.save(WORK + 'before-after_v04_female-chest_2x.png')
print('logo', round(lw, 1), 'x', round(lh, 1), 'px at', round(cx), round(cy))
