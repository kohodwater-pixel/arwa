# Build notes — labih-fast-logistics company profile v03 (2026-12-14)

v03 is v02 plus one page, «أسطولنا» / Our Fleet. The v02 files are untouched.

## Changes (only these)
1. **New p9 «أسطولنا» / Our Fleet**, placed between «كيف نعمل» and «لماذا لبيه».
   - The client's fleet visual (`assets/photos/photo_fleet_scooter-car-van_2026-12-14.png`, a byte-identical copy of `_originals/`) is placed whole across the 261 mm text width. Nothing is cropped or retouched, and the makers' badges and model plates are untouched. Effective resolution is **187 ppi**. The image is drawn with `mix-blend-mode: multiply` and its outer margins are feathered with a CSS mask; both are render-only and change no image pixels. The image ground measures 253–254 against the page's 255, so no edge is visible.
   - A slanted light-blue floor band sits under the tyres, with a speed-lines accent.
   - The title is in both languages, with the neutral line «مركبات مجهزة لتوصيل الطلبات والطرود.» / "Vehicles equipped for order and parcel delivery." (CD wording).
   - Three labels: دراجة توصيل / Delivery scooter · سيارة / Car · فان / Van.
2. **Renumbering.** Why Labih is now 10, Platforms and Partners 11, Contact 12, and the back cover is p13. The contents page has ten rows (step 13.9 mm) and a new route stop; the drop pin is now above stop 12.

## Vehicle branding inspected at full resolution (crops in `_work/fleet-inspect_v03/`)
- **Scooter box, car door, van side:** the «لبيه» wordmark, «شركة لبيه السريع التجارية» and "LABIH FAST LOGISTICS" are spelled correctly and legible. They deviate from the supplied logo in style only:
  - all three speed lines are green (the logo has blue, green, blue);
  - "LABIH FAST LOGISTICS" is set in a condensed typeface, not the logo's wide tracked one, and its side dashes are green on both ends;
  - the tagline line is absent.
  There are small stray marks beside the dashes on the box (right of the Latin line), the car door (a blue dash above the right green dash) and the van (above the left dash). At page size they are about 0.3 mm and not noticeable.
- **Scooter body panel (rear side, under the small «لبيه» wordmark):** the line beneath the wordmark is **illegible pseudo-Arabic text**, not the company name. See `_work/fleet-inspect_v03/scooter-body_x4.png` and `scooter-body_native.png` (source px region x 195–370, y 430–520). On the page it renders about 2 mm tall and reads as a grey squiggle. It was not fixed, as instructed.

## Verification
- `check_arabic_pdf.py --expect "لبيه"`: **PASS**, with Tajawal Regular, Medium, Bold and ExtraBold.
- 13 pages. The contents numbers 03–12 match the folios 03–12. The email is still exactly `logistcs@labihfast.com` and the phone `054 955 5514`. No TBC, lorem or OTLOBNY.
- Pages 1–8 and the back cover match v02, differing only by 1-level render noise. Pages 10–12 differ only in their folio numbers.
- I viewed p2 and p9 at full size (`_work/preview_v03/`, `_work/contact-sheet_v03.png`).
