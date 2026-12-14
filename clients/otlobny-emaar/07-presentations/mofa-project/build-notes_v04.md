# Build notes — MoFA project proposal — v04

Date: 2026-12-14. Built by `_work/build_mofa_v04.py`, which is the v03 script with changes to page 21 only. v03 itself is unchanged. Comparing the text of v03 and v04 page by page, only p21 differs.

## Page 21 — female cleaners' uniform

- **New image.** The client's photo `_originals/client-uploads_2026-12-14/photo_uniform-female-cleaner_front.webp` (1024 × 1536) replaces both old samples: the watermarked front and the back.
  - Converted unchanged to `assets/img/photo_uniform-female-cleaner_front.png`.
  - The version used on the page, with the corrected chest badge, is `assets/img/photo_uniform-female-cleaner_front_logo.png`.
- **Chest badge.** The image's generated badge content (an approximate wordmark plus garbled lines) is removed.
  - The badge interior was repainted with a smooth white surface fitted to the badge's own light pixels, so the light fall-off is kept.
  - The real `otlobny-emaar_logo_wordmark-colour_ar_v01.svg` is placed on it, wordmark alone: 63 × 26 px in the image, fitted to the badge corners with their slight skew, with the shading multiplied in and lightly softened.
  - No original badge text survives. Script: `_work/badge_logo_v04.py`.
  - Checks:
    - before/after crops: `_work/uniform-logo/before-after_v04_female-badge_8x.png` and `…_female-chest_2x.png`;
    - in the page at 300 dpi: `_work/uniform-logo/badge-check_v04_p21_300dpi.png`.
- **Layout.** One tall frame (250 × 362 pt) with the label «من الأمام». The «من الخلف» frame is removed because there is no back view.
- **Bullets.** The badge is on the wearer's LEFT (the viewer's right), so on this page only the two sides are swapped to match the picture:
  - «من الأمام على اليسار: شعار اطلبني»
  - «من الأمام على اليمين: شعار وزارة الخارجية» (text only)
  - «يتكون الزي من قطعتين» is kept.
  - The other two uniform pages (pp. 20 and 22) still put the OTLOBNY logo on the right, as their photos show. The deck is therefore not uniform across the three pages; the client should decide whether one standard side applies to every garment.

## Checks

- `check_arabic_pdf.py --expect "وزارة الخارجية" --expect "بالمدينة المنورة"`: PASS, Tajawal only.
- Layout check: no overflow.
- Forbidden strings are still 0 in the PDF and the HTML.
- p21 viewed at full page size and the badge at 300 dpi.
- The unused `.uni-note` CSS rule is still in the stylesheet but produces no text.
