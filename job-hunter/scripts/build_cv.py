#!/usr/bin/env python3
"""Build an ATS-friendly DOCX CV (or cover letter) for the Job Hunter system.

  python3 job-hunter/scripts/build_cv.py <cv.json>            -> CV docx next to the json
  python3 job-hunter/scripts/build_cv.py --letter <letter.md> -> letter docx next to the md

ATS format: single column, no tables, images, text boxes or header/footer content;
standard headings; Arabic documents are set right-to-left.
cv.json keys: lang ("en"|"ar"), output, headline, summary, competencies[], experience[{title,
company, location, dates, bullets[]}], education[], courses[], languages.
Contact details come from job-hunter/private/contact.json.
"""
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

ROOT = Path(__file__).resolve().parent.parent
HEAD = {
    "en": {"summary": "PROFESSIONAL SUMMARY", "comp": "KEY COMPETENCIES", "exp": "PROFESSIONAL EXPERIENCE",
           "edu": "EDUCATION", "courses": "TRAINING & COURSES", "lang": "LANGUAGES"},
    "ar": {"summary": "الملخص المهني", "comp": "المهارات الأساسية", "exp": "الخبرات العملية",
           "edu": "التعليم", "courses": "الدورات التدريبية", "lang": "اللغات"},
}
FONT = {"en": "Calibri", "ar": "Arial"}


def contact():
    p = ROOT / "private" / "contact.json"
    if not p.exists():
        sys.exit("missing job-hunter/private/contact.json (name, phone, email) - ask the candidate")
    return json.loads(p.read_text(encoding="utf-8"))


class Doc:
    def __init__(self, lang):
        self.lang, self.rtl = lang, lang == "ar"
        self.d = Document()
        for s in self.d.sections:
            s.top_margin = s.bottom_margin = Cm(1.7)
            s.left_margin = s.right_margin = Cm(1.9)
        st = self.d.styles["Normal"]
        st.font.name = FONT[lang]
        st.font.size = Pt(10.5)
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        rf.set(qn("w:cs"), FONT[lang])

    def para(self, text="", bold=False, size=None, align=None, space_after=2, color=None, bullet=False):
        p = self.d.add_paragraph(style="List Bullet" if bullet else None)
        pf = p.paragraph_format
        pf.space_after, pf.space_before = Pt(space_after), Pt(0)
        pf.line_spacing = 1.25 if self.rtl else 1.08
        if self.rtl:
            bidi = OxmlElement("w:bidi")
            p._p.get_or_add_pPr().append(bidi)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if align == "center" else WD_ALIGN_PARAGRAPH.LEFT  # LEFT = start side; with bidi it renders right
        elif align == "center":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if text:
            self.run(p, text, bold, size, color)
        return p

    def run(self, p, text, bold=False, size=None, color=None):
        r = p.add_run(text)
        r.bold = bold
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = RGBColor(*color)
        rpr = r._r.get_or_add_rPr()
        if self.rtl:
            rpr.append(OxmlElement("w:rtl"))
            if bold:
                rpr.append(OxmlElement("w:bCs"))
            if size:
                sz = OxmlElement("w:szCs")
                sz.set(qn("w:val"), str(int(size * 2)))
                rpr.append(sz)
        return r

    def heading(self, text):
        p = self.para(text, bold=True, size=11.5, space_after=3, color=(0x1F, 0x3A, 0x5F))
        p.paragraph_format.space_before = Pt(9)
        ppr = p._p.get_or_add_pPr()
        bdr = OxmlElement("w:pBdr")
        b = OxmlElement("w:bottom")
        for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "1F3A5F")):
            b.set(qn("w:" + k), v)
        bdr.append(b)
        ppr.append(bdr)


def build_cv(path):
    cv = json.loads(Path(path).read_text(encoding="utf-8"))
    lang = cv.get("lang", "en")
    c, H, doc = contact(), HEAD[lang], Doc(lang)
    doc.para(c["name_ar" if lang == "ar" else "name_en"], bold=True, size=18, align="center", space_after=1)
    doc.para(cv["headline"], size=11, align="center", space_after=1)
    doc.para(f'{c["city_ar" if lang == "ar" else "city_en"]}  |  {c["phone"]}  |  {c["email"]}', align="center", space_after=4)
    doc.heading(H["summary"])
    doc.para(cv["summary"], space_after=3)
    doc.heading(H["comp"])
    doc.para(("، " if lang == "ar" else ", ").join(cv["competencies"]), space_after=3)
    doc.heading(H["exp"])
    for e in cv["experience"]:
        p = doc.para(space_after=0)
        p.paragraph_format.space_before = Pt(5)
        doc.run(p, e["title"], bold=True)
        doc.run(p, f'  |  {e["dates"]}')
        doc.para(e["company"] + (f' — {e["location"]}' if e.get("location") else ""), space_after=1, color=(0x44, 0x44, 0x44))
        for b in e["bullets"]:
            doc.para(b, bullet=True, space_after=0)
    doc.heading(H["edu"])
    for x in cv["education"]:
        doc.para(x, space_after=1)
    doc.heading(H["courses"])
    for x in cv["courses"]:
        doc.para(x, bullet=True, space_after=0)
    doc.heading(H["lang"])
    doc.para(cv["languages"])
    out = Path(path).parent / cv["output"]
    doc.d.save(out)
    print(out)


def build_letter(path):
    text = Path(path).read_text(encoding="utf-8")
    lang = "ar" if len(re.findall(r"[؀-ۿ]", text)) > len(text) / 4 else "en"
    doc = Doc(lang)
    for block in re.split(r"\n\s*\n", text.strip()):
        block = block.strip()
        if block.startswith("<!--") or block.startswith("#"):
            continue
        for i, line in enumerate(block.split("\n")):
            doc.para(line.strip().replace("**", ""), space_after=0 if i < block.count("\n") else 9)
    out = Path(path).with_suffix(".docx")
    doc.d.save(out)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--letter":
        build_letter(sys.argv[2])
    elif len(sys.argv) == 2:
        build_cv(sys.argv[1])
    else:
        sys.exit(__doc__)
