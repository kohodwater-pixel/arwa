# Build notes — labih-fast-logistics company profile v02 (2026-12-14)

v02 is v01 plus the client's contact details. The v01 files are untouched.

## Changes (only these)
1. **New p11 «تواصل معنا» / Contact.** It uses the v01 service-page master: a navy slanted panel with a green strip, street blocks, a route from the pickup pin to a large drop pin, and speed lines. It has three rows and nothing else (client-supplied, 2026-12-14):
   - الهاتف / Phone: `054 955 5514`. The local form is used, once; the international form is not used.
   - البريد الإلكتروني / Email: `logistcs@labihfast.com`, typed exactly as the client wrote it. The spelling "logistcs" is to be confirmed by the CD with the client.
   - المدينة / City: المدينة المنورة / Al Madinah Al Munawwarah.
   - The phone and email are each wrapped in `<bdi dir="ltr">` so they read left to right inside the RTL page. One new icon was added (`mail`, same stroke style).
2. **Contents (p2):** a new row and route stop «11 تواصل معنا / Contact». The row step is 15.4 mm (it was 17) so nine rows fit, and the drop pin moved to follow stop 11.
3. **Back cover (now p12):** one small line «المدينة المنورة» under the English tagline, in blue at 10.5 pt. It sits well.

## Verification
- `check_arabic_pdf.py --expect "لبيه"`: **PASS**, with Tajawal Regular, Medium, Bold and ExtraBold embedded.
- PDF text holds exactly one email, `logistcs@labihfast.com`, and the phone `054 955 5514` once. No TBC, lorem or OTLOBNY.
- The contents numbers 03–11 match the footer folios 03–11, and there are 12 pages.
- Pages 1 and 3–10 are pixel-identical to v01 (rendered at 40 dpi). The back cover differs only by the city line.
- I viewed p2, p11 and p12 at full size (`_work/preview_v02/`, `_work/contact-sheet_v02.png`).

## Files
`labih-fast-logistics_company-profile_screen_ar-en_v02.html` / `.pdf`, `_work/build_profile_v02.py`, `_work/render_v02.sh`, `assets/icons/labih_icon_mail_v01.svg` (written by the build).
