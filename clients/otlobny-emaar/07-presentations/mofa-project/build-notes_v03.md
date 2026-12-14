# Build notes — MoFA project proposal — v03

Date: 2026-12-14. v01 and v02 are unchanged. v03 is built by `_work/build_mofa_v03.py`, which is the v02 script plus the changes below.

## Changes from v02

1. **Ministry logo.**
   - Source file: `_originals/client-uploads_2026-12-14/logo_ministry-of-foreign-affairs.webp`, saved losslessly as `assets/img/logo_ministry-of-foreign-affairs.png`. It is 2000 × 1948 px, RGBA, and its pixels are identical to the source (checked).
   - It is used unaltered: no recolouring or cropping, and the aspect ratio is kept (the width follows the height).
   - Where it appears:
     - **Interior headers (pp. 2–22):** 52 pt tall (about 53 pt wide). It sits on the light ground, left of a hairline divider, with OTLOBNY lockup v03 at 130 pt wide on the other side. The page title stays inside the navy band, well clear of both marks.
     - **Cover:** 104 pt tall (about 107 pt wide), on the white band beside the lockup at 190 pt wide. The white band was raised from 126 to 140 pt.
     - **Closing page (p23):** no ministry logo.
   - The typed «وزارة الخارجية» slot used in v01 and v02 is gone.
2. **Location**, as confirmed by the client:
   - Cover title: «مشروع صيانة ونظافة / مبنى فرع وزارة الخارجية / بالمدينة المنورة». It is set on three lines at 28 pt (was 31 pt), and the contract badge moved down 14 pt.
   - p2 description: «مبنى فرع وزارة الخارجية بالمدينة المنورة والمكوّن من 6 أدوار مع السطح».
   - Footer: «مشروع صيانة ونظافة مبنى فرع وزارة الخارجية بالمدينة المنورة». The full form fits, so it was not shortened.
   - Uniform back text: «صيانة ونظافة مبنى فرع وزارة الخارجية بالمدينة المنورة».
   - The uniform bullet «من الأمام على اليسار: شعار وزارة الخارجية» is unchanged and stays text only.

## Checks

- `check_arabic_pdf.py --expect "وزارة الخارجية" --expect "بالمدينة المنورة"`: PASS, fonts Tajawal only. No text overflow, nothing under 9.5 pt.
- Forbidden strings (فقيه، سليمان، مستشفى، الميكانيكية، مساعد، Mantinance، Fakeeh، توضيحية) are 0 in the PDF and the HTML. "12" appears only as the page number of p12; in the HTML the other hits are CSS values and `data-page`.
- All 23 headers were checked on `_work/headers_v03_all-pages.png`: no collisions. Contact sheets are `_work/contact-sheet_v03_{1,2,3}.png`.
- 300 dpi crops: `_work/logo-check_v03_cover_300dpi.png` and `_work/logo-check_v03_p02-header_300dpi.png`.

## Notes

- The logo's English line "MINISTRY OF FOREIGN AFFAIRS" is light grey in the client's file. In the header it is about 3 pt tall and faint, so it is decorative rather than readable. The emblem and «وزارة الخارجية» are legible. It is left as supplied: the file must not be altered.
- In the headers the two marks are close in visual weight but not equal. The OTLOBNY lockup cannot go below its 45 mm minimum (128 pt), and the ministry logo is at the top of the 46–52 pt range it was given.
