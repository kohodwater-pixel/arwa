# Build notes — MoFA project proposal — v02

Date: 2026-12-14. v01 is left as it was.

The only change from v01: the caption «صورة توضيحية» under the uniform photos is removed on pages 20, 21 and 22. This follows the client's standing instruction of 2026-11-15 in brand-context.md: no captions under any image. The small labels «من الأمام» and «من الخلف» stay, because they were in the client's own deck.

Built with `_work/build_mofa_v02.py`, which is v01's build script with the output name changed and the caption line removed.

Checks:
- `check_arabic_pdf.py --expect "وزارة الخارجية"`: PASS, fonts Tajawal only.
- «توضيحية» appears 0 times in the PDF and 0 times in the HTML.
- Comparing the text of v01 and v02 page by page, only pages 20–22 differ.
- Pages 20–22 checked by eye in `_work/check_v02_uniform-pages.png`.

Text-layer note: an extra `--expect "من الأمام"` failed, although the label is visible on all three uniform pages. Words starting with «الأ» don't come out of the text layer as that string. This affects v01 the same way.

Everything else, including open points and assumptions, is as in `build-notes_v01.md`.
