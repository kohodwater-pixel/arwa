"""Extract every text line of the source deck (position, size, colour), repairing
PowerPoint export glitches: lam-alef order, out-of-place space glyphs, and
side-by-side cells merged into one line. Applies ONLY hamza / alif-maqsura
spelling fixes (client allowed), each logged."""
import json, re, pymupdf
SRC = '../../../../_originals/client-uploads_2026-12-14/otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf'
ALEFS = 'اأإآ'
FIX = {  # whole-word, hamza / alif maqsura only
 'علي':'على','الي':'إلى','مبني':'مبنى','المبني':'المبنى','ومستوي':'ومستوى','وفى':'وفي',
 'اعمال':'أعمال','الاعمال':'الأعمال','لاعمال':'لأعمال','اعداد':'إعداد','واعداد':'وإعداد','اجراء':'إجراء',
 'اصلاح':'إصلاح','الاسطح':'الأسطح','والاسطح':'والأسطح','والاملاح':'والأملاح','والاسوار':'والأسوار',
 'الاسوار':'الأسوار','او':'أو','الاضرار':'الأضرار','الاسقف':'الأسقف','الارشادية':'الإرشادية',
 'الاسفلتية':'الإسفلتية','اسفلتية':'إسفلتية','الاتربة':'الأتربة','والاتربة':'والأتربة','الاغطية':'الأغطية',
 'الامطار':'الأمطار','اول':'أول','والارضيات':'والأرضيات','احواض':'أحواض','واوراق':'وأوراق',
 'والاثاث':'والأثاث','الاوساخ':'الأوساخ','والاوساخ':'والأوساخ','اثاث':'أثاث','الانسان':'الإنسان',
 'والاشجار':'والأشجار','الاشجار':'الأشجار','ان':'أن','وابقائها':'وإبقائها','واحجامها':'وأحجامها',
 'الانارة':'الإنارة','بإستبدال':'باستبدال','انجاز':'إنجاز','الاسيد':'الأسيد','الالكترونية':'الإلكترونية',
 'اسقاطات':'إسقاطات','والايضاح':'والإيضاح','الايضاح':'الإيضاح','والاشعار':'والإشعار','المنشاة':'المنشأة',
 'الاول':'الأول','الارضي':'الأرضي','الاعمال.':'الأعمال.',
}
d = pymupdf.open(SRC)
out = []; log = {}
def fix(text):
    def rep(m):
        w = m.group(0)
        if w in FIX:
            log[(w, FIX[w])] = log.get((w, FIX[w]), 0) + 1; return FIX[w]
        return w
    return re.sub(r'[؀-ۿ]+', rep, text)
for pn, p in enumerate(d, 1):
    raw = p.get_text('rawdict', flags=pymupdf.TEXT_INHIBIT_SPACES)
    for b in raw['blocks']:
        for l in b.get('lines', []):
            spans = l['spans']
            chars = [[c['c'], list(c['bbox']), s] for s in spans for c in s['chars']]
            i = 0
            while i < len(chars) - 1:  # lam-alef
                if chars[i][0] in ALEFS and abs(chars[i][1][2] - chars[i][1][0]) < 0.05 and chars[i + 1][0] == 'ل':
                    chars[i], chars[i + 1] = chars[i + 1], chars[i]; chars[i + 1][1] = [chars[i][1][0], chars[i][1][1], chars[i][1][0], chars[i][1][3]]; i += 2; continue
                i += 1
            # rebuild spacing from geometry: the export emits space glyphs out of
            # place, but the visible gap stays where the word break is
            ink = [ch for ch in chars if ch[0] != ' ']
            chars = []
            for ch in ink:
                if chars:
                    prv = chars[-1]
                    if prv[0] != ' ' and abs(ch[1][2] - ch[1][0]) > 0.05:
                        gap = prv[1][0] - ch[1][2]
                        if gap > 0.12 * ch[2]['size'] and gap < 25:
                            chars.append([' ', [ch[1][2], ch[1][1], prv[1][0], ch[1][3]], ch[2]])
                chars.append(ch)
            # split into segments at large gaps (side-by-side cells)
            segs = [[]]
            for ch in chars:
                if segs[-1] and ch[0].strip() and not ch[0].isdigit():
                    last = next((c for c in reversed(segs[-1]) if c[0].strip() and not c[0].isdigit()), None)
                    if last and last[1][0] - ch[1][2] > 25:
                        segs.append([])
                segs[-1].append(ch)
            for seg in segs:
                text = ''.join(c for c, _, _ in seg).strip()
                if not text: continue
                ink = [c for c in seg if c[0].strip()]
                s0 = max(spans, key=lambda s: len(s['chars']))
                out.append(dict(page=pn, text=fix(text), raw=text,
                    x0=round(min(c[1][0] for c in ink), 1), x1=round(max(c[1][2] for c in ink), 1),
                    y0=round(min(c[1][1] for c in ink), 1), y1=round(max(c[1][3] for c in ink), 1),
                    origin_y=round(ink[0][2]['origin'][1], 1), size=round(ink[0][2]['size'], 2),
                    color='#%06x' % ink[0][2]['color'], font=ink[0][2]['font']))
json.dump(out, open('source_lines.json', 'w'), ensure_ascii=False, indent=0)
with open('source_lines.txt', 'w') as f:
    for i, o in enumerate(out):
        f.write(f"{i:4d} p{o['page']:02d} x{o['x0']:6.1f}-{o['x1']:6.1f} y{o['origin_y']:6.1f} s{o['size']:5.1f} {o['color']} | {o['text']}\n")
with open('spelling-fixes_v05.txt', 'w') as f:
    for (a, b), n in sorted(log.items(), key=lambda x: -x[1]): f.write(f'{a} -> {b}  x{n}\n')
print(len(out), 'lines;', sum(log.values()), 'fixes')
