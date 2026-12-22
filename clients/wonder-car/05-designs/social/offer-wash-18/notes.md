# Wonder Car — offer posts, wash 18 SAR

Current version: **v03** (2026-12-22): same designs as v02, with the car swapped for the clean cutout `assets/wonder-car_photo_black-suv_cutout-clean_logo-plate.png` (made by `../year-end-packages/_work/zones.py`). The v02 cutout had roof specks and a hole in the bumper trim, so the cutout check described below was wrong. Rebuild with `_work/build_v03.py` and `VER=v03`. v02 is in `_archive/`. v01 (built on the client's earlier dark photo) is in `_archive/`, with the reason recorded there.

## v02: what changed
The client sent a new car image («حط هذي السيارة ابدع»): a black SUV, three-quarter front view (`_originals/photo_black-suv_client_2026-12-19.png`). This car is now the hero of all four posts. The earlier dark photo is no longer used.

## Car cutout (worked on a copy; the original is untouched)
- The checkerboard in the source is baked into the RGB pixels. It was removed this way: grey/white pixels connected to the image border were flood-filled; holes inside the car were filled (this keeps the headlights and chrome); the edge alpha was computed from the local background against the car colour; then the edges were decontaminated and feathered by 0.6 px. Script: `_work/cutout.py`.
- Checked at 2x on white, red and black (`_work/cut_*.png`, `_work/z*.png`): no checker squares along the roof, mirrors or wheels, or under the body; the headlights are intact.
- The plate area was blank in the client's image. A clean Wonder Car logo plate was perspective-fitted onto it, as the reference post does (`_work/plate_suv.py`). No number appears anywhere. Nothing else on the car was altered: the maker's emblems stay, and the car is not mirrored.
- Assets: `assets/wonder-car_photo_black-suv_cutout.png` (plain cutout, blank plate) and `assets/wonder-car_photo_black-suv_cutout_logo-plate.png` (the one used in the posts).

## Ground and light (built in SVG/CSS, no stock imagery)
- Contact shadow: a blurred ground polygon through the tyre contact points, plus tight shadows at each tyre.
- Floor reflection: the car reflected across each ground line (left side and right side separately), then faded and blurred.
- Accents: red glow, the logo's three slanted bars behind the car (dark and light posts), red floor lines and a studio light strip (shine post).

## The four posts (1080 × 1350 + @2x 2160 × 2700, PNG sRGB, HTML source)
| Variant | Composition |
|---|---|
| `black-hero` | Dark and dramatic: black background, red glow, giant logo bars behind the car, the car large across the middle, offer panel (red price block) below, CTA line. |
| `price` | Red and price-led: a giant «18» with the riyal sign; the car in front of the lower part of the 18. A black bottom bar holds «السعر واحد وبس» and «صغيرة - كبيرة - SUV». |
| `shine` | Headline-led: «سيارتك تستاهل ترجع تلمع من جديد» in three lines, «تلمع» in red; the car on a glossy studio floor with a light strip; compact offer row. |
| `light` | Closest to the reference post: white background, colour logo, headline block, white offer card; the car breaks out over the card's bottom edge, with red logo bars behind it; black CTA pill. |

## Copy used (only the brief's lines)
«عرض ما يتفوّت!» «في وندر كار» «سيارتك تستاهل ترجع تلمع من جديد» «غسيل جميع أحجام السيارات» «صغيرة - كبيرة - SUV» «السعر واحد وبس» «18» + riyal sign «لا تفوّت الفرصة وخلي سيارتك جاهزة لكل مشاويرك بأفضل مظهر». The CTA line is left out on `price` and `shine` (space and one message). No date, phone, address or new claim.

## System
Colours: #BD2025 (logo red), #7E1216, black, white. Type: Cairo 600–900 (SIL OFL), Western numerals, no Arabic letter-spacing. The riyal sign is U+20C1 from IBM Plex Sans Bold (SIL OFL). The logo is the exact vector from the letterhead (`04-identity/02-logo/`).

## Reference check
`02-research/ad-references_wash-offer-posts_2026-12-19.md`. In v02: the price appears inside the picture (`price`), there is one idea per post, and the headline speaks to the owner's pride (`shine`). The "Avoid" list was followed; nothing was copied.

## Build
`python3 _work/build_v02.py` writes the HTML; `VER=v02 node _work/render.cjs black-hero price shine light` exports the PNGs. Contact sheet: `_work/contact_sheet_v02.png`.

## Assumptions and limits
- The offer is unchanged (18 SAR, all sizes).
- The client supplied the SUV image. Its origin and rights (for example a manufacturer press image) are not known to the agency. It shows the maker's badges.
- The cutout's hood edge has slight stair-stepping inherited from the source at 2x.
- The HTML loads fonts from the repo's `assets/fonts/` by relative path. Run `collect_html.py` before delivering the sources.
