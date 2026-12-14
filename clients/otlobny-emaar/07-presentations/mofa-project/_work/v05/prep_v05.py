"""v05 preparation: faithful copy of the client's source deck.

1. Edited raster assets (old logo painted out of two baked images; building
   crop for the p14 frame; OTLOBNY wordmark placed on the front-view garments).
2. One background SVG per kept source page: the source page itself with ALL text
   removed and only the elements the client asked to change removed/replaced.
   Everything else (shapes, colours, pattern, icons, photos) is the source's own
   artwork, so positions coincide by construction.
"""
import os, sys, io
import numpy as np
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(PROJ, '..', '..', '_originals', 'client-uploads_2026-12-14',
                   'otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf')
IMG = os.path.join(HERE, 'img'); os.makedirs(IMG, exist_ok=True)
BG = os.path.join(PROJ, 'assets', 'v05'); os.makedirs(BG, exist_ok=True)
sys.path.insert(0, os.path.join(HERE, '..'))
import uniform_logo_v01 as UL  # place(): wordmark with fabric shading

doc = pymupdf.open(SRC)


def pix_rgba(xref):
    info = [i for p in doc for i in p.get_images(full=True) if i[0] == xref][0]
    pix = pymupdf.Pixmap(doc, xref)
    if pix.alpha: pix = pymupdf.Pixmap(pix, 0)
    if pix.n > 3: pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if info[1]: pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(doc, info[1]))
    im = Image.frombytes('RGBA' if pix.alpha else 'RGB', (pix.width, pix.height), pix.samples)
    return im.convert('RGBA')


def flat(im):
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return bg.convert('RGB')


# ---------------------------------------------------------------- 1. assets
# cover white band (x6): old logo with old descriptor painted out (white, alpha kept)
im = pix_rgba(6); a = np.array(im); a[125:310, 715:1130, :3] = 255; Image.fromarray(a).save(f'{IMG}/x6_band_no-old-logo.png')
# bullet pill (x377): old logo inside the white chip painted out
im = pix_rgba(377); a = np.array(im); a[9:85, 18:238, :3] = 255; Image.fromarray(a).save(f'{IMG}/x377_pill_no-old-logo.png')
# p14 frame (x290 placed in 409.0 x 258.0 pt): client's building photo, crop to the frame's
# aspect, showing the sign and the upper facade (no distortion)
ph = Image.open(os.path.join(PROJ, 'assets', 'img', 'photo_mofa-building-facade.jpg')).convert('RGB')
asp = 409.0 / 258.0; W = ph.width; H = round(W / asp); top = 120
ph.crop((0, top, W, top + H)).save(f'{IMG}/x290_mofa-building_crop.jpg', quality=93)
# garments: wordmark on the wearer's right chest (viewer's left), front view only
UL.WORK = os.path.join(PROJ, '_work', 'uniform-logo') + '/'
def garment(xref, ver, cx, cy, w, scale=1, blur=0.6, op=0.94, name=''):
    base = flat(pix_rgba(xref))
    if scale > 1: base = base.resize((base.width * scale, base.height * scale), Image.LANCZOS)
    out, box = UL.place(base, ver, cx * scale, cy * scale, w * scale, blur=blur, opacity=op)
    out.save(f'{IMG}/x{xref}_{name}_logo.png'); UL.before_after(base, out, box, f'v05_{name}', pad=40, scale=3)
garment(414, 'white', 90, 102, 40, scale=1, blur=0.6, name='p19-technician')
garment(432, 'white', 68, 50, 13, scale=3, blur=0.9, op=0.9, name='p20-technician')
garment(438, 'white', 65, 128, 21, scale=2, blur=0.8, op=0.92, name='p21-technician')
garment(495, 'colour', 115, 100, 38, scale=1, blur=0.7, name='p26-female')

# ---------------------------------------------------------------- 2. backgrounds
REPL = {  # xref -> replacement image (same placement on every page that uses it)
    6: f'{IMG}/x6_band_no-old-logo.png', 377: f'{IMG}/x377_pill_no-old-logo.png',
    290: f'{IMG}/x290_mofa-building_crop.jpg',
    381: os.path.join(PROJ, 'assets', 'img', 'uniform_cleaner-male_front_logo.png'),
    444: os.path.join(PROJ, 'assets', 'img', 'uniform_technician_front_logo.png'),
    414: f'{IMG}/x414_p19-technician_logo.png', 432: f'{IMG}/x432_p20-technician_logo.png',
    438: f'{IMG}/x438_p21-technician_logo.png', 495: f'{IMG}/x495_p26-female_logo.png',
}
DELETE = {  # images removed (replaced by overlays in the HTML)
    96, 98, 129, 131, 137, 204, 239, 241, 379,          # old OTLOBNY header logo + its overlay piece
    100, 488, 65,                                        # Fakeeh logo (headers, cover)
    21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61,  # cover English line "OTLOBNY Mantinance & Cleaning Co." (glyph images)
    395, 375,                                            # Fakeeh chip in the uniform bullets
    453, 470, 464, 480,                                  # Fakeeh mark / old OTLOBNY wordmark on the illustrated garments
    253, 255,                                            # p13 old org-chart count dots
    486, 487,                                            # p25 old female samples (replaced by the client's new image)
}
REGIONS = {  # page -> vector areas removed (only drawings fully inside are removed)
    7: [(45, 284, 742, 500)],                 # mechanical maintenance block (client: delete)
    11: [(60, 120, 730, 480)],                # old staff tables (redrawn with the client's list)
    13: [(0, 150, 780, 540)],                 # old org chart (redrawn with the client's roles)
    14: [(505, 305, 730, 395.5)],             # 3rd pill + arrow (re-drawn lower: see build)
    25: [(50, 120, 330, 475)],                # two image frames -> one frame for the single new image
}
for p in range(18, 27):
    REGIONS.setdefault(p, []).append((360.2, 342.8, 442.2, 372.4))   # Fakeeh chip glyphs (white box kept)

SKIP = {12}  # source p12 (second staff table): no content for it

def remove_draws(doc, xrefs):
    # strip the '/Name Do' operator that paints each image, in the page or form stream that draws it
    import re as _re
    done = 0
    for pg in doc:
        for im in pg.get_images(full=True):
            if im[0] not in xrefs: continue
            name, ref = im[7], im[9]
            streams = [ref] if ref else pg.get_contents()
            for sx in streams:
                st = doc.xref_stream(sx)
                new = _re.sub(rb'/' + _re.escape(name.encode()) + rb'\s+Do\b', b'', st)
                if new != st: doc.update_stream(sx, new); done += 1
    return done
print('image draws removed:', remove_draws(doc, DELETE))
for x, f in REPL.items():
    for pg in doc:
        if any(i[0] == x for i in pg.get_images(full=True)):
            pg.replace_image(x, filename=f); break

for pn, pg in enumerate(doc, 1):
    if pn in SKIP: continue
    pg.add_redact_annot(pg.rect, fill=False)
    pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                        text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    if pn == 1:  # cover: old English line (glyph images) -> remove the images themselves
        pg.add_redact_annot(pymupdf.Rect(500, 52, 722, 66), fill=False)
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                            text=pymupdf.PDF_REDACT_TEXT_NONE)
    for r in REGIONS.get(pn, []):
        pg.add_redact_annot(pymupdf.Rect(r), fill=False)
        pg.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                            graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
                            text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    svg = pg.get_svg_image(text_as_path=False)
    open(f'{BG}/bg_p{pn:02d}.svg', 'w').write(svg)
    pg.get_pixmap(dpi=60).save(os.path.join(HERE, f'bgcheck_p{pn:02d}.png'))
doc.save(os.path.join(HERE, 'v05_backgrounds.pdf'), garbage=3, deflate=True)
print('done')
