"""Build otlobny-emaar_project-proposal_mofa_ar_v05.html — a page-for-page copy of
the client's source deck with ONLY the client's named changes.

Each page = the source page's own artwork (assets/v05/bg_pNN.svg, made by
prep_v05.py: text and the replaced elements removed) + an SVG overlay with the
source's text lines re-set in Tajawal at the source positions (right edge and
baseline as measured), plus the client's changes.

Run: python3 build_v05.py [--measure]   (fit widths come from fit_v05.json)
"""
import html, json, os, re, sys
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(PROJ, '..', '..', '_originals', 'client-uploads_2026-12-14',
                   'otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf')
OUT = os.path.join(PROJ, 'otlobny-emaar_project-proposal_mofa_ar_v05.html')
e = html.escape
sys.path.insert(0, HERE)
from extract_lines_v05 import FIX  # noqa: E402  (re-runs extraction; harmless)
FIX.update({'الامام': 'الأمام', 'وعلي': 'وعلى'})

NAVY, GREEN = '#032b70', '#00e093'
LOCKUP = 'assets/img/otlobny-emaar_logo_lockup-colour_ar-en_v03.svg'      # 307.711 x 141.848
LOCK_AR = 307.711 / 141.848
WM_COL = 'assets/img/otlobny-emaar_logo_wordmark-colour_ar_v01.svg'
WM_WHITE = 'assets/img/otlobny-emaar_logo_wordmark-white_ar_v01.svg'      # 307.711 x 124.597
WM_AR = 307.711 / 124.597
MOFA = 'assets/img/logo_ministry-of-foreign-affairs.png'                    # 2000 x 1948
MOFA_AR = 2000 / 1948
BRANCH = 'فرع وزارة الخارجية بالمدينة المنورة'

FIT = json.load(open(os.path.join(HERE, 'fit_v05.json'))) if os.path.exists(os.path.join(HERE, 'fit_v05.json')) else {}


def fix(t):
    return re.sub(r'[؀-ۿ]+', lambda m: FIX.get(m.group(0), m.group(0)), t)


# ------------------------------------------------------------------ source lines
L = json.load(open(os.path.join(HERE, 'source_lines.json')))
for i, o in enumerate(L): o['id'] = i
# merge fragments split off the same line (e.g. «الصيانة الكهربائي» + «ة», «ودهان» + «ها.»)
merged = []
for o in sorted(L, key=lambda o: (o['page'], round(o['origin_y'], 0), -o['x1'])):
    p = merged[-1] if merged else None
    if p and p['page'] == o['page'] and abs(p['origin_y'] - o['origin_y']) < 0.6 and -1 <= p['x0'] - o['x1'] < 4 \
            and re.search('[؀-ۿ]', o['raw']) and len(o['raw']) <= 3:
        p['raw'] += o['raw']; p['x0'] = o['x0']; continue
    if p and p['page'] == o['page'] and abs(p['origin_y'] - o['origin_y']) < 0.6 and 4 <= p['x0'] - o['x1'] < 12:
        p['raw'] += ' ' + o['raw']; p['x0'] = o['x0']; continue   # one sentence split across segments
    merged.append(dict(o))
for o in merged:
    o['text'] = fix(o['raw'])
BYPAGE = {}
for o in merged: BYPAGE.setdefault(o['page'], []).append(o)

# source image rects for the two header logos (+ Fakeeh ink box inside its image)
src = pymupdf.open(SRC)
OTL_X = {96, 129, 204, 239, 379}; FAK_X = {100, 488}
LOGO_RECTS = {}
for pn, p in enumerate(src, 1):
    o = f = None
    for im in p.get_images(full=True):
        for r in p.get_image_rects(im[0]):
            if im[0] in OTL_X and o is None: o = r
            if im[0] in FAK_X and f is None: f = r
    LOGO_RECTS[pn] = (o, f)
INK = (26 / 332, 51 / 183, 302 / 332, 167 / 183)   # Fakeeh ink box as fractions of its image


def ink_centre(r):
    return (r.x0 + (INK[0] + INK[2]) / 2 * r.width, r.y0 + (INK[1] + INK[3]) / 2 * r.height)


# ------------------------------------------------------------------ svg helpers
def T(text, x, y, size, color='#000', anchor='end', weight=500, maxw=None, key=None, ltr=False, extra=''):
    """Arabic: anchor 'end' = right edge at x (RTL text-anchor start)."""
    k = key or f't{len(T.items)}'
    s = FIT.get(k, {}).get('size', size)
    if ltr:
        ta = {'end': 'end', 'middle': 'middle', 'start': 'start'}[anchor]; d = 'ltr'
    else:
        ta = {'end': 'start', 'middle': 'middle', 'start': 'end'}[anchor]; d = 'rtl'
    T.items.append(dict(key=k, size=size, maxw=maxw))
    return (f'<text data-k="{k}" data-maxw="{maxw or 0}" data-size="{size}" x="{x:.2f}" y="{y:.2f}" '
            f'font-size="{s:.2f}" font-weight="{weight}" fill="{color}" direction="{d}" text-anchor="{ta}"{extra}>{e(text)}</text>')
T.items = []


def IMG(href, x, y, w, h):
    return f'<image href="{href}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" preserveAspectRatio="xMidYMid meet"/>'


def lockup_right(x1, cy, w=128.0):
    h = w / LOCK_AR; return IMG(LOCKUP, x1 - w, cy - h / 2, w, h)


def mofa_centre(cx, cy, h):
    w = h * MOFA_AR; return IMG(MOFA, cx - w / 2, cy - h / 2, w, h)


def wm_centre(href, cx, cy, w):
    h = w / WM_AR; return IMG(href, cx - w / 2, cy - h / 2, w, h)


def line(o, text=None, maxw=None, anchor=None, size=None):
    t = text if text is not None else o['text']
    has_ar = re.search('[؀-ۿ]', t)
    big = o['size'] >= 24
    w = 700 if big else 500
    if not has_ar:  # digits / Latin
        if re.fullmatch(r'[\d\s]+', t):
            return T(t, (o['x0'] + o['x1']) / 2, o['origin_y'], size or o['size'], o['color'], 'middle', w, key=f"L{o['id']}", ltr=True)
        return T(t, o['x0'], o['origin_y'], size or o['size'], o['color'], 'start', w, key=f"L{o['id']}", ltr=True)
    a = anchor or ('middle' if big else 'end')
    x = (o['x0'] + o['x1']) / 2 if a == 'middle' else o['x1']
    mw = maxw if maxw is not None else (o['x1'] - o['x0']) * (1.25 if big else 1.03) + 2
    return T(t, x, o['origin_y'], size or o['size'], o['color'], a, w, maxw=mw, key=f"L{o['id']}")


def header_logos(pn):
    o, f = LOGO_RECTS[pn]
    out = []
    if o: out.append(lockup_right(o.x1, (o.y0 + o.y1) / 2, 128.0))
    if f:
        cx, cy = ink_centre(f); out.append(mofa_centre(cx, cy, 60.0))
    return ''.join(out)


def path_from_drawing(dr, dy=0.0):
    d = []
    for it in dr['items']:
        if it[0] == 'l': d.append(f"M{it[1].x:.2f},{it[1].y + dy:.2f} L{it[2].x:.2f},{it[2].y + dy:.2f}")
        elif it[0] == 'c': d.append(f"M{it[1].x:.2f},{it[1].y + dy:.2f} C{it[2].x:.2f},{it[2].y + dy:.2f} {it[3].x:.2f},{it[3].y + dy:.2f} {it[4].x:.2f},{it[4].y + dy:.2f}")
        elif it[0] == 're': r = it[1]; d.append(f"M{r.x0:.2f},{r.y0 + dy:.2f} H{r.x1:.2f} V{r.y1 + dy:.2f} H{r.x0:.2f} Z")
        elif it[0] == 'qu': q = it[1]; d.append(f"M{q.ul.x:.2f},{q.ul.y + dy:.2f} L{q.ur.x:.2f},{q.ur.y + dy:.2f} L{q.lr.x:.2f},{q.lr.y + dy:.2f} L{q.ll.x:.2f},{q.ll.y + dy:.2f} Z")
    # join consecutive segments into one path (fill needs a continuous outline)
    pts = ' '.join(d)
    pts = re.sub(r' M([\d.]+),([\d.]+) (?=[LC])', ' ', pts)
    return pts


def col(c): return 'none' if c is None else '#%02x%02x%02x' % tuple(round(v * 255) for v in c)


# ------------------------------------------------------------------ per-page content
DROP = {  # source line ids not re-set (their content is replaced or deleted by the client)
    1: 'all',                        # cover: rebuilt below
    11: 'body', 13: 'body', 14: 'body',
}
for p in range(18, 27): DROP[p] = set()


def page_svg(pn):
    out = []
    lines = BYPAGE.get(pn, [])
    drop = DROP.get(pn, set())
    for o in lines:
        if drop == 'all': break
        if drop == 'body' and o['origin_y'] > 90: continue
        if isinstance(drop, set) and o['id'] in drop: continue
        if pn == 7 and o['origin_y'] > 290: continue          # mechanical block + its hidden duplicate heading
        if pn in (9, 10) and abs(o['x0'] - 447.8) < 1 and o['size'] > 27: continue   # hidden duplicate title
        t = o['text']
        if pn >= 18 and 'مستشفى الدكتور فقيه' in t:   # uniform pages, last bullet, line 2
            out.append(line(o, text=f'ونظافة مبنى {BRANCH}.', maxw=698.5 - 396))
            continue
        out.append(line(o))
    if pn != 1: out.append(header_logos(pn))
    return out


def page_extra(pn):
    s = []
    if pn == 1:
        Lp = {o['id']: o for o in BYPAGE[1]}
        s.append(T('مشروع صيانة ونظافة', 386.7, 223.1, 30, '#ffffff', 'middle', 700, maxw=470, key='c1'))
        s.append(T(f'مبنى {BRANCH.split(" بالمدينة")[0]}', 386.7, 259.1, 30, '#ffffff', 'middle', 700, maxw=470, key='c2'))
        s.append(T('بالمدينة المنورة', 386.7, 295.1, 30, '#ffffff', 'middle', 700, maxw=470, key='c3'))
        s.append(T('شركة اطلبني اعمار للصيانة والنظافة', 724.4, 46.1, 11, '#ffffff', 'end', 500, maxw=226, key='c4'))
        s.append(T('مدة العقد', 607.5, 438.7, 18, '#ffffff', 'middle', 700, maxw=105, key='c5'))
        s.append(T('3', 631.0, 489.8, 40, '#ffffff', 'middle', 500, key='c6', ltr=True))
        s.append(T('أشهر', 614.0, 469.4, 12.7, '#ffffff', 'end', 500, maxw=64, key='c7'))
        s.append(T('قابلة للتمديد', 614.0, 485.9, 12.7, '#ffffff', 'end', 500, maxw=64, key='c8'))
        s.append(lockup_right(381.0, 469.5, 129.0))
        s.append(mofa_centre(114.5, 478.6, 70.0))
    if 18 <= pn <= 26:  # bullet chips: current wordmark; ministry logo in place of the Fakeeh chip
        s.append(wm_centre(WM_COL, 401.2, 313.5, 52.0))
        s.append(mofa_centre(401.0, 357.6, 27.0))
    if pn == 23:
        s.append(wm_centre(WM_WHITE, 133.5, 179.0, 17.0)); s.append(mofa_centre(266.5, 192.0, 10.0))
    if pn == 24:
        s.append(wm_centre(WM_WHITE, 253.0, 176.0, 16.0)); s.append(mofa_centre(156.5, 189.0, 10.0))
    if pn == 11:  # ONE staff block in the source's table style, centred (5 rows)
        x0 = (780 - 320.5) / 2; xr = x0 + 320.5; split = x0 + 120.0; rh = 41.43
        rows = [('مشرف موقع', '1'), ('ويتر', '2'), ('فني صيانة', '1'), ('عامل نظافة', '4'), ('عاملة نظافة', '2')]
        y0 = 179.9; y1 = y0 + rh * len(rows)
        s.append(f'<rect x="{x0 + 119.6 - 120 + 0:.2f}" y="125.6" width="116.9" height="35.8" rx="8" fill="{GREEN}"/>')
        s.append(f'<rect x="{x0 + 119.6:.2f}" y="125.6" width="200.9" height="35.8" rx="8" fill="{GREEN}"/>')
        s.append(T('الوظيفة', x0 + 119.6 + 100.45, 149.5, 27.2, '#ffffff', 'middle', 700, maxw=190, key='s_h1'))
        s.append(T('العدد', x0 + 58.45, 149.5, 27.2, '#ffffff', 'middle', 700, maxw=110, key='s_h2'))
        s.append(f'<rect x="{x0:.2f}" y="{y0}" width="320.5" height="{y1 - y0:.2f}" rx="10" fill="none" stroke="{NAVY}" stroke-width="1"/>')
        s.append(f'<line x1="{split:.2f}" y1="{y0 + 1}" x2="{split:.2f}" y2="{y1 - 1:.2f}" stroke="#000" stroke-width="1"/>')
        for i, (r, n) in enumerate(rows):
            if i: s.append(f'<line x1="{x0 + 0.5:.2f}" y1="{y0 + rh * i:.2f}" x2="{xr - 2:.2f}" y2="{y0 + rh * i:.2f}" stroke="#000" stroke-width="1"/>')
            by = y0 + rh * i + 27.2
            s.append(T(r, (split + xr) / 2, by, 16, '#000000', 'middle', 500, maxw=190, key=f's_r{i}'))
            s.append(T(n, (x0 + split) / 2, by, 16, '#000000', 'middle', 500, key=f's_n{i}', ltr=True))
    if pn == 13:  # org chart in the source's style, client's roles only
        s.append(f'<rect x="298.2" y="153.5" width="186.8" height="33.6" rx="16.8" fill="{GREEN}"/>')
        s.append(f'<circle cx="304" cy="171" r="12" fill="{GREEN}" stroke="#ffffff" stroke-width="1.2"/>')
        s.append(T('مشرف موقع', 460.4, 177.0, 24, '#ffffff', 'end', 700, maxw=140, key='o_top'))
        s.append(T('1', 304, 177.6, 18, '#ffffff', 'middle', 500, key='o_topn', ltr=True))
        kids = [(640, 'عامل نظافة', '4'), (478, 'عاملة نظافة', '2'), (317, 'ويتر', '2'), (155, 'فني صيانة', '1')]
        s.append(f'<path d="M399.1,187.3 V219.3 M155,257.6 V229.3 Q155,219.3 165,219.3 H630 Q640,219.3 640,229.3 V257.6 M478,219.3 V257.6 M317,219.3 V257.6" fill="none" stroke="{NAVY}" stroke-width="2"/>')
        for cx, r, n in kids:
            px0 = cx - 56.25; px1 = cx + 56.25
            s.append(f'<rect x="{px0:.2f}" y="257.6" width="112.5" height="21.6" rx="10.8" fill="{NAVY}"/>')
            s.append(f'<circle cx="{px0 + 1.8:.2f}" cy="268.4" r="8.6" fill="{GREEN}" stroke="#ffffff" stroke-width="1"/>')
            s.append(T(r, (px0 + 12 + px1) / 2, 273.6, 14.5, '#ffffff', 'middle', 500, maxw=92, key=f'o_{cx}'))
            s.append(T(n, px0 + 1.8, 273.3, 14, '#ffffff', 'middle', 500, key=f'o_n{cx}', ltr=True))
    if pn == 14:  # title + pills: الدور الأول، الدور الثاني، (arrow)، الدور السادس، السطح
        s.append(T(f'مبنى {BRANCH} والمكون من :', 384.0, 144.4, 29, '#ffffff', 'middle', 700, maxw=660, key='b_t'))
        drs = src[13].get_drawings()
        pill3 = [d for d in drs if abs(d['rect'].y0 - 311.1) < 0.6 and d['type'] == 's'][0]
        circ3 = [d for d in drs if abs(d['rect'].y0 - 314.2) < 0.6 and d['type'] == 'f'][0]
        arrow = [d for d in drs if abs(d['rect'].y0 - 355.8) < 0.6][0]
        dy_a = 295.2 - 355.8; dy_p = 335.3 - 311.1
        s.append(f'<path d="{path_from_drawing(arrow, dy_a)}" fill="{col(arrow.get("fill"))}" stroke="none"/>')
        s.append(f'<path d="{path_from_drawing(pill3, dy_p)}" fill="none" stroke="{col(pill3.get("color"))}" stroke-width="{pill3.get("width")}" stroke-linejoin="round"/>')
        s.append(f'<path d="{path_from_drawing(circ3, dy_p)}" fill="{col(circ3.get("fill"))}" stroke="none"/>')
        pills = [('الدور الأول', '1', 223.1, (707.1, 214.85)), ('الدور الثاني', '2', 282.9, (706.25, 272.45)),
                 ('الدور السادس', '6', 341.0 + dy_p, (708.05, 333.2 + dy_p)), ('السطح', '7', 425.9, (703.85, 418.15))]
        for i, (t, n, by, (cx, cy)) in enumerate(pills):
            s.append(T(t, 670.0, by, 25.4, '#254061', 'end', 700, maxw=150, key=f'b_p{i}'))
            s.append(T(n, cx, cy + 9.0, 25.4, '#ffffff', 'middle', 500, key=f'b_n{i}', ltr=True))
    if pn == 25:  # one frame (source frame style) with the client's new image
        s.append(f'<rect x="56.1" y="127.4" width="267.2" height="341" rx="10" fill="#ffffff" stroke="#dadad9" stroke-width="3"/>')
        s.append(IMG('assets/img/photo_uniform-female-cleaner_front_logo.png', 61, 132, 257.4, 331.2))
    return s


PAGES = [p for p in range(1, 27) if p != 12]

CSS = """
@font-face{font-family:'Tajawal';font-weight:400;src:url('assets/fonts/Tajawal-Regular.ttf')}
@font-face{font-family:'Tajawal';font-weight:500;src:url('assets/fonts/Tajawal-Medium.ttf')}
@font-face{font-family:'Tajawal';font-weight:700;src:url('assets/fonts/Tajawal-Bold.ttf')}
@font-face{font-family:'Tajawal';font-weight:800;src:url('assets/fonts/Tajawal-ExtraBold.ttf')}
@page{size:780pt 540pt;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#ccc}
.page{width:780pt;height:540pt;position:relative;overflow:hidden;background:#fff;break-after:page;page-break-after:always}
.page:last-child{break-after:auto;page-break-after:auto}
.page>img,.page>svg{position:absolute;left:0;top:0;width:780pt;height:540pt;display:block}
svg text{font-family:'Tajawal';letter-spacing:0}
@media screen{.page{margin:0 auto 16pt}}
"""
parts = []
for i, pn in enumerate(PAGES, 1):
    body = page_svg(pn) + page_extra(pn)
    parts.append(f'<section class="page" data-v05="{i}" data-source-page="{pn}">'
                 f'<img src="assets/v05/bg_p{pn:02d}.jpg" alt="">'
                 f'<svg viewBox="0 0 780 540" xmlns="http://www.w3.org/2000/svg">{"".join(body)}</svg></section>')
doc = (f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
       f'<title>مشروع صيانة ونظافة مبنى {BRANCH} — شركة اطلبني اعمار للصيانة والنظافة</title>'
       f'<style>{CSS}</style></head><body>{"".join(parts)}</body></html>')
open(OUT, 'w', encoding='utf-8').write(doc)
print('pages', len(PAGES), 'texts', len(T.items), '->', OUT)
