# Wonder Car — story offer template (v01)
Log 2026-12-22: client asked for a blank story-size offer design, then added «العرض بمناسبة نهاية العام»; second file exported with only the headline «عروض نهاية العام» and the tag «في وندر كار» filled.

- 1080 × 1920 and @2x 2160 × 3840. Content sits between y 250 and y 1670 (story safe areas).
- To fill: put text inside the element with the matching id in the HTML. Styles are in `assets/story.css`.
  Ids: headline (add class `three` for 3 lines), tag, offer-title, offer-sub (2 lines), discount, package-title, row-1 … row-8, price-1-label / price-1-value … price-3, badge, contacts (3 lines). For multi-line text use `<span>line<br>line</span>`.
- Unused list rows: delete the `<li>`.
- `_work/INTERNAL-TEST_*` are dummy-text tests, not deliverables. Rebuild: `python3 _work/build.py && node _work/render.cjs` (overwrites the HTML).
- Reference (`_originals/reference_story-offer_other-brand_2026-12-22.jpg`): information structure only.
- Type: Cairo (SIL OFL). Car: client's SUV, clean cutout with the small roofline dip corrected.
