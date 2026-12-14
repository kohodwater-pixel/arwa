# Build notes — MoFA project proposal — v05 (faithful copy of the client's deck)

Date: 2026-12-14. v01–v04 are unchanged. This version follows the client's rejection of v01–v04: his own deck is kept page for page, and only the things he named are changed.

- Source: `_originals/client-uploads_2026-12-14/otlobny_project-proposal_fakeeh-hospital_2025-2026_original.pdf` (26 pages, 780 × 540 pt).
- Output: `otlobny-emaar_project-proposal_mofa_ar_v05.pdf` (25 pages, 780 × 540 pt) and `…_v05.html` (the editable source).

## How it is built (why the shapes coincide)

Each page is the source page's own artwork with all text removed, plus only the elements the client asked to change. The source's text is then set again as live Tajawal text, line by line, on the source's measured right edge and baseline.

- **Background.** `_work/v05/prep_v05.py` produces `assets/v05/bg_pNN.jpg` at 200 dpi from `_work/v05/v05_backgrounds.pdf`. A first attempt used vector SVG backgrounds, but the SVG export drops the soft masks of the source's pattern images and shows their edges as thin lines. Those SVGs are kept in `_work/v05/_svg-backgrounds_unused/`.
- **Text.** Extracted with `_work/v05/extract_lines_v05.py`; set with `_work/v05/build_v05.py`. The PowerPoint text layer is broken in three ways, and each is repaired from glyph geometry:
  - lam-alef ligatures come out reversed;
  - space glyphs are emitted out of place;
  - side-by-side cells are merged into one line.
- **Width check.** `fit_v05.cjs` measures every line. A line set in Tajawal that runs wider than the source line is reduced to fit; nothing is enlarged.
- **Overlays.** `_work/v05/overlay_pNN.png` (v05 at 50% over the source) and the side-by-side sheets `_work/v05/side-by-side_source-vs-v05_{1..5}.png`.

## Font

The source uses Madani Arabic (commercial; the PDF carries only a subset, which is not reused). I compared Tajawal, Cairo, IBM Plex Sans Arabic and Noto Kufi Arabic against the source glyphs (`_work/v05/fonttest/compare.png`).

**Tajawal is the closest**: the same geometric construction, flat stroke ends, a similar «ة», «ع» and baseline, and similar widths. Weights used:
- Bold for headings and white titles;
- Medium for body text.

The same face replaces the few labels the source set in Tahoma, Calibri or Arial (Tahoma: «الاجتماعات»; Calibri: chart and pill numbers; Arial: one hidden label).

**Line widths.** Line breaks are the source's own, because every line is set as in the source. 26 of 332 lines are slightly smaller so they stay inside the source line's width:
- body text 12 → 10.8–12 pt (p3, p4, p5);
- p15 meeting text 14.5 → 14.1–14.3 pt;
- p17 one line 18.1 → 17.5 pt;
- uniform last-bullet line 18.1 → 15.3 pt, because the new name is longer;
- headings: p5 irrigation 29 → 28.6 pt; p14 title 29 → 28.6 pt; p14 pill text 25.4 → 24.1 pt;
- cover «قابلة للتمديد» 12.7 → 12.1 pt.

## Page map (source → v05)

Source pages 1–11 are v05 pages 1–11. Source p12 (the second staff table) is dropped. Source pages 13–26 are v05 pages 12–25. The order is otherwise unchanged.

## Every difference from the source, with the instruction behind it

| v05 page (source) | Difference | Client instruction |
|---|---|---|
| all | Typeface Tajawal instead of Madani Arabic; 26 lines slightly smaller (above) | Font not available |
| all | Spelling: hamza and alif-maqsura fixes only (list below) | Allowed: "pure spelling fixes" |
| all | Header: OTLOBNY lockup v03 in place of the old logo, 128 pt wide, right-aligned on the old logo's edge and centred on it. The old logo was 102 pt; v03 cannot go below its 45 mm (128 pt) minimum | Current logo |
| all | Header: ministry logo (unaltered PNG, 60 pt tall) centred on the old «فقيه» logo's ink | Ministry logo replaces Fakeeh's |
| 1 (1) | Top strip: «شركة اطلبني اعمار للصيانة والنظافة» set at 11 pt without letter-spacing; the source letter-spaced 9.5 pt. The English line "OTLOBNY Mantinance & Cleaning Co." is removed | 1 (company name; no invented English) |
| 1 (1) | Title: «مشروع صيانة ونظافة / مبنى فرع وزارة الخارجية / بالمدينة المنورة», three lines centred as in the source | 2 (location confirmed) |
| 1 (1) | Badge: «مدة العقد» unchanged. «12» → «3»; «شهـــر» → «أشهر»; «ميلادي» → «قابلة للتمديد». The two words moved 13 pt to the right because the single digit leaves room, which lets «قابلة للتمديد» fit at about the source size | 3 (3 months, extendable) |
| 1 (1) | The white band's old logo (old descriptor) is painted out of its image; lockup v03 (129 pt) placed there. Ministry logo (70 pt tall) in place of the Fakeeh logo | Logos |
| 7 (7) | «الصيانة الميكانيكية» block deleted: bar, table and text, including a hidden duplicate heading under it. The electronic block keeps its place; the page is not re-centred (it does not look broken) | 8 (delete mechanical) |
| 11 (11) | Staff table rebuilt with the client's five rows: مشرف موقع 1، ويتر 2، فني صيانة 1، عامل نظافة 4، عاملة نظافة 2. Same style as the source: green «الوظيفة / العدد» pills, navy rounded box, black row and column rules, 16 pt text, the source's row height. One block, centred, because five rows don't split well into the source's two blocks. No total row | 4 (staff) |
| — (12) | Second staff page dropped (no content) | 4 |
| 12 (13) | Org chart rebuilt in the source's style (green top pill and dot, navy pills with green count dots, 2 pt navy connectors): مشرف موقع 1 → عامل نظافة 4، عاملة نظافة 2، ويتر 2، فني صيانة 1 | 4 |
| 13 (14) | Title «مبنى فرع وزارة الخارجية بالمدينة المنورة والمكون من :» | 2, 5 |
| 13 (14) | Pills, using the source's device (4 pills + arrow): الدور الأول 1، الدور الثاني 2، ↓، الدور السادس 6، السطح 7. The source showed البدروم 1، الأرضي 2، الأول 3، ↓، التاسع 9. The third pill and the arrow are the source's own shapes, moved: the arrow now sits between pills 2 and 3 | 5 (6 floors with the roof) |
| 13 (14) | The client's building photo replaces the Fakeeh image in the same frame, position and size. Crop: full width, from 120 px down, showing the sign and the upper facade; no distortion. This is the only place it appears | 8 (photo) |
| 17–25 (18–26) | Bullet chip «من الامام على اليمين»: the old logo is painted out of the chip image; the current colour wordmark is placed in it (52 pt wide, the most the chip allows; just under the wordmark's 10 mm minimum height) | Current logo |
| 17–25 (18–26) | «فقيه» chip: white box kept; the ministry logo placed in it, unaltered, 27 pt tall. Checked at 300 dpi (`_work/v05/chips_p17_300dpi.png`): the emblem is clear and «وزارة الخارجية» reads at print size, so the logo was used rather than words | 9 |
| 17–25 (18–26) | Last bullet, line 2: «ونظافة مبنى فرع وزارة الخارجية بالمدينة المنورة.» (15.3 pt to fit) | 2 |
| 17, 18, 19, 20, 21, 25 (18, 19, 20, 21, 22, 26) | OTLOBNY wordmark placed on the front-view garment, wearer's right chest, about 8 cm, with the fabric's shading, unaltered otherwise. Third-party marks left as they are (the "Lazzar Uniformes" watermarks on p19; the chest text on p21, with our logo placed below it). Crops: `_work/uniform-logo/before-after_v05_*.png` and the earlier v01 crops for p18 and p22 | Client addition (logo on clothes) |
| 22, 23 (23, 24) | The illustrations already showed the old OTLOBNY wordmark (white, separate image) and the Fakeeh emblem on the garments. They are replaced in place by the current white wordmark (about 16–17 pt) and the ministry logo (10 pt tall, unaltered) | Current logo; ministry replaces Fakeeh |
| 24 (25) | The two watermarked samples (front and back) are replaced by the client's new image, in one frame of the source's style (the two frames merged). Bullets kept as in the source | Client's new image |
| — | Nothing added: no page numbers, footers, captions, closing page, hospitality page or "10" graphic | — |

### Spelling fixes applied (hamza and alif maqsura only)

These are logged in `_work/v05/spelling-fixes_v05.txt`, plus الامام→الأمام (×9, uniform bullets) and وعلي→وعلى (×1).

علي→على ×46; اعمال→أعمال ×7; المبني→المبنى ×6; الاعمال→الأعمال ×5; او→أو ×5; اجراء→إجراء ×4; and one or two each of: مبني، الاسطح، اصلاح، الاضرار، الي→إلى، الاغطية، والارضيات، انجاز، والاملاح، الاسوار، بإستبدال→باستبدال، الاسقف، الإرشادية، الإسفلتية، الأتربة، الأمطار، أول، أثاث، أحواض، وأوراق، والأثاث، الأوساخ، الإنسان، المنشأة، والأشجار، ومستوى، أن، وفى→وفي، وإبقائها، وأحجامها، الإنارة، الأسيد، وإعداد، إسقاطات، الإيضاح، والإشعار.

### Source typos left as they are (not hamza or maqsura)

- p2: «صيانة لجميع الأنواع النجارة»
- p3: «وامنه»
- p5: «مراعات»
- p6: «تشغيليه»، «الكيابل»، «قطبان»، «مرحلة الوقاية»، «في أي وقف»
- p7: «إزالة التربة»
- uniform pages: «المعتدة»
- headings keep the source's stretched letters (tatweel): «النظافـــــة»، «خطــة الطــوارئ»، «نماذج الـــزي»

## Kept as in the source but doubtful (the client decides)

- **p4 cleaning:** «والحفاظ عليها في جو معقم وجاف طوال اليوم». "Sterile" is hospital wording.
- **p8 project plan:** «لكافة مواقع العمل للمباني المشمولة بالعقد». The contract covers one building.
- **p9 HR plan:** «يقوم الكادر الإداري المساند بالمتابعة الإدارية…». The client's staff list has no administrative staff, and the administrative assistant was removed on his instruction.
- **p15 meetings:** «مكون من مدير المنطقة – كادر المشروع ويشمل: مدير المشروع. المهندسين. المراقبين. الفنيين.». There are no engineers or inspectors in the staff list, and only one technician.
- **p16 emergency:** «يتم التعامل مع الأعطال من قبل المهندس المختص» (no engineer in the team). Also «فرقة طوارئ … على مدار 24 ساعة» with 10 staff.
- **p2, p3, p6, p7 scope:** main power station and substations, roads and car parks, telephone exchange, sewage lift stations. This is broad for one maintenance technician. p3 «صيانة شاملة لجميع المضخات والصمامات والضواغط … ومكافحة الحريق» is mechanical in nature but sits under civil in the source.
- **p24 (source p25) bullets:** the bullet says the OTLOBNY logo is «من الأمام على اليمين», but the badge on the client's new image is on the wearer's LEFT. The text is kept as the source, as instructed; the picture and the text disagree on this page.

## Checks

- `check_arabic_pdf.py --expect "وزارة الخارجية" --expect "بالمدينة المنورة"`: PASS; fonts Tajawal-Bold and Tajawal-Medium only.
- Counted in the PDF text layer and in the HTML: «فقيه», «سليمان», «مستشفى», «الميكانيكية», "Fakeeh", "Mantinance", «صورة توضيحية», «ميلادي» → 0 everywhere.
- Every page was compared with its source page on the side-by-side sheets, and the overlays were spot-checked at full size (baselines and right edges coincide).
