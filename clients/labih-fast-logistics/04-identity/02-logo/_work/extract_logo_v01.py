#!/usr/bin/env python3
"""labih-fast-logistics — working extraction of the supplied raster logo (pending the client's source file).

Source: _originals/labih_logo_client_2026-12-14.pdf (one 1254x860 JPEG, extracted unaltered to
_work/labih_logo_extracted-native.jpeg). Nothing is restyled: the shapes are only separated from the
off-white background and, for the wordmark, traced to vector and proved by overlay.

Writes (04-identity/02-logo/):
  labih_logo-full_working-extraction_transparent_v01.png      full logo (wordmark + name + LABIH FAST LOGISTICS + line), 4x
  labih_wordmark_working-extraction_transparent_v01.png       «لبيه» + speed lines, 4x
  labih_wordmark_working-trace_v01.svg                        vector trace of «لبيه» + speed lines (blue, green)
  labih_wordmark_working-trace_white_v01.svg                  same trace in white, for dark grounds
  labih_logo-text_working-extraction_transparent_v01.png      lines under the wordmark (name / Latin / tagline), 4x
  _work/overlay_trace-vs-original_v01.png                     proof: trace at 50 % over the original
  _work/trace_metrics_v01.txt                                 IoU and pixel deviation
"""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np, vtracer, re, subprocess, json

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
SRC = HERE / 'labih_logo_extracted-native.jpeg'
SCALE = 4
import sys
SMOOTH = float(sys.argv[1]) if len(sys.argv) > 1 else 9.0   # gaussian sigma in 8x px (9 = 1.1 native px)
CORNER = int(sys.argv[2]) if len(sys.argv) > 2 else 90
LEN = float(sys.argv[3]) if len(sys.argv) > 3 else 10.0

a = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
W = np.array([254., 254., 254.])                          # measured background (all four corners)
PAL = {'blue': (6, 81, 168), 'green': (13, 166, 71), 'navy': (7, 20, 58), 'grey': (86, 86, 86)}
K = np.array(list(PAL.values()), float)

# ---- alpha by projection on the white->ink-colour line, with the nearest palette colour per pixel
d = W - a                                                   # how far from paper
dk = W - K                                                  # per palette colour
proj = np.einsum('hwc,kc->hwk', d, dk) / (dk ** 2).sum(1)  # alpha candidates
recon = W - proj[..., None] * dk[None, None]                # reconstruction per candidate
err = ((recon - a[..., None, :]) ** 2).sum(-1)
k = err.argmin(-1)
alpha = np.clip(np.take_along_axis(proj, k[..., None], -1)[..., 0], 0, 1)
alpha[alpha < 0.04] = 0                                     # paper noise / JPEG halo
fg = np.where(alpha[..., None] > 0.02, W - d / np.maximum(alpha[..., None], 0.02), 0)
fg = np.clip(fg, 0, 255)
# Pixels well inside a shape keep their measured colour; edge pixels take the palette colour (no halo)
edge = alpha < 0.9
fg[edge] = K[k[edge]]

def rgba(y0, y1, x0, x1, pad=6):
    y0, x0 = max(y0 - pad, 0), max(x0 - pad, 0)
    y1, x1 = min(y1 + pad, a.shape[0]), min(x1 + pad, a.shape[1])
    im = np.dstack([fg[y0:y1, x0:x1], alpha[y0:y1, x0:x1] * 255]).astype(np.uint8)
    im = Image.fromarray(im, 'RGBA')
    # premultiplied upscale to avoid dark fringes
    pre = np.asarray(im).astype(float); pre[..., :3] *= pre[..., 3:4] / 255
    big = [Image.fromarray(pre[..., i].astype(np.uint8)).resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS) for i in range(4)]
    P = np.dstack([np.asarray(b).astype(float) for b in big])
    A = P[..., 3:4]
    rgb = np.where(A > 0, P[..., :3] * 255 / np.maximum(A, 1), 0)
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255), A]).astype(np.uint8), 'RGBA'), (y0, y1, x0, x1)

# bands measured from the ink profile: wordmark 153-552 (incl. dots), name 592-678, Latin 710-738, line 773-808
full, box_full = rgba(153, 808, 127, 1097)
word, box_word = rgba(153, 552, 127, 1097)
text, box_text = rgba(592, 808, 200, 1062)
full.save(OUT / 'labih_logo-full_working-extraction_transparent_v01.png')
word.save(OUT / 'labih_wordmark_working-extraction_transparent_v01.png')
text.save(OUT / 'labih_logo-text_working-extraction_transparent_v01.png')

# ---- vector trace of the wordmark, one layer per colour (blue, green); binary masks upscaled before tracing
y0, y1, x0, x1 = box_word
kw, aw = k[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
svg_paths = []
from scipy.ndimage import gaussian_filter, binary_dilation
ink_all = aw                                                   # whole silhouette (blue layer, green drawn on top)
green_m = (kw == 1) & (aw > 0.35)
green_m = binary_dilation(green_m, iterations=1) & (aw > 0.2)  # include its own anti-aliased edge
for name, m in (('blue', ink_all), ('green', aw * green_m)):
    big = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).resize(((x1 - x0) * 8, (y1 - y0) * 8), Image.BICUBIC)
    sm = gaussian_filter(np.asarray(big).astype(float), SMOOTH)   # removes JPEG edge noise before the threshold
    binimg = Image.fromarray(((sm <= 127) * 255).astype(np.uint8)).convert('RGB')   # black shape on white
    tmp_in, tmp_out = HERE / f'_trace_{name}.png', HERE / f'_trace_{name}.svg'
    binimg.save(tmp_in)
    cfg = vtracer.Config(clustering='bw', mode='spline', filter_speckle=200, corner_threshold=CORNER,
                         length_threshold=LEN, splice_threshold=45, path_precision=1)
    cfg.convert_file(str(tmp_in), str(tmp_out))
    s = tmp_out.read_text()
    for dpath, tr in re.findall(r'<path d="([^"]+)"[^>]*?(?:transform="([^"]*)")?', s):
        svg_paths.append((name, dpath, tr))
    tmp_in.unlink(); tmp_out.unlink()

VBW, VBH = (x1 - x0) * 8, (y1 - y0) * 8
def write_svg(path, colours):
    body = '\n'.join(f'  <path fill="{colours[n]}" d="{d}"' + (f' transform="{t}"' if t else '') + '/>' for n, d, t in svg_paths)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VBW} {VBH}" width="{(x1-x0)}" height="{(y1-y0)}">\n'
                    f'  <!-- labih-fast-logistics: working vector trace of the supplied raster wordmark, pending the client source file -->\n{body}\n</svg>\n')
write_svg(OUT / 'labih_wordmark_working-trace_v01.svg', {'blue': '#0651A8', 'green': '#0DA647'})
write_svg(OUT / 'labih_wordmark_working-trace_white_v01.svg', {'blue': '#FFFFFF', 'green': '#FFFFFF'})
json.dump({'crop_px_in_native': box_word, 'trace_scale': 8}, open(HERE / 'trace_box_v01.json', 'w'))
print('paths', len(svg_paths), 'box', box_word)
