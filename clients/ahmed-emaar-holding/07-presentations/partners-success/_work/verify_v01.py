import sys, re
from pathlib import Path
from pptx import Presentation
W=Path(__file__).resolve().parent;C=W.parent.parent.parent
a=Presentation(C/'_originals/presentation_partners-success_client_2026-12-29.pptx');b=Presentation(W.parent/'ahmed-emaar-holding_presentation_partners-success_ar_v01.pptx')
def ex(s):
    o=[]
    for x in s.shapes:
        g=(x.name,x.left,x.top,x.width,x.height)
        if x.has_text_frame:o.append((g,[[r.text for r in p.runs] for p in x.text_frame.paragraphs],re.findall(r'(?:sz|rtl|algn)="[^"]*"',x._element.xml)))
        elif x.has_table:o.append((g,[[c.text for c in r.cells] for r in x.table.rows]))
        elif x.name!='Logo':o.append((g,None))
    return o
print('slides',len(a.slides),len(b.slides),'size',b.slide_width,b.slide_height,b.slide_width/b.slide_height)
for i,(s,t) in enumerate(zip(a.slides,b.slides),1):
    n=lambda q:(q.notes_slide.notes_text_frame.text if q.notes_slide.notes_text_frame else '') if q.has_notes_slide else ''
    print(i,'text+geometry+sizes identical:',ex(s)==ex(t),'notes identical:',n(s)==n(t));[print('   diff:',p[0],'->',q[0],'text same:',p[1]==q[1]) for p,q in zip(ex(s),ex(t)) if p!=q]
x=''.join(s._element.xml for s in b.slides);print(sorted(set(re.findall(r'typeface="([^"]*)"',x))),sorted(set(re.findall(r'srgbClr val="(\w+)"',x))),'spc=' in x)
