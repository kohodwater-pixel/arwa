# Wonder Car — offer posts, wash 18 SAR (v01)

Date: 2026-12-19 · Maker: graphic-designer · Status: v01, not yet reviewed

## What was made
Four Arabic social offer posts, 1080 × 1350 px (4:5), PNG sRGB, plus a 2x PNG (2160 × 2700) of each. Built in HTML/CSS, exported with Playwright Chromium.

| Variant | Idea | Image |
|---|---|---|
| `price` | 18 is the hero. One bracket from «السعر واحد وبس» to three car-size icons (small / large / SUV), so all sizes are shown as equal under one price. Red background, black CTA bar. | No photo; generic car-size icons drawn for this post (no make or model) |
| `black-hero` | The client's black-car photo full-bleed. Headline top, offer panel at the bottom (red price block with the glass info panel). The red fender bars in the photo echo the logo bars. | Client photo, plate covered with a Wonder Car plate |
| `shine` | Headline «سيارتك تستاهل ترجع تلمع من جديد» as hero, «تلمع» in red. Below it, a tight crop of the hood reflections and the red fender. Compact offer row. | Client photo, tight crop (orig. approx. y 270–590): no plate in frame |
| `light` | Closest to the reference post: white, colour logo, black headline + red «في وندر كار», white offer card with red price block, photo in a frame slanted like the logo bars, black CTA pill. | Client photo, plate covered |

## Copy used (only lines from the brief)
«عرض ما يتفوّت!» «في وندر كار» «سيارتك تستاهل ترجع تلمع من جديد» «غسيل جميع أحجام السيارات» «صغيرة - كبيرة - SUV» (split into three labels on `price`) «السعر واحد وبس» «18» + riyal sign «لا تفوّت الفرصة وخلي سيارتك جاهزة لكل مشاويرك بأفضل مظهر». `shine` leaves out the CTA line, to keep one message. No date, phone, address or new claim.

## System
- Colours: logo red #BD2025 (sampled from the letterhead vector), deep red #7E1216, black #0A0B0C, white, paper #F4F4F3.
- Type: Cairo (SIL OFL), weights 600–900. Western numerals. No letter-spacing on Arabic; no kashida.
- Riyal sign: the Unicode Saudi riyal sign U+20C1 as drawn in IBM Plex Sans Bold (SIL OFL, from `assets/fonts/`). It is placed to the left of the numeral, as on the reference post.
- Only graphic device: the logo's three slanted bars (background on `price`, frame slant on `light`). No starbursts, stickers, foam, splash, dust writing or birds.
- Logo top-left on every post. On red (`price`) it sits on a white tab, because the logo's red bars disappear on red.

## Reference check
Follows `02-research/ad-references_wash-offer-posts_2026-12-19.md`: observation 1 (the price is shown inside the picture: `price`), observation 2 (one idea per post across the set), observation 3 (owner pride, the client's own Saudi lines: `shine`). Its "Avoid" list was followed. Nothing was copied from any reference.

## Files
- Posts: `wonder-car_offer-post_<price|black-hero|shine|light>_ar_v01.png` / `@2x.png` / `.html`
- `assets/offer.css` (shared styles), `assets/wonder-car_logo_*_en_v01.svg`, `assets/wonder-car_photo_black-car_plate-covered.jpg`
- Logo extracted to `04-identity/02-logo/wonder-car_logo_full-colour_en_v01.svg` and `wonder-car_logo_white_en_v01.svg`. These are the exact vector paths from the letterhead PDF (PyMuPDF). The white version only recolours the black parts to white; the red is unchanged.
- `_work/`: render script, plate-cover script, check crops, contact sheet.

## Assumptions
- The offer (18 SAR, all sizes) is still current (taken from the client's reference post, as the brief states).
- The plate is covered by a clean plate carrying the Wonder Car logo. The reference post does the same.
- The HTML loads its fonts from the repo's `assets/fonts/` by relative path. Run `collect_html.py` before delivering the sources.

## Known limits
- The client photo is 900 × 1600 px and is scaled up to 1.2x (`black-hero`, `light`) and 1.45x (`shine`). It looks slightly soft at 1x, and more so in the 2x files. A higher-resolution original from the client would fix this.
- The photo shows the car maker's emblem on the wheel centre cap (client's own photo; not removed).
