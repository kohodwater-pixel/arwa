#!/usr/bin/env python3
"""labih-fast-logistics — company profile v03 = v02 + Our Fleet page (p9, client fleet visual 2026-12-14), pages after it renumbered; v02 untouched. --- v02: v01 + Contact page (p11), contents stop 11, city line on back cover (client contact details 2026-12-14). v01 files untouched. (screen, A4 landscape 297x210 mm, Arabic primary + English).

Writes:
  06-profiles/labih-fast-logistics_company-profile_screen_ar-en_v01.html   (editable source; assets linked from assets/)
  06-profiles/assets/icons/*.svg                                            (original icon set, one stroke style)
Run:     python3 06-profiles/_work/build_profile_v01.py
Export:  node scripts/html2pdf.cjs <html> <pdf> --size 297x210mm

Copy: every line is listed and tagged in 06-profiles/content-outline.md. No company facts were supplied beyond the logo,
the field (orders and parcels delivery), the platforms/partners and their grouping; nothing else is stated.
Visual system: 04-identity/03-system/tokens.json (colours sampled from the logo; slant 20°; three speed lines).
"""
from pathlib import Path
from PIL import Image
import math, html

BASE = Path(__file__).resolve().parent.parent            # 06-profiles/
OUT = BASE / 'labih-fast-logistics_company-profile_screen_ar-en_v03.html'
ICON_DIR = BASE / 'assets/icons'

# ------------------------------------------------------------------ tokens
BLUE, GREEN, NAVY, GREY = '#0651A8', '#0DA647', '#07143A', '#565656'
B050, B100, B200, B400, G100, N800 = '#EEF3FA', '#DCE7F5', '#B4CBEA', '#4F86C9', '#DDF3E5', '#0B1F55'
T = math.tan(math.radians(20))                           # the wordmark's slant
W, H = 297, 210

# ------------------------------------------------------------------ logo (working extraction; native px boxes in the supplied 1254x860 raster)
FULL = (121, 147, 1103, 814)          # x0, y0, x1, y1
WORD = (121, 147, 1103, 558)
TEXT = (194, 586, 1068, 814)
def logo_full(x, y, w, white=False):
    fw, fh = FULL[2] - FULL[0], FULL[3] - FULL[1]
    s = w / fw
    ww = (WORD[2] - WORD[0]) * s
    tx, ty, tw = (TEXT[0] - FULL[0]) * s, (TEXT[1] - FULL[1]) * s, (TEXT[2] - TEXT[0]) * s
    return (f'<div class="logo" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{w:.2f}mm;height:{fh*s:.2f}mm">'
            f'<img src="assets/logo/labih_wordmark_working-trace_v01.svg" style="left:0;top:0;width:{ww:.2f}mm" alt="لبيه">'
            f'<img src="assets/logo/labih_logo-text_working-extraction_transparent_v01.png" style="left:{tx:.2f}mm;top:{ty:.2f}mm;width:{tw:.2f}mm" alt="شركة لبيه السريع التجارية — LABIH FAST LOGISTICS">'
            f'</div>')
def logo_h(w):  return w * (FULL[3] - FULL[1]) / (FULL[2] - FULL[0])
def wordmark(x, y, w, white=False):
    f = 'labih_wordmark_working-trace_white_v01.svg' if white else 'labih_wordmark_working-trace_v01.svg'
    return f'<img class="a" src="assets/logo/{f}" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{w:.2f}mm" alt="لبيه">'

# ------------------------------------------------------------------ motif: three speed lines (blue, green, blue), roots on the 20° slant, tails left
def speed_lines(xr, yc, L, t, gap, cols=(BLUE, GREEN, BLUE), op=1.0):
    """xr = root x of the middle line, yc = its centre y, L = length of the middle line, t = root thickness."""
    out = []
    for i, (rel, c) in enumerate(zip((0.76, 1.0, 0.91), cols)):
        y = yc + (i - 1) * gap
        x_root = xr + (yc - y) * T                     # higher lines sit further right, on the slant
        l = L * rel
        tail = (x_root - l, y + t * 0.22)
        rt = (x_root + t * 0.5 * T, y - t / 2)
        rb = (x_root - t * 0.5 * T, y + t / 2)
        out.append(f'<path fill="{c}" opacity="{op}" d="M{tail[0]:.2f},{tail[1]:.2f} '
                   f'C{tail[0]+l*0.45:.2f},{y - t*0.18:.2f} {rt[0]-l*0.25:.2f},{rt[1]:.2f} {rt[0]:.2f},{rt[1]:.2f} '
                   f'L{rb[0]:.2f},{rb[1]:.2f} C{rb[0]-l*0.3:.2f},{rb[1]:.2f} {tail[0]+l*0.4:.2f},{y + t*0.42:.2f} {tail[0]:.2f},{tail[1]:.2f}Z"/>')
    return ''.join(out)

def slant_poly(x_top_l, x_top_r, y0, y1):
    """parallelogram with both side edges on the 20° slant (top shifted right)."""
    d = (y1 - y0) * T
    return f'{x_top_l:.2f},{y0} {x_top_r:.2f},{y0} {x_top_r-d:.2f},{y1} {x_top_l-d:.2f},{y1}'

# ------------------------------------------------------------------ pins and route
def pin_drop(x, y, s=1.0, fill=BLUE, dot='#FFFFFF'):
    """tip at (x, y)."""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path fill="{fill}" d="M0,0 C-1.2,-2.6 -5.2,-6.4 -5.2,-10.4 '
            f'A5.2,5.2 0 0 1 5.2,-10.4 C5.2,-6.4 1.2,-2.6 0,0Z"/><circle cx="0" cy="-10.4" r="2.1" fill="{dot}"/></g>')
def pin_pick(x, y, s=1.0, ring=GREEN, fill='#FFFFFF'):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle r="3.6" fill="{fill}" stroke="{ring}" stroke-width="1.8"/><circle r="1.3" fill="{ring}"/></g>'
def route(d, col=BLUE, w=1.1, dash='0.1 2.6', op=1):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{dash}" opacity="{op}"/>'

def city(x0, y0, x1, y1, fill, seed=3, street=3.2, r=1.6, op=1):
    """abstract street blocks (no real place): deterministic irregular grid."""
    import random
    rnd = random.Random(seed)
    xs, x = [x0], x0
    while x < x1:
        x += rnd.choice([14, 18, 22, 26]); xs.append(min(x, x1))
    ys, y = [y0], y0
    while y < y1:
        y += rnd.choice([12, 16, 20]); ys.append(min(y, y1))
    out = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            if rnd.random() < 0.12: continue                      # open squares
            bx, by, bw, bh = xs[i] + street / 2, ys[j] + street / 2, xs[i + 1] - xs[i] - street, ys[j + 1] - ys[j] - street
            if bw < 3 or bh < 3: continue
            if rnd.random() < 0.25 and bw > 12:                    # split block
                h1 = bw * rnd.choice([0.4, 0.55])
                out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{h1-street/2:.1f}" height="{bh:.1f}" rx="{r}"/>')
                out.append(f'<rect x="{bx+h1+street/2:.1f}" y="{by:.1f}" width="{bw-h1-street/2:.1f}" height="{bh:.1f}" rx="{r}"/>')
            else:
                out.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{r}"/>')
    return f'<g fill="{fill}" opacity="{op}">{"".join(out)}</g>'

# ------------------------------------------------------------------ icon set (48 grid, stroke 2.4, round caps/joins; navy + one green accent)
ICONS = {
 'scooter': ('<circle cx="12" cy="35" r="5"/><circle cx="37" cy="35" r="5"/>'
             '<path d="M6 31c0-5 3.6-8 8.5-8H23l4 8h5"/><path d="M32 31l3-14"/><path d="M31.5 16.5h6"/><path d="M17 35h15"/>',
             '<path d="M7 10h12v10H7z"/>'),
 'van':     ('<path d="M4 32V17a3 3 0 0 1 3-3h21v18"/><path d="M28 20h7.5l6.5 7v5h-3"/><path d="M4 32h4.5M17.5 32h13"/>'
             '<circle cx="13" cy="33" r="3.8"/><circle cx="35" cy="33" r="3.8"/>',
             '<path d="M8 25h15"/>'),
 'parcel':  ('<path d="M24 6l16 8v20l-16 8-16-8V14z"/><path d="M8 14l16 8 16-8"/><path d="M24 22v20"/>',
             '<path d="M16 10l16 8v6"/>'),
 'bag':     ('<path d="M11 17h26l-2 24H13z"/><path d="M18.5 17v-3a5.5 5.5 0 0 1 11 0v3"/>',
             '<path d="M18.5 29l4 4 7-8"/>'),
 'pin':     ('<path d="M24 42s13-12.5 13-23a13 13 0 0 0-26 0c0 10.5 13 23 13 23z"/>',
             '<circle cx="24" cy="19" r="4.5"/>'),
 'clock':   ('<circle cx="26" cy="25" r="15"/><path d="M26 16v9l6 4"/>',
             '<path d="M4 18h6M2 25h8M4 32h6"/>'),
 'shield':  ('<path d="M24 6l14 5v11c0 9-6 16-14 20-8-4-14-11-14-20V11z"/>',
             '<path d="M18 24l4.5 4.5L31 20"/>'),
 'phone':   ('<rect x="14" y="5" width="20" height="38" rx="3.5"/><path d="M21 38.5h6"/>',
             '<path d="M19.5 31c0-6 9-5 9-11.5"/><circle cx="28.5" cy="15.5" r="1.6"/>'),
 'handover':('<path d="M5 29h6.5c2.5 0 4 1.6 6.5 1.6h8a2.4 2.4 0 0 1 0 4.8h-7"/><path d="M11.5 29v12H5"/>'
             '<path d="M26 35.4l9.5-4.6a2.6 2.6 0 0 1 2.8 4.3L28 41.5H11.5"/>',
             '<path d="M21 8h14v12H21z"/><path d="M28 8v5"/>'),
 'mail':    ('<rect x="6" y="11" width="36" height="26" rx="3.5"/>',
             '<path d="M8 14l16 12 16-12"/>'),
 'check':   ('<circle cx="24" cy="24" r="16"/>',
             '<path d="M17 24.5l5 5 9.5-10"/>'),
}
def icon_svg(name, col=NAVY, acc=GREEN, sw=2.4):
    base, accent = ICONS[name]
    return (f'<svg viewBox="0 0 48 48" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<g stroke="{col}" stroke-width="{sw}">{base}</g><g stroke="{acc}" stroke-width="{sw}">{accent}</g></svg>')
def icon(name, x, y, size, col=NAVY, acc=GREEN, cls='a'):
    return f'<div class="{cls}" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{size}mm;height:{size}mm">{icon_svg(name, col, acc)}</div>'

ICON_DIR.mkdir(parents=True, exist_ok=True)
for n in ICONS:
    (ICON_DIR / f'labih_icon_{n}_v01.svg').write_text(icon_svg(n).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" ', 1) + '\n')

# ------------------------------------------------------------------ illustrations (flat vector, brand colours; vehicles carry no logo)
def ill_scooter(body=BLUE, dark=NAVY, tint=B200, box=GREEN, light='#FFFFFF'):
    """scooter with courier and delivery box, facing right; local box 0..200 x 0..140."""
    return f'''
<ellipse cx="106" cy="134" rx="84" ry="4.5" fill="{dark}" opacity=".12"/>
<rect x="14" y="20" width="56" height="44" rx="5" fill="{box}"/>
<rect x="14" y="20" width="56" height="9" rx="4" fill="{dark}" opacity=".18"/>
<path d="M36 40h12M36 46h7" stroke="{light}" stroke-width="3" stroke-linecap="round"/>
<path d="M24 104c0-22 16-34 42-34h38c7 0 9 6 6 12l-8 22z" fill="{body}"/>
<path d="M92 98h50l5 8H88z" fill="{dark}"/>
<path d="M134 106c4-24 10-44 18-60l11 2c-7 18-11 38-12 58z" fill="{body}"/>
<path d="M138 100c4-10 12-14 23-14 12 0 20 6 23 14h-8c-3-5-8-7-15-7-8 0-12 3-15 7z" fill="{dark}"/>
<path d="M144 44h28" stroke="{dark}" stroke-width="5" stroke-linecap="round"/>
<circle cx="168" cy="58" r="4.5" fill="{light}" opacity=".9"/>
<path d="M58 62h46c5 0 5 8 0 8H58c-5 0-5-8 0-8z" fill="{dark}"/>
<path d="M84 64l14-34c3-7 14-9 19-3l4 6-16 36z" fill="{dark}"/>
<path d="M112 34l36 12" stroke="{dark}" stroke-width="8.5" stroke-linecap="round"/>
<path d="M90 68l30 6 2 24" stroke="{dark}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M114 100h16" stroke="{dark}" stroke-width="7" stroke-linecap="round"/>
<circle cx="124" cy="17" r="14" fill="{body}"/>
<path d="M124 10h12a4 4 0 0 1 0 8h-10z" fill="{tint}"/>
<circle cx="56" cy="112" r="21" fill="{dark}"/><circle cx="56" cy="112" r="9" fill="{tint}"/><circle cx="56" cy="112" r="3.2" fill="{dark}"/>
<circle cx="161" cy="112" r="21" fill="{dark}"/><circle cx="161" cy="112" r="9" fill="{tint}"/><circle cx="161" cy="112" r="3.2" fill="{dark}"/>'''

def ill_van(body='#FFFFFF', dark=NAVY, tint=B200, stripe=GREEN, blue=BLUE):
    """delivery van, facing right; local box 0..220 x 0..120 (no logo on the vehicle)."""
    return f'''
<ellipse cx="112" cy="114" rx="104" ry="4.5" fill="{dark}" opacity=".14"/>
<rect x="8" y="14" width="146" height="84" rx="9" fill="{body}"/>
<path d="M150 30h30c8 0 14 5 18 12l14 26c2 4 3 8 3 12v18H150z" fill="{body}"/>
<path d="M162 40h18c4 0 7 2 9 6l10 20h-37z" fill="{tint}"/>
<rect x="8" y="66" width="207" height="7" fill="{stripe}"/>
<rect x="8" y="76" width="207" height="3" fill="{blue}"/>
<path d="M154 14v84" stroke="{dark}" stroke-opacity=".12" stroke-width="2"/>
<rect x="166" y="82" width="10" height="3" rx="1.5" fill="{dark}" opacity=".35"/>
<path d="M208 84h8v10h-8z" fill="{dark}" opacity=".25"/>
<rect x="210" y="58" width="6" height="6" rx="2" fill="#FFE7A3"/>
<circle cx="50" cy="98" r="16" fill="{dark}"/><circle cx="50" cy="98" r="7" fill="{tint}"/><circle cx="50" cy="98" r="2.5" fill="{dark}"/>
<circle cx="180" cy="98" r="16" fill="{dark}"/><circle cx="180" cy="98" r="7" fill="{tint}"/><circle cx="180" cy="98" r="2.5" fill="{dark}"/>'''

def iso_box(cx, cy, w, d, h, top=B100, left=B200, right=B400, tape=GREEN):
    """isometric parcel; (cx, cy) = bottom front corner."""
    c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
    p = lambda x, y, z: (cx + (x - y) * c, cy - z - (x + y) * s)
    def poly(pts, f): return f'<polygon points="{" ".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="{f}"/>'
    o = poly([p(0, 0, 0), p(w, 0, 0), p(w, 0, h), p(0, 0, h)], right)
    o += poly([p(0, 0, 0), p(0, d, 0), p(0, d, h), p(0, 0, h)], left)
    o += poly([p(0, 0, h), p(w, 0, h), p(w, d, h), p(0, d, h)], top)
    tw = min(w, d) * 0.16                                     # tape across the top and down the front
    o += poly([p(w/2 - tw/2, 0, h), p(w/2 + tw/2, 0, h), p(w/2 + tw/2, d, h), p(w/2 - tw/2, d, h)], tape)
    o += poly([p(w/2 - tw/2, 0, h), p(w/2 + tw/2, 0, h), p(w/2 + tw/2, 0, h*0.62), p(w/2 - tw/2, 0, h*0.62)], tape)
    return o

def ill_parcels():
    """stack of three parcels; local box approx 0..120 x 0..110."""
    return (f'<ellipse cx="60" cy="104" rx="56" ry="4" fill="{NAVY}" opacity=".12"/>'
            + iso_box(44, 104, 38, 30, 30) + iso_box(88, 98, 24, 20, 20, top=B050, left=B100, right=B200)
            + iso_box(52, 68, 26, 22, 22, top=B050, left=B100, right=B200))

def ill_phone():
    """phone showing a live route (pickup -> courier -> drop); local 0..70 x 0..140, upright (rotate when placing)."""
    blocks = city(4, 4, 66, 136, B100, seed=17, street=3.4, r=1.4)
    return f'''
<rect x="-3" y="4" width="70" height="140" rx="11" fill="{NAVY}" opacity=".25"/>
<rect width="70" height="140" rx="11" fill="{NAVY}"/>
<clipPath id="phscr"><rect x="4" y="4" width="62" height="132" rx="8"/></clipPath>
<g clip-path="url(#phscr)"><rect x="4" y="4" width="62" height="132" fill="{B050}"/>{blocks}
{route('M14,104 H30 Q34,104 34,100 V70 Q34,66 38,66 H52 Q56,66 56,62 V36', BLUE, 2.0, '0.1 3.6')}
{pin_pick(14, 104, 0.95)}{pin_drop(56, 34, 1.05, GREEN, '#FFFFFF')}
<circle cx="34" cy="84" r="7.5" fill="{BLUE}" opacity=".18"/><circle cx="34" cy="84" r="4.2" fill="{BLUE}" stroke="#fff" stroke-width="1.4"/>
<path d="M4,114 Q4,110 8,110 H62 Q66,110 66,114 V136 H4Z" fill="#fff"/>
<circle cx="13" cy="120" r="3.6" fill="{BLUE}"/>
<rect x="20" y="117.6" width="26" height="2.2" rx="1.1" fill="{B200}"/><rect x="20" y="121.6" width="16" height="1.8" rx=".9" fill="{B100}"/>
<rect x="10" y="128" width="50" height="2.6" rx="1.3" fill="{B100}"/><rect x="10" y="128" width="32" height="2.6" rx="1.3" fill="{GREEN}"/>
</g>
<rect x="27" y="7.5" width="16" height="3" rx="1.5" fill="{NAVY}"/>'''

def ill_bag():
    """takeaway order bag; local 0..80 x 0..92."""
    return f'''
<ellipse cx="40" cy="89" rx="34" ry="3" fill="#000" opacity=".22"/>
<path d="M28,30 V19 a12,12 0 0 1 24,0 V30" fill="none" stroke="{B200}" stroke-width="3.4" stroke-linecap="round"/>
<polygon points="14,26 66,26 70,87 10,87" fill="#fff"/>
<polygon points="56,26 66,26 70,87 60,87" fill="{B100}"/>
<rect x="14" y="26" width="52" height="5" fill="{B200}"/>
<rect x="21" y="46" width="30" height="25" rx="3.5" fill="{GREEN}"/>
<path d="M28.5,58.5 l5,5 l9,-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'''

def ortho(points, r=4.0):
    """orthogonal polyline with rounded corners."""
    d = f'M{points[0][0]},{points[0][1]}'
    for k in range(1, len(points) - 1):
        (x0, y0), (x1, y1), (x2, y2) = points[k - 1], points[k], points[k + 1]
        def towards(ax, ay, bx, by, dist):
            L = math.hypot(bx - ax, by - ay); return ax + (bx - ax) / L * dist, ay + (by - ay) / L * dist
        a = towards(x1, y1, x0, y0, r); b = towards(x1, y1, x2, y2, r)
        d += f' L{a[0]:.2f},{a[1]:.2f} Q{x1},{y1} {b[0]:.2f},{b[1]:.2f}'
    d += f' L{points[-1][0]},{points[-1][1]}'
    return d

# ------------------------------------------------------------------ copy (every line tagged in content-outline.md)
NAME_AR, NAME_EN = 'لبيه السريع', 'Labih Fast Logistics'
SECTIONS = [  # page, ar, en
    (3, 'من نحن', 'About Us'),
    (4, 'رؤيتنا ورسالتنا', 'Vision and Mission'),
    (5, 'خدماتنا', 'Our Services'),
    (6, 'توصيل الطلبات', 'Order Delivery'),
    (7, 'توصيل الطرود', 'Parcel Delivery'),
    (8, 'كيف نعمل', 'How We Work'),
    (9, 'أسطولنا', 'Our Fleet'),
    (10, 'لماذا لبيه', 'Why Labih'),
    (11, 'المنصات وشركاء النجاح', 'Platforms and Partners'),
    (12, 'تواصل معنا', 'Contact'),
]
TAG_EN = 'Fast transport&nbsp;&nbsp;·&nbsp;&nbsp;Safe services&nbsp;&nbsp;·&nbsp;&nbsp;Delivery you can trust'

# ------------------------------------------------------------------ masters
H1_AR, H1_EN = 30, 21
def chrome(n, ar, en, en_left=18):
    return (f'<div class="a hdr-ar"><span class="hdr-n">{n:02d}</span><span class="dot"></span><span>{ar}</span></div>'
            f'<div class="a hdr-en en" style="left:{en_left}mm">{n:02d}&nbsp;&nbsp;—&nbsp;&nbsp;{html.escape(en.upper())}</div>'
            f'<div class="a ftr-ar"><span class="pg">{n:02d}</span><span>{NAME_AR}&nbsp;·&nbsp;الملف التعريفي</span></div>'
            f'<div class="a ftr-en en" style="left:{en_left}mm">{NAME_EN.upper()}&nbsp;&nbsp;·&nbsp;&nbsp;COMPANY PROFILE</div>')

def title(ar, en, y=26, en_left=18):
    return (f'<h1 class="a t-ar ar" style="right:18mm;top:{y}mm">{ar}</h1>'
            f'<h1 class="a t-en en" style="left:{en_left}mm;top:{y + 2.4:.1f}mm">{en}</h1>')

def svg_layer(content, defs=''):
    return f'<svg class="layer" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><defs>{defs}</defs>{content}</svg>'

def left_panel(edge, fill, inner, pid, strip=True):
    poly = f'0,0 {edge},0 {edge - H*T:.2f},{H} 0,{H}'
    s = f'<polygon points="{poly}" fill="{fill}"/><g clip-path="url(#{pid})">{inner}</g>'
    if strip:
        s += f'<polygon points="{slant_poly(edge + 3, edge + 5.4, 0, H)}" fill="{GREEN}"/>'
    return s, f'<clipPath id="{pid}"><polygon points="{poly}"/></clipPath>'

pages = []

# ================================================================== 01 COVER
cv_edge = 150
inner = (city(-6, -4, 160, 216, '#FFFFFF', seed=11, op=.06)
         + route(ortho([(14, 184), (22, 184), (22, 98), (40, 98)], 5), '#FFFFFF', 1.4, '0.1 3.2', .9)
         + pin_pick(14, 184, 1.4)
         + f'<g transform="translate(34,52) scale(0.36)">{ill_van(body="#FFFFFF", dark=N800, tint=B200)}</g>'
         + speed_lines(32, 72, 30, 3.2, 7.0, cols=('#FFFFFF', GREEN, '#FFFFFF')))
panel, defs = left_panel(cv_edge, NAVY, inner, 'cvclip', strip=False)
panel += (f'<polygon points="{slant_poly(cv_edge + 3.2, cv_edge + 6.4, 0, H)}" fill="{GREEN}"/>'
          f'<polygon points="{slant_poly(cv_edge + 9.6, cv_edge + 11.2, 0, H)}" fill="{BLUE}"/>')
lw = 112
pages.append(f'''<section class="page">{svg_layer(panel, defs)}
{logo_full(166, 30, lw)}
<div class="a cv-title" style="top:{30 + logo_h(lw) + 22:.1f}mm">
  <div class="cv-ar ar">الملف التعريفي</div>
  <div class="cv-en en">Company Profile</div>
  <div class="cv-tag en">{TAG_EN}</div>
</div>
</section>''')

# ================================================================== 02 CONTENTS — the sections as stops on a route
toc_edge = 140
stops = [(22, 172), (66, 172), (66, 140), (26, 140), (26, 108), (84, 108), (84, 76), (44, 76), (44, 48), (96, 48)]
inner = city(-4, -4, 150, 214, B100, seed=5)
art = (f'<polygon points="0,0 {toc_edge},0 {toc_edge - H*T:.2f},{H} 0,{H}" fill="{B050}"/>'
       f'<g clip-path="url(#tcclip)">{inner}</g>'
       + route(ortho(stops, 6), BLUE, 1.3, '0.1 2.8')
       + ''.join(f'<circle cx="{x}" cy="{y}" r="5.6" fill="{GREEN if k == len(stops) - 1 else BLUE}" stroke="#fff" stroke-width=".9"/>'
                 f'<text x="{x}" y="{y + 1.5}" text-anchor="middle" class="svgnum">{SECTIONS[k][0]:02d}</text>'
                 for k, (x, y) in enumerate(stops))
       + route('M96,41.8 V36.5', BLUE, 1.3, '0.1 2.8') + pin_drop(96, 34, 1.35, GREEN, '#FFFFFF'))
rows = ''
y0, step = 49, 13.9
for i, (p, ar, en) in enumerate(SECTIONS):
    y = y0 + i * step
    rows += (f'<div class="a toc-n" style="top:{y:.1f}mm">{p:02d}</div>'
             f'<div class="a toc-ar ar" style="top:{y - 0.6:.1f}mm">{ar}</div>'
             f'<div class="a toc-en en" style="top:{y + 1.4:.1f}mm">{en}</div>'
             f'<div class="a rule" style="left:152mm;right:18mm;top:{y + step - 4.5:.1f}mm"></div>')
pages.append(f'''<section class="page">{svg_layer(art, f'<clipPath id="tcclip"><polygon points="0,0 {toc_edge},0 {toc_edge - H*T:.2f},{H} 0,{H}"/></clipPath>')}
{chrome(2, 'المحتويات', 'Contents', en_left=152)}
{title('المحتويات', 'Contents', en_left=152)}
{rows}
</section>''')

# ================================================================== 03 ABOUT — phone with a live route, leaning on the 20° slant
ab_edge = 132
inner = (city(-6, -4, 140, 214, '#FFFFFF', seed=21, op=.07)
         + f'<g transform="translate(52,114) rotate(20) scale(0.8) translate(-35,-70)">{ill_phone()}</g>'
         + speed_lines(34, 78, 26, 2.6, 6.0, cols=('#FFFFFF', GREEN, '#FFFFFF')))
panel, defs = left_panel(ab_edge, BLUE, inner, 'abclip')
tri = ''
for k, (ic, a_, e_) in enumerate([('clock', 'نقل سريع', 'Fast transport'), ('shield', 'خدمات آمنة', 'Safe services'),
                                  ('handover', 'توصيل بثقة', 'Delivery you can trust')]):
    right = 18 + k * 44.5
    tri += (f'<div class="a tri" style="right:{right}mm;top:134mm">'
            f'<div class="tri-ic">{icon_svg(ic)}</div><div class="tri-ar ar">{a_}</div><div class="tri-en en">{e_}</div></div>')
pages.append(f'''<section class="page">{svg_layer(panel, defs)}{chrome(3, 'من نحن', 'About Us', en_left=150)}
{title('من نحن', 'About Us', en_left=150)}
<div class="a col ar" style="right:18mm;top:54mm;width:60mm">
  <p class="lead-ar">شركة خدمات لوجستية متخصصة في توصيل الطلبات والطرود.</p>
  <p class="body-ar">ننقل طلبات المطاعم والمتاجر، والطرود، من نقطة الاستلام إلى المستلم.</p>
</div>
<div class="a col en" style="left:150mm;top:55.2mm;width:60mm">
  <p class="lead-en">A logistics company specialised in delivering orders and parcels.</p>
  <p class="body-en">We carry restaurant and shop orders, and parcels, from the pickup point to the recipient.</p>
</div>
<div class="a rule" style="left:150mm;right:18mm;top:125mm"></div>
{tri}
</section>''')

# ================================================================== 04 VISION & MISSION
art = (f'<rect x="0" y="112" width="{W}" height="76" fill="{NAVY}"/>'
       f'<rect x="0" y="109.6" width="{W}" height="1.6" fill="{GREEN}"/>'
       + route('M148.5,88 V138', B400, 1.3, '0.1 2.8')
       + f'<circle cx="148.5" cy="76" r="13" fill="{BLUE}"/><circle cx="148.5" cy="150" r="13" fill="{GREEN}"/>'
       + speed_lines(W - 18, 178, 46, 2.2, 4.8, cols=('#FFFFFF', GREEN, '#FFFFFF')))
pages.append(f'''<section class="page">{svg_layer(art)}{chrome(4, 'رؤيتنا ورسالتنا', 'Vision and Mission')}
{title('رؤيتنا ورسالتنا', 'Vision and Mission')}
{icon('pin', 141.5, 69, 14, '#FFFFFF', GREEN)}
{icon('parcel', 141.5, 143, 14, NAVY, '#FFFFFF')}
<div class="a vm ar" style="right:18mm;top:62mm"><h2 class="vm-h-ar">رؤيتنا</h2><p class="vm-ar">أن نكون الخيار الأول لكل من يحتاج توصيلًا سريعًا وآمنًا يُعتمد عليه.</p></div>
<div class="a vm en" style="left:18mm;top:63.4mm"><h2 class="vm-h-en">Our Vision</h2><p class="vm-en">To be the first choice for anyone who needs delivery that is fast, safe and dependable.</p></div>
<div class="a vm ar inv" style="right:18mm;top:134mm"><h2 class="vm-h-ar">رسالتنا</h2><p class="vm-ar">أن نوصل كل طلب وكل طرد من نقطة الاستلام إلى يد المستلم، بسرعة وأمان وعناية.</p></div>
<div class="a vm en inv" style="left:18mm;top:135.4mm"><h2 class="vm-h-en">Our Mission</h2><p class="vm-en">To carry every order and every parcel from pickup to the recipient’s hands, quickly, safely and with care.</p></div>
</section>''')

# ================================================================== 05 SERVICES OVERVIEW
def svc_card(x, ar, en, ar_l, en_l, art, page):
    w, top, hgt, ih = 124, 52, 136, 82
    clip = f'svc{page}'
    return (f'<div class="a card" style="left:{x}mm;top:{top}mm;width:{w}mm;height:{hgt}mm"></div>'
            f'<svg class="a" style="left:{x}mm;top:{top}mm;width:{w}mm;height:{ih}mm" viewBox="0 0 {w} {ih}">'
            f'<defs><clipPath id="{clip}"><path d="M0,0 H{w} V{ih - 16} L{w - 16 / T:.1f},{ih} H0Z"/></clipPath></defs>'
            f'<g clip-path="url(#{clip})"><rect width="{w}" height="{ih}" fill="{NAVY}"/>{city(-4, -4, w + 4, ih + 4, "#FFFFFF", seed=page, op=.06)}{art}</g></svg>'
            f'<div class="a col ar" style="right:{W - x - w + 9}mm;top:{top + ih + 7}mm;width:{w - 18}mm"><h2 class="svc-ar">{ar}</h2><p class="svc-ar-l">{ar_l}</p></div>'
            f'<div class="a col en" style="left:{x + 9}mm;top:{top + ih + 31}mm;width:{w - 40}mm"><h2 class="svc-en">{en}</h2><p class="svc-en-l">{en_l}</p></div>'
            f'<div class="a svc-go" style="left:{x + w - 22}mm;top:{top + ih + 33}mm">{page:02d}</div>')
art_orders = (route(ortho([(12, 66), (40, 66), (40, 19), (100, 19)], 5), '#FFFFFF', 1.1, '0.1 2.6', .85)
              + pin_pick(12, 66, 1.1) + pin_drop(103, 20, 1.2, GREEN, NAVY)
              + f'<g transform="translate(55,22) scale(0.55)">{ill_bag()}</g>'
              + speed_lines(58, 50, 20, 2.0, 4.6, cols=('#FFFFFF', GREEN, '#FFFFFF')))
art_parcels = (route(ortho([(12, 66), (36, 66), (36, 22), (100, 22)], 5), '#FFFFFF', 1.1, '0.1 2.6', .85)
               + pin_pick(12, 66, 1.1) + pin_drop(103, 23, 1.25, GREEN, NAVY)
               + f'<g transform="translate(46,22) scale(0.46)">{ill_parcels()}</g>'
               + speed_lines(54, 56, 18, 2.0, 4.6, cols=('#FFFFFF', GREEN, '#FFFFFF')))
pages.append(f'''<section class="page">{chrome(5, 'خدماتنا', 'Our Services')}
{title('خدماتنا', 'Our Services')}
<div class="a sub-ar ar" style="right:18mm;top:40mm">خدمتان، ووعد واحد.</div>
<div class="a sub-en en" style="left:18mm;top:41mm">Two services, one promise.</div>
{svc_card(155, 'توصيل الطلبات', 'Order Delivery', 'من المطعم أو المتجر إلى العميل.', 'From the restaurant or shop to the customer.', art_orders, 6)}
{svc_card(18, 'توصيل الطرود', 'Parcel Delivery', 'من المرسل إلى المستلم.', 'From the sender to the recipient.', art_parcels, 7)}
</section>''')

# ================================================================== 06 / 07 service pages (shared master)
def service_page(n, ar, en, lead_ar, lead_en, points, inner, bg):
    panel, defs = left_panel(128, bg, city(-6, -4, 140, 214, '#FFFFFF', seed=n * 7, op=.07) + inner, f'sp{n}')
    rows = ''.join(f'<div class="pt"><div class="pt-en en">{pen}</div><div class="pt-ar ar">{par}</div>'
                   f'<div class="pt-ic">{icon_svg(ic)}</div></div>' for ic, par, pen in points)
    return f'''<section class="page">{svg_layer(panel, defs)}{chrome(n, ar, en, en_left=146)}
{title(ar, en, en_left=146)}
<div class="a col" style="left:146mm;top:50mm;width:133mm">
  <p class="lead-ar ar">{lead_ar}</p>
  <p class="lead-en en" style="margin-top:2.5mm">{lead_en}</p>
</div>
<div class="a pts" style="left:146mm;top:92mm;width:133mm">{rows}</div>
</section>'''

inner6 = (route(ortho([(10, 178), (40, 178), (40, 96), (96, 96)], 5), '#FFFFFF', 1.3, '0.1 3', .9)
          + pin_pick(10, 178, 1.3)
          + f'<g transform="translate(18,40) scale(0.40)">{ill_scooter(body="#FFFFFF", dark=NAVY, tint=B200, box=GREEN)}</g>'
          + speed_lines(22, 64, 22, 2.6, 6.0, cols=('#FFFFFF', GREEN, '#FFFFFF')))
pages.append(service_page(6, 'توصيل الطلبات', 'Order Delivery',
    'نوصل طلبات المطاعم والمتاجر من مكان تجهيزها إلى العميل.',
    'We deliver restaurant and shop orders from where they are prepared to the customer.',
    [('bag', 'الاستلام من المطعم أو المتجر', 'Pickup from the restaurant or shop'),
     ('scooter', 'نقل الطلب بعناية ليصل كما جُهّز', 'Carried with care, to arrive as it was packed'),
     ('pin', 'التسليم إلى العميل في عنوانه', 'Handed to the customer at their address'),
     ('phone', 'نعمل مع منصات التوصيل: كيتا، جاهز، هنقرستيشن', 'We work with the delivery platforms Keeta, Jahez and HungerStation')],
    inner6, BLUE))

inner7 = (route(ortho([(8, 180), (34, 180), (34, 101), (90, 101)], 5), '#FFFFFF', 1.3, '0.1 3', .9)
          + pin_pick(8, 180, 1.3)
          + f'<g transform="translate(58,12) scale(0.36)">{ill_parcels()}</g>'
          + f'<g transform="translate(26,60) scale(0.32)">{ill_van(body="#FFFFFF", dark=N800, tint=B200)}</g>'
          + speed_lines(24, 81, 20, 2.6, 6.0, cols=('#FFFFFF', GREEN, '#FFFFFF')))
pages.append(service_page(7, 'توصيل الطرود', 'Parcel Delivery',
    'نستلم الطرود من المرسل، ونوصلها إلى المستلم بأمان.',
    'We collect parcels from the sender and deliver them safely to the recipient.',
    [('parcel', 'الاستلام من المرسل', 'Collection from the sender'),
     ('shield', 'مناولة آمنة لكل طرد', 'Safe handling of every parcel'),
     ('van', 'التوصيل إلى المستلم', 'Delivery to the recipient'),
     ('handover', 'إثبات التسليم', 'Proof of handover')],
    inner7, NAVY))

# ================================================================== 08 HOW WE WORK (hero infographic; reads right to left)
steps = [('phone', 'الطلب', 'Request', 'يصلنا الطلب من العميل أو المنصة.', 'The order comes in from the customer or the platform.'),
         ('parcel', 'الاستلام', 'Pickup', 'نستلمه من المطعم أو المتجر أو المرسل.', 'We collect it from the restaurant, shop or sender.'),
         ('scooter', 'النقل', 'Transit', 'ينتقل مع مندوبنا بعناية وأمان.', 'It travels with our courier, safely and with care.'),
         ('handover', 'التسليم', 'Handover', 'يُسلَّم إلى العميل أو المستلم.', 'It is handed to the customer or the recipient.'),
         ('check', 'التأكيد', 'Confirmation', 'نؤكد إتمام التسليم.', 'We confirm that the delivery is complete.')]
colw = (W - 36) / 5
cx = [W - 18 - colw * (k + 0.5) for k in range(5)]
ry = 100
art = (f'<rect x="0" y="{ry - 24}" width="{W}" height="48" fill="{B050}"/>'
       + route(f'M{cx[0] + 24:.1f},{ry} H{cx[-1] - 22:.1f}', BLUE, 1.4, '0.1 3.2')
       + pin_pick(cx[0] + 24, ry, 1.2) + pin_drop(cx[-1] - 23, ry + 1.8, 1.3, GREEN, '#FFFFFF')
       + ''.join(f'<circle cx="{x:.1f}" cy="{ry}" r="15" fill="{BLUE if k < 4 else GREEN}"/>' for k, x in enumerate(cx)))
st = ''
for k, (ic, a_, e_, la, le) in enumerate(steps):
    x = cx[k]
    st += (f'<div class="a st-n" style="left:{x - colw/2:.1f}mm;width:{colw:.1f}mm">{k + 1:02d}</div>'
           + icon(ic, x - 8, ry - 8, 16, '#FFFFFF', NAVY if k == 4 else GREEN, cls='a')
           + f'<div class="a st ar" style="left:{x - colw/2 + 4:.1f}mm;width:{colw - 8:.1f}mm;top:132mm"><h3 class="st-ar">{a_}</h3><p class="st-ar-l">{la}</p></div>'
           + f'<div class="a st en" style="left:{x - colw/2 + 4:.1f}mm;width:{colw - 8:.1f}mm;top:162mm"><h3 class="st-en">{e_}</h3><p class="st-en-l">{le}</p></div>')
pages.append(f'''<section class="page">{svg_layer(art)}{chrome(8, 'كيف نعمل', 'How We Work')}
{title('كيف نعمل', 'How We Work')}
<div class="a sub-ar ar" style="right:18mm;top:40mm">رحلة كل طلب وكل طرد، في خمس خطوات.</div>
<div class="a sub-en en" style="left:18mm;top:41mm">The journey of every order and parcel, in five steps.</div>
{st}
</section>''')

# ================================================================== 09 OUR FLEET (client visual 2026-12-14, used as supplied: no crop, no retouch)
FLEET = 'assets/photos/photo_fleet_scooter-car-van_2026-12-14.png'      # 1920x819, white ground
fw_mm = W - 36                                                          # 261 mm -> 1920 px = 187 ppi
fs = fw_mm / 1920
f_top = 48
floor_y = f_top + 648 * fs                                              # just under the tyres (image px 648)
art = (f'<polygon points="{slant_poly(18 + 12, W - 18 + 12, floor_y, floor_y + 30)}" fill="{B050}"/>'
       + speed_lines(W - 22, floor_y + 22, 34, 1.8, 4.0))
labels = ''
for px_c, a_, e_ in ((245, 'دراجة توصيل', 'Delivery scooter'), (800, 'سيارة', 'Car'), (1520, 'فان', 'Van')):
    x = 18 + px_c * fs
    labels += (f'<div class="a fl ar" style="left:{x - 25:.1f}mm;top:{floor_y + 6:.1f}mm"><span class="fl-ar">{a_}</span>'
               f'<span class="fl-en en">{e_}</span></div>')
pages.append(f'''<section class="page">{svg_layer(art)}
<img class="a fleet" src="{FLEET}" style="left:18mm;top:{f_top}mm;width:{fw_mm}mm" alt="">
{chrome(9, 'أسطولنا', 'Our Fleet')}
{title('أسطولنا', 'Our Fleet')}
<div class="a sub-ar ar" style="right:18mm;top:40mm">مركبات مجهزة لتوصيل الطلبات والطرود.</div>
<div class="a sub-en en" style="left:18mm;top:41mm">Vehicles equipped for order and parcel delivery.</div>
{labels}
</section>''')

# ================================================================== 10 WHY LABIH (three slanted pillars from the tagline)
pil = [('clock', 'السرعة', 'Speed', 'نقل سريع من الاستلام حتى التسليم.', 'Fast transport, from pickup to handover.', BLUE, '#FFFFFF', GREEN),
       ('shield', 'الأمان', 'Safety', 'خدمات آمنة تحافظ على كل طلب وطرد.', 'Safe services that look after every order and parcel.', GREEN, NAVY, '#FFFFFF'),
       ('handover', 'الثقة', 'Trust', 'توصيل بثقة، من يدنا إلى يد المستلم.', 'Delivery you can trust, from our hands to the recipient’s.', NAVY, '#FFFFFF', GREEN)]
pw, gap, ytop, ybot = 66, 5, 52, 184
d = (ybot - ytop) * T
total = 3 * pw + 2 * gap + d
x_right_top = (W + total) / 2
polys, txt = '', ''
def cx_at(xr, y): return xr - pw / 2 - (y - ytop) * T       # centre line of a pillar at height y
for k, (ic, a_, e_, la, le, bgc, fg, acc) in enumerate(pil):
    xr = x_right_top - k * (pw + gap)
    polys += f'<polygon points="{slant_poly(xr - pw, xr, ytop, ybot)}" fill="{bgc}"/>'
    tw_ = 50
    for cls, yy, body in (('icon', ytop + 22, None), ('pl-ar', ytop + 48, a_), ('pl-ar-l', ytop + 64, la),
                          ('pl-en', ytop + 89, e_), ('pl-en-l', ytop + 98, le)):
        if cls == 'icon':
            c = cx_at(xr, yy + 10); txt += icon(ic, c - 10, yy, 20, fg, acc, cls='a'); continue
        c = cx_at(xr, yy + 5)
        lang = 'ar' if '-ar' in cls else 'en'
        txt += f'<div class="a {cls} {lang}" style="left:{c - tw_/2:.1f}mm;top:{yy}mm;width:{tw_}mm;color:{fg}">{body}</div>'
pages.append(f'''<section class="page">{svg_layer(polys)}{chrome(10, 'لماذا لبيه', 'Why Labih')}
{title('لماذا لبيه', 'Why Labih')}
{txt}
</section>''')

# ================================================================== 10 PLATFORMS + PARTNERS
def ink_box(path):
    im = Image.open(path)
    if im.mode == 'RGBA':
        bb = im.split()[3].point(lambda v: 255 if v > 16 else 0).getbbox()
    else:
        bb = im.convert('L').point(lambda v: 255 if v < 245 else 0).getbbox()
    return im.size, bb
def logo_tile(fname, x, y, tw, th, target):
    """equal optical size: each logo scaled so sqrt(ink-box area) = target mm, capped by the tile."""
    (iw, ih), (l, t, r, b) = ink_box(BASE / 'assets/partners' / fname)
    bw, bh = r - l, b - t
    s = min(target / math.sqrt(bw * bh), (tw - 14) / bw, (th - 12) / bh)
    dw, dh = bw * s, bh * s
    pad = 0.8                                                    # keeps hairline strokes at the ink edge from being clipped
    l, t, dw, dh = l - pad / s, t - pad / s, dw + 2 * pad, dh + 2 * pad
    return (f'<div class="a tile" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{tw}mm;height:{th}mm"></div>'
            f'<div class="a crop" style="left:{x + (tw - dw)/2:.2f}mm;top:{y + (th - dh)/2:.2f}mm;width:{dw:.2f}mm;height:{dh:.2f}mm">'
            f'<img src="assets/partners/{fname}" style="width:{iw*s:.2f}mm;left:{-l*s:.2f}mm;top:{-t*s:.2f}mm" alt=""></div>')
TARGET = {'keeta.png': 24, 'jahez.png': 24, 'hungerstation.png': 23, 'loomi.png': 23, 'hippo.png': 24,
          'the-end.png': 25, 'shawarma-laila.png': 22, 'tasty-sa.png': 21}
plat = ['keeta.png', 'jahez.png', 'hungerstation.png']                   # read right to left
part = ['loomi.png', 'hippo.png', 'the-end.png', 'shawarma-laila.png', 'tasty-sa.png']
tw5, th, g5 = 47.4, 38, 4.5
x0 = (W - (5 * tw5 + 4 * g5)) / 2
x3 = (W - (3 * tw5 + 2 * g5)) / 2
tiles = ''.join(logo_tile(f, x3 + (2 - k) * (tw5 + g5), 50, tw5, th, TARGET[f]) for k, f in enumerate(plat))
tiles += ''.join(logo_tile(f, x0 + (4 - k) * (tw5 + g5), 140, tw5, th, TARGET[f]) for k, f in enumerate(part))
art = (speed_lines(W / 2 + 10, 108, 40, 1.6, 3.6)
       + f'<line x1="18" y1="108" x2="{W/2 - 36}" y2="108" stroke="{B100}" stroke-width=".3"/>'
       + f'<line x1="{W/2 + 16}" y1="108" x2="{W - 18}" y2="108" stroke="{B100}" stroke-width=".3"/>')
pages.append(f'''<section class="page">{svg_layer(art)}{chrome(11, 'المنصات وشركاء النجاح', 'Platforms and Partners')}
<h2 class="a g-ar ar" style="right:18mm;top:26mm">منصات التوصيل التي نعمل معها</h2>
<h2 class="a g-en en" style="left:18mm;top:28mm">Delivery platforms we work with</h2>
<h2 class="a g-ar ar" style="right:18mm;top:116mm">شركاء النجاح</h2>
<h2 class="a g-en en" style="left:18mm;top:118mm">Partners in Success</h2>
{tiles}
</section>''')

# ================================================================== 11 CONTACT (client data 2026-12-14; email typed exactly as supplied)
PHONE = '054 955 5514'
EMAIL = 'logistcs@labihfast.com'
inner = (city(-6, -4, 140, 214, '#FFFFFF', seed=91, op=.06)
         + route(ortho([(12, 182), (30, 182), (30, 118), (70, 118), (70, 84)], 5), '#FFFFFF', 1.4, '0.1 3.2', .9)
         + pin_pick(12, 182, 1.4) + pin_drop(70, 80, 2.2, GREEN, NAVY)
         + speed_lines(54, 60, 40, 3.2, 7.0, cols=('#FFFFFF', GREEN, '#FFFFFF')))
panel, defs = left_panel(128, NAVY, inner, 'ctclip')
def crow(ic, ar_l, en_l, val):
    return (f'<div class="ct"><div class="ct-en en">{en_l}</div><div class="ct-v">{val}</div>'
            f'<div class="ct-ar ar">{ar_l}</div><div class="pt-ic">{icon_svg(ic)}</div></div>')
crows = (crow('phone', 'الهاتف', 'Phone', f'<bdi dir="ltr" class="ltr">{PHONE}</bdi>')
         + crow('mail', 'البريد الإلكتروني', 'Email', f'<bdi dir="ltr" class="ltr">{EMAIL}</bdi>')
         + crow('pin', 'المدينة', 'City', '<span class="ar ct-city">المدينة المنورة</span><span class="en ct-city-en">Al Madinah Al Munawwarah</span>'))
pages.append(f'''<section class="page">{svg_layer(panel, defs)}{chrome(12, 'تواصل معنا', 'Contact', en_left=146)}
{title('تواصل معنا', 'Contact', en_left=146)}
<div class="a cts" style="left:146mm;top:56mm;width:133mm">{crows}</div>
</section>''')

# ================================================================== 12 BACK COVER
bk_w = 104
art = (f'<polygon points="{slant_poly(-40, 96, 150, H)}" fill="{NAVY}"/>'
       + f'<polygon points="{slant_poly(99.2, 102.4, 150, H)}" fill="{GREEN}"/>'
       + f'<polygon points="{slant_poly(105.6, 107.2, 150, H)}" fill="{BLUE}"/>'
       + speed_lines(W - 18, 184, 74, 3.4, 7.6))
pages.append(f'''<section class="page">{svg_layer(art)}
{logo_full((W - bk_w) / 2, 34, bk_w)}
<div class="a bk-tag en" style="top:{34 + logo_h(bk_w) + 10:.1f}mm">{TAG_EN}</div>
<div class="a bk-city ar" style="top:{34 + logo_h(bk_w) + 17:.1f}mm">المدينة المنورة</div>
</section>''')

# ------------------------------------------------------------------ CSS
CSS = f'''
@font-face{{font-family:"Tajawal";src:url("assets/fonts/tajawal/Tajawal-Light.ttf");font-weight:300}}
@font-face{{font-family:"Tajawal";src:url("assets/fonts/tajawal/Tajawal-Regular.ttf");font-weight:400}}
@font-face{{font-family:"Tajawal";src:url("assets/fonts/tajawal/Tajawal-Medium.ttf");font-weight:500}}
@font-face{{font-family:"Tajawal";src:url("assets/fonts/tajawal/Tajawal-Bold.ttf");font-weight:700}}
@font-face{{font-family:"Tajawal";src:url("assets/fonts/tajawal/Tajawal-ExtraBold.ttf");font-weight:800}}
@page{{size:297mm 210mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff}}
body{{width:297mm;font-family:"Tajawal";color:{NAVY}}}
.page{{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
.page:last-child{{page-break-after:auto}}
.layer{{position:absolute;left:0;top:0;width:297mm;height:210mm}}
.a{{position:absolute}}
.a > svg,.tri-ic svg,.pt-ic svg{{width:100%;height:100%;display:block}}
.ar{{direction:rtl;text-align:right}}
.en{{direction:ltr;text-align:left}}
p,h2,h3,.pt-ar,.pt-en,.pl-ar-l,.pl-en-l{{text-wrap:balance}}
.logo{{position:absolute}} .logo img{{position:absolute}}
.crop{{overflow:hidden}} .crop img{{position:absolute}}
.rule{{height:0;border-top:.3mm solid {B100}}}
/* chrome */
.hdr-ar{{right:18mm;top:11mm;font-size:9pt;font-weight:500;direction:rtl;white-space:nowrap}}
.hdr-n{{font-weight:800;color:{BLUE}}}
.dot{{display:inline-block;width:1.5mm;height:1.5mm;border-radius:50%;background:{GREEN};margin:0 2mm;vertical-align:.4mm}}
.hdr-en{{top:11.9mm;font-size:6.8pt;font-weight:500;letter-spacing:.16em;color:{GREY};white-space:nowrap}}
.ftr-ar{{right:18mm;top:196mm;font-size:8.5pt;color:{GREY};direction:rtl;white-space:nowrap}}
.ftr-ar .pg{{font-weight:800;font-size:9pt;color:{NAVY};margin-left:3mm}}
.ftr-en{{top:196.9mm;font-size:6.5pt;font-weight:500;letter-spacing:.16em;color:{GREY};white-space:nowrap}}
/* titles */
h1{{font-weight:800;line-height:1.25;white-space:nowrap}}
.t-ar{{font-size:{H1_AR}pt;color:{NAVY}}}
.t-en{{font-size:{H1_EN}pt;font-weight:700;color:{BLUE}}}
.sub-ar{{font-size:13.5pt;line-height:1.6;color:{GREY};white-space:nowrap}}
.sub-en{{font-size:11pt;line-height:1.4;color:{GREY};white-space:nowrap}}
.lead-ar{{font-size:16pt;font-weight:700;line-height:1.65;color:{NAVY}}}
.lead-en{{font-size:12.5pt;font-weight:700;line-height:1.35;color:{BLUE}}}
.body-ar{{font-size:12.5pt;line-height:1.75;margin-top:5mm}}
.body-en{{font-size:10.5pt;line-height:1.5;margin-top:5.6mm}}
/* cover / back */
.cv-title{{left:166mm;width:112mm;text-align:center}}
.cv-title .ar,.cv-title .en{{text-align:center}}
.cv-ar{{font-size:38pt;font-weight:800;line-height:1.3}}
.cv-en{{font-size:22pt;font-weight:700;color:{BLUE};line-height:1.3;margin-top:1mm}}
.cv-tag{{font-size:9.5pt;color:{GREY};margin-top:4mm}}
.fleet{{mix-blend-mode:multiply;
  -webkit-mask-image:linear-gradient(to right,transparent 0,#000 5mm,#000 calc(100% - 4.5mm),transparent 100%),linear-gradient(to bottom,transparent 0,#000 22mm,#000 calc(100% - 10mm),transparent 100%);
  -webkit-mask-composite:source-in;mask-composite:intersect}}
.fl{{width:50mm;text-align:center!important}}
.fl-ar{{display:block;font-size:13pt;font-weight:700;line-height:1.6;text-align:center}}
.fl-en{{display:block;font-size:9.5pt;font-weight:500;color:{GREY};text-align:center}}
.bk-city{{left:0;width:297mm;text-align:center!important;font-size:10.5pt;font-weight:500;color:{BLUE};line-height:1.6}}
.ct{{display:grid;grid-template-columns:1fr 1fr 11mm;grid-template-areas:"en ar ic" "v v ic";column-gap:5mm;row-gap:1.5mm;align-items:center;padding:5mm 0;border-top:.3mm solid {B100}}}
.ct .ct-en{{grid-area:en}} .ct .ct-ar{{grid-area:ar}} .ct .pt-ic{{grid-area:ic}} .ct .ct-v{{grid-area:v}}
.ct:last-child{{border-bottom:.3mm solid {B100}}}
.cts{{direction:ltr}}
.ct-en{{font-size:10pt;font-weight:500;color:{GREY};letter-spacing:.02em}}
.ct-ar{{font-size:13pt;font-weight:700;line-height:1.6}}
.ct-v{{text-align:center;font-size:19pt;font-weight:700;color:{NAVY};line-height:1.4}}
.ct-v .ltr{{direction:ltr;unicode-bidi:isolate;white-space:nowrap}}
.ct-city{{display:block;font-size:19pt;font-weight:700;line-height:1.6;text-align:center}}
.ct-city-en{{display:block;white-space:nowrap;font-size:11pt;font-weight:500;color:{BLUE};text-align:center}}
.bk-tag{{left:0;width:297mm;text-align:center!important;font-size:10pt;color:{GREY}}}
/* contents */
.toc-n{{right:18mm;font-size:20pt;font-weight:800;color:{BLUE};line-height:1}}
.toc-ar{{right:34mm;font-size:14.5pt;font-weight:700;line-height:1.3;white-space:nowrap}}
.toc-en{{left:152mm;font-size:10.5pt;font-weight:500;color:{GREY};line-height:1.2;white-space:nowrap}}
.svgnum{{font-family:"Tajawal";font-weight:800;font-size:4.2px;fill:#fff}}
/* about */
.tri{{width:40mm;text-align:center}}
.tri-ic{{width:11mm;height:11mm;margin:0 auto 2.5mm}}
.tri .ar,.tri .en{{text-align:center}}
.tri-ar{{font-size:13pt;font-weight:700;line-height:1.6}}
.tri-en{{font-size:9pt;font-weight:500;color:{GREY};line-height:1.3}}
/* vision & mission */
.vm{{width:112mm}}
.vm-h-ar{{font-size:21pt;font-weight:800;line-height:1.4}}
.vm-h-en{{font-size:16pt;font-weight:700;color:{BLUE};line-height:1.3}}
.vm-ar{{font-size:14.5pt;font-weight:500;line-height:1.7;margin-top:2mm}}
.vm-en{{font-size:12pt;line-height:1.5;margin-top:3mm}}
.inv{{color:#fff}} .inv .vm-h-en{{color:{B200}}}
/* services overview */
.card{{background:#fff;border:.3mm solid {B100};border-radius:3mm}}
.svc-ar{{font-size:21pt;font-weight:800;line-height:1.35}}
.svc-ar-l{{font-size:12.5pt;line-height:1.7;margin-top:1mm}}
.svc-en{{font-size:14.5pt;font-weight:700;color:{BLUE};line-height:1.2}}
.svc-en-l{{font-size:10pt;line-height:1.45;margin-top:1mm}}
.svc-go{{width:13mm;text-align:right;font-size:18pt;font-weight:800;color:{GREEN};line-height:1}}
/* service pages */
.pts{{display:flex;flex-direction:column;direction:ltr}}
.pt{{display:grid;grid-template-columns:50mm 1fr 11mm;column-gap:5mm;align-items:center;min-height:22mm;border-top:.3mm solid {B100}}}
.pt-ic{{width:11mm;height:11mm}}
.pt-ar{{font-size:13pt;font-weight:700;line-height:1.6}}
.pt-en{{font-size:9.8pt;color:{GREY};line-height:1.35}}
/* how we work */
.st-n{{top:57mm;text-align:center;font-size:32pt;font-weight:800;color:{BLUE};line-height:1}}
.st.ar,.st.en{{text-align:center}}
.st-ar{{font-size:15pt;font-weight:800;line-height:1.5}}
.st-ar-l{{font-size:11pt;line-height:1.7;margin-top:1mm}}
.st-en{{font-size:11.5pt;font-weight:700;color:{BLUE};line-height:1.3}}
.st-en-l{{font-size:9pt;color:{GREY};line-height:1.4;margin-top:1mm}}
/* why */
.pl-ar,.pl-ar-l,.pl-en,.pl-en-l{{text-align:center!important}}
.pl-ar{{font-size:27pt;font-weight:800;line-height:1.3}}
.pl-ar-l{{font-size:12pt;font-weight:500;line-height:1.7}}
.pl-en{{font-size:14.5pt;font-weight:700;line-height:1.2}}
.pl-en-l{{font-size:9.5pt;line-height:1.4}}
/* partners */
.g-ar{{font-size:21pt;font-weight:800;line-height:1.3}}
.g-en{{font-size:14.5pt;font-weight:700;color:{BLUE};line-height:1.3}}
.tile{{background:#fff;border:.3mm solid {B100};border-radius:2.5mm}}
'''

doc = f'''<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>لبيه السريع — الملف التعريفي | Labih Fast Logistics — Company Profile</title>
<style>{CSS}</style></head>
<body>
{''.join(pages)}
</body></html>'''
OUT.write_text(doc)
print('wrote', OUT, len(pages), 'pages')
