"""Render v05 and the source; blend each v05 page 50% over its source page
(overlay_pNN.png) and make side-by-side sheets (source left, v05 right)."""
import os
import pymupdf
from PIL import Image, ImageDraw

H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(os.path.join(H, '..', '..'))
src = pymupdf.open(os.path.join(P, '..', '..', '_originals', 'client-uploads_2026-12-14',
                                'otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf'))
v = pymupdf.open(os.path.join(P, 'otlobny-emaar_project-proposal_mofa_ar_v05.pdf'))
pages = [p for p in range(1, 27) if p != 12]


def r(d, i, dpi=110):
    pix = d[i].get_pixmap(dpi=dpi); return Image.frombytes('RGB', (pix.width, pix.height), pix.samples)


pairs = []
for i, sp in enumerate(pages):
    a = r(src, sp - 1); b = r(v, i)
    Image.blend(a, b, 0.5).save(os.path.join(H, f'overlay_p{i + 1:02d}.png'))
    b.save(os.path.join(H, f'v05_p{i + 1:02d}.png'))
    pairs.append((sp, i + 1, a, b))
w, h = 560, 388
for s in range(0, len(pairs), 6):
    grp = pairs[s:s + 6]
    S = Image.new('RGB', (2 * w + 30, len(grp) * (h + 24)), (200, 200, 205)); d = ImageDraw.Draw(S)
    for j, (sp, vp, a, b) in enumerate(grp):
        y = j * (h + 24)
        S.paste(a.resize((w, h)), (0, y)); S.paste(b.resize((w, h)), (w + 30, y))
        d.text((4, y + h + 4), f'SOURCE p{sp}', fill=(0, 0, 0)); d.text((w + 34, y + h + 4), f'v05 p{vp}', fill=(0, 0, 0))
    S.save(os.path.join(H, f'side-by-side_source-vs-v05_{s // 6 + 1}.png'))
print('ok', len(pairs))
