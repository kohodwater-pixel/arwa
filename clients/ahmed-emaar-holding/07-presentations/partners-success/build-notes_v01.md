# شركاء نجاح — build notes v01

- Source: `_originals/presentation_partners-success_client_2026-12-29.pptx` (not edited). Visual identity changed only; text, order, positions and text sizes are the client's.
- Colours: navy #102232, gold #D4A95F, white; supporting tints #1C3549 (panels on navy), #F6F7F8 (slide background), #D9DEE3 (rules), #46586A (secondary text). Navy, gold and logo are PROVISIONAL, sampled from the client's board.
- Swaps: orange and yellow became gold; orange backgrounds became navy; the cover's play triangle was replaced by the logo inside the same circle; closing cards have a gold outline.
- Logo: `04-identity/02-logo/` v02 files, unaltered, placed as PNG.
- Font: Cairo Regular and Bold (SIL OFL), embedded in the PPTX and supplied in `fonts/`. If PowerPoint does not show Cairo, install those files. The phone number is also in Cairo, not Inter: Inter sits about 6 pt lower than the name beside it.
- Rebuild: `python3 _work/build_v01.py`, `python3 _work/verify_v01.py`, `bash _work/render_v01.sh`.
- Slide 8: cell padding and line spacing adjusted for Cairo; row heights unchanged. Slide 5: left inset added to keep the client's line break.
- Slide 9: the phone number is aligned to the left margin of the slide, where it starts in the source.
