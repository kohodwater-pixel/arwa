"""Re-skin the client's «شركاء نجاح» deck in the Ahmed Emaar Holding identity.
Visual changes only: colours, fonts, decorative shapes, logo. Run: python3 build_v01.py"""
import re, struct, io
from pathlib import Path
from lxml import etree
from PIL import Image
import cairosvg
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from pptx import Presentation
from pptx.util import Pt
from pptx.opc.package import Part

W = Path(__file__).resolve().parent; OUT = W.parent; C = OUT.parent.parent; REPO = C.parent.parent
SRC = C/'_originals/presentation_partners-success_client_2026-12-29.pptx'
DST = OUT/'ahmed-emaar-holding_presentation_partners-success_ar_v01.pptx'
LOGO = C/'04-identity/02-logo'
NAVY, GOLD, WHITE, PANEL = '102232', 'D4A95F', 'FFFFFF', '1C3549'
LIGHT, RULE, GREY = 'F6F7F8', 'D9DEE3', '46586A'
BASE = {'12272C': NAVY, 'FFCB52': GOLD, 'FF5C3D': GOLD, 'F1F5F4': LIGHT, 'FBFDFC': WHITE, 'CBD8D5': RULE, '48605F': GREY,
        '4A5B5E': GREY, 'DBE0E0': RULE}
A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'; Pn = '{http://schemas.openxmlformats.org/presentationml/2006/main}'

# ---------- fonts: static instances from the repo's variable files, wrapped as EOT for embedding ----------
def static(var, fam, wght, style, extra):
    f = TTFont(var); f = instancer.instantiateVariableFont(f, {'wght': wght, **extra})
    n = f['name']
    for i in (16, 17, 21, 22, 25): n.removeNames(nameID=i)
    full = fam if style == 'Regular' else f'{fam} {style}'
    for i, v in ((1, fam), (2, style), (3, f'{fam}-{style}-static'), (4, full), (6, f'{fam}-{style}')):
        n.removeNames(nameID=i); n.setName(v, i, 3, 1, 0x409)
    o = f['OS/2']; o.usWeightClass = wght; b = wght >= 700
    o.fsSelection = (o.fsSelection & ~0x61) | (0x20 if b else 0x40); f['head'].macStyle = 1 if b else 0
    if 'STAT' in f: del f['STAT']
    p = OUT/f'fonts/{fam}-{style}.ttf'; f.save(p); return p

def eot(path):
    d = path.read_bytes(); f = TTFont(path); o = f['OS/2']; pn = o.panose; n = f['name']
    assert o.fsType == 0
    pan = bytes([pn.bFamilyType, pn.bSerifStyle, pn.bWeight, pn.bProportion, pn.bContrast, pn.bStrokeVariation,
                 pn.bArmStyle, pn.bLetterForm, pn.bMidline, pn.bXHeight])
    h = struct.pack('<III', len(d), 0x20002, 0) + pan + bytes([1, 0]) + struct.pack('<IHH', o.usWeightClass, 0, 0x504C)
    h += struct.pack('<4I', o.ulUnicodeRange1, o.ulUnicodeRange2, o.ulUnicodeRange3, o.ulUnicodeRange4)
    h += struct.pack('<3I', getattr(o, 'ulCodePageRange1', 0), getattr(o, 'ulCodePageRange2', 0), f['head'].checkSumAdjustment)
    h += bytes(16)
    for i in (1, 2, 5, 4):
        s = str(n.getName(i, 3, 1, 0x409)).encode('utf-16le'); h += bytes(2) + struct.pack('<H', len(s)) + s
    h += bytes(2) + struct.pack('<H', 0)                      # root string
    h += struct.pack('<II', 0x50475342, 0) + bytes(2) + struct.pack('<H', 0) + struct.pack('<II', 0, 0)  # v2.2 tail
    return struct.pack('<I', len(h) + 4 + len(d)) + h + d

F = REPO/'assets/fonts'
cv = F/'cairo/Cairo[slnt,wght].ttf'
fonts = [static(cv, 'Cairo', 400, 'Regular', {'slnt': 0}), static(cv, 'Cairo', 700, 'Bold', {'slnt': 0})]
(OUT/'fonts/Cairo-OFL.txt').write_bytes((F/'cairo/OFL.txt').read_bytes())

# ---------- logo: the provisional files as they are ----------
def png(name, w):
    b = cairosvg.svg2png(url=str(LOGO/f'ahmed-emaar-holding_logo_{name}_ar-en_v02.svg'), output_width=w)
    p = W/f'{name}_{w}.png'; p.write_bytes(b); return str(p)
CLEAR, CHIP = png('provisional-trace', 1800), png('provisional-trace-on-navy', 1200)

def recolour(el, m):
    for c in el.iter(A+'srgbClr'):
        c.set('val', m.get(c.get('val'), c.get('val')))
def refont(el):
    for t in el.iter(A+'latin', A+'ea', A+'cs'):
        if t.get('typeface') in ('Alexandria', 'Almarai'): t.set('typeface', 'Cairo')
def border(shape, col=GOLD, w=1):
    shape.line.color.rgb = __import__('pptx').dml.color.RGBColor.from_string(col); shape.line.width = Pt(w)
def logo(slide, path, x, y, w, rounded=False):
    p = slide.shapes.add_picture(path, Pt(x), Pt(y), width=Pt(w)); p.name = 'Logo'
    p._element.nvPicPr.cNvPr.set('descr', 'أحمد إعمار القابضة')
    return p

prs = Presentation(SRC); S = list(prs.slides)
def by(sl, name): return next(s for s in sl.shapes if s.name == name)
def text_col(shape, col): recolour(shape._element, {k: col for k in BASE})

for i, sl in enumerate(S, 1):
    e = sl._element
    if i in (1, 9): recolour(e.find(f'.//{Pn}bg'), {'FF5C3D': NAVY})
    if i == 5:
        recolour(e, {'F1F5F4': WHITE})
    if i == 1:
        for n, c in (('Text 2', WHITE), ('Text 3', GOLD), ('Text 4', WHITE)): text_col(by(sl, n), c)
        g = by(sl, 'Group 0'); circle, tri = list(g.shapes)
        recolour(circle._element, {'12272C': PANEL}); border(circle, w=1.5)
        g._element.remove(tri._element)                       # play triangle -> logo, same place
        logo(sl, CLEAR, 32, 205, 254)
    elif i == 9:
        for n, c in (('Text 0', WHITE), ('Text 10', WHITE), ('Text 11', WHITE)): text_col(by(sl, n), c)
        for n in ('Shape 1', 'Shape 4', 'Shape 7'):
            recolour(by(sl, n)._element, {'12272C': PANEL}); border(by(sl, n))
        logo(sl, CLEAR, 58, 62, 184)
    if i == 8:                                                # table header: gold lettering on navy
        for c in by(sl, 'Table 0').table.rows[0].cells: recolour(c._tc.txBody, {'F1F5F4': GOLD})
    recolour(e, BASE); refont(e)
    if i == 5: logo(sl, CLEAR, 60, 51, 88)
    elif i not in (1, 9): logo(sl, CHIP, 64, 51, 88)
# Phone number stays in Cairo: Inter's metrics put it on a different baseline from the name beside it

# ---------- fit to Cairo's taller metrics (positions and text sizes unchanged) ----------
def pct_spacing(el):                                          # exact line height -> font line height, one-line text only
    for ls in el.iter(A+'lnSpc'):
        for c in list(ls): ls.remove(c)
        etree.SubElement(ls, A+'spcPct').set('val', '100000')
tbl = by(S[7], 'Table 0')._element; pct_spacing(tbl)
for tc in tbl.iter(A+'tcPr'): tc.set('marT', '63500'); tc.set('marB', '63500')
by(S[4], 'Text 1')._element.find('.//'+A+'bodyPr').set('lIns', str(50*12700))   # keeps the source's line break
ph = by(S[8], 'Text 11')._element                              # phone: left edge on the 64 pt margin, as in the source
ph.find('.//'+A+'pPr').set('algn', 'l'); ph.find('.//'+A+'bodyPr').set('lIns', str(812800-346393))
for sl in S:
    for c in sl._element.iter(A+'buChar'):
        f = etree.Element(A+'buFont'); f.set('typeface', 'Cairo'); c.addprevious(f)

# ---------- master, layouts, theme, notes ----------
m = prs.slide_master
for part_el in [m._element] + [l._element for l in m.slide_layouts]: recolour(part_el, BASE); refont(part_el)
th = next(r.target_part for r in m.part.rels.values() if r.reltype.endswith('/theme'))
t = th.blob.decode('utf8')
for k, v in {**BASE, '9AA0A6': '8C99A6', '6B797C': '6A7A8A'}.items(): t = t.replace(f'val="{k}"', f'val="{v}"')
for a in ('Alexandria', 'Almarai'): t = t.replace(f'typeface="{a}"', 'typeface="Cairo"')
for tag in ('majorFont', 'minorFont'):
    t = re.sub(rf'(<a:{tag}>.*?<a:cs typeface=")(")', r'\1Cairo\2', t, count=1, flags=re.S)
t = t.replace('script="Arab" typeface="Times New Roman"', 'script="Arab" typeface="Cairo"').replace('script="Arab" typeface="Arial"', 'script="Arab" typeface="Cairo"')
th._blob = t.encode('utf8')

# ---------- embedded fonts ----------
pe = prs.part._element
ef = list(pe.iter(Pn+'embeddedFont')); ef[0].find(Pn+'font').set('typeface', 'Cairo'); ef[1].getparent().remove(ef[1])
for rid in ('rId18', 'rId19'): prs.part.rels.pop(rid)
for rid, p in zip(('rId16', 'rId17'), fonts): prs.part.related_part(rid)._blob = eot(p)
lst = pe.find(Pn+'notesMasterIdLst')                           # schema order: masters, notes master, slides
pe.remove(lst); pe.find(Pn+'sldMasterIdLst').addnext(lst)
prs.core_properties.comments = 'Embedded font: Cairo, SIL Open Font License 1.1. http://scripts.sil.org/OFL'
prs.save(DST)
