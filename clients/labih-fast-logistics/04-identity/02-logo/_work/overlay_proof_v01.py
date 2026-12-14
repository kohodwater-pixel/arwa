#!/usr/bin/env python3
"""Proof that the working vector trace coincides with the supplied raster wordmark.
Renders the SVG at the native crop size x4, compares its coverage with the original's ink (upscaled x4),
and writes a 50 % overlay plus metrics."""
from pathlib import Path
from PIL import Image, ImageChops
import numpy as np, cairosvg, io, json

HERE = Path(__file__).resolve().parent
box = json.load(open(HERE / 'trace_box_v01.json'))['crop_px_in_native']
y0, y1, x0, x1 = box
S = 4
orig = Image.open(HERE / 'labih_logo_extracted-native.jpeg').convert('RGB').crop((x0, y0, x1, y1))
orig = orig.resize((orig.width * S, orig.height * S), Image.LANCZOS)
png = cairosvg.svg2png(url=str(HERE.parent / 'labih_wordmark_working-trace_v01.svg'), output_width=orig.width, output_height=orig.height)
tr = Image.open(io.BytesIO(png)).convert('RGBA')

o = np.asarray(orig).astype(float)
ink_o = (765 - o.sum(2)) / (765 - (6 + 81 + 168))          # approx coverage of original
ink_o = np.clip(ink_o, 0, 1) > 0.5
ink_t = np.asarray(tr)[..., 3] > 127
inter, union = (ink_o & ink_t).sum(), (ink_o | ink_t).sum()
xor = ink_o ^ ink_t
# deviation: distance of mismatched pixels from the original edge, in native px
from scipy.ndimage import distance_transform_edt
dist_in = distance_transform_edt(~ink_o); dist_out = distance_transform_edt(ink_o)
dev = np.where(ink_t & ~ink_o, dist_in, 0) + np.where(ink_o & ~ink_t, dist_out, 0)
m = {'IoU': round(inter / union, 4), 'mismatch_px_share': round(xor.sum() / union, 4),
     'max_deviation_native_px': round(float(dev.max()) / S, 2), 'p99_deviation_native_px': round(float(np.percentile(dev[xor], 99)) / S, 2) if xor.any() else 0}
(HERE / 'trace_metrics_v01.txt').write_text('\n'.join(f'{k}: {v}' for k, v in m.items()) + '\n')
print(m)

# 50 % overlay: trace in magenta over the original; red = original-only, cyan = trace-only
ov = Image.blend(orig.convert('RGBA'), Image.composite(Image.new('RGBA', tr.size, (230, 0, 140, 255)), Image.new('RGBA', tr.size, (255, 255, 255, 0)), tr.split()[3]).convert('RGBA'), 0.5)
ov.convert('RGB').save(HERE / 'overlay_trace-vs-original_v01.png')
diff = np.full(o.shape, 255, np.uint8)
diff[ink_o & ink_t] = (200, 200, 200); diff[ink_o & ~ink_t] = (220, 0, 0); diff[ink_t & ~ink_o] = (0, 160, 220)
Image.fromarray(diff).save(HERE / 'overlay_diff-map_v01.png')
