# Build notes — labih-fast-logistics company profile v01 (2026-12-14)

## Files
- `labih-fast-logistics_company-profile_screen_ar-en_v01.pdf` (11 pages, 297×210 mm, RGB, screen)
- `labih-fast-logistics_company-profile_screen_ar-en_v01.html`: the editable source, with assets linked from `assets/`
- `_work/build_profile_v01.py` builds the HTML and writes the icon SVGs; `_work/render_v01.sh` runs the build, the export, the Arabic check, the previews and the contact sheet
- `_work/preview_v01/` (Chromium/PyMuPDF previews), `_work/preview_v01_poppler/` (second renderer), `_work/contact-sheet_v01.png`, `_work/contact-sheet_v01_poppler.png`
- `assets/fonts/tajawal/` (OFL), `assets/logo/`, `assets/partners/` (8 logos, copied byte-for-byte), `assets/icons/` (10 original SVG icons)

## Page list (final)
1 Cover · 2 Contents · 3 About · 4 Vision & Mission · 5 Our Services · 6 Order Delivery · 7 Parcel Delivery · 8 How We Work · 9 Why Labih · 10 Delivery Platforms + Partners in Success (two labelled groups) · 11 Back cover. Nothing was merged and no section was added.

## Visual system (working; see `04-identity/03-system/`)
- Colours sampled from the logo: blue #0651A8, green #0DA647, navy #07143A, grey #565656, plus agency tints of the blue.
- Motif: the 20° slant measured on the wordmark, for panels, pillars and the card cut-offs; the three speed lines (blue, green, blue) with roots on the slant; dashed route lines between a green-ring pickup pin and a drop pin; abstract street-block maps that show no real place.
- Illustrations are original flat vectors: van, scooter with courier, parcels, order bag, and a phone with live tracking. Vehicles carry no logo or livery, so nothing implies a real fleet. Icons: 10 drawn on one 48 grid with a 2.4 stroke, navy with a green accent.
- Type: Tajawal (static files) for both scripts. H1 is 30 pt AR / 21 pt EN; AR body 12.5–13 pt at line height 1.65–1.75; no tracking on Arabic (tracking only on the small uppercase Latin labels); Western numerals. Arabic blocks are set right and English blocks left. The step and pillar captions are centred in their columns.
- The How We Work sequence reads right to left (01 on the right) under the Arabic rules. The vehicle illustrations face right, as the logo's own motion does.

## Logo method
- Wordmark «لبيه» with speed lines: a **vector trace** (`04-identity/02-logo/labih_wordmark_working-trace_v01.svg`). Method: per-pixel alpha recovered against the measured paper colour, upscaled 8x, Gaussian-smoothed (σ 1.5 native px), then traced with vtracer as a blue silhouette with a green layer on top. Overlay proof against the original: IoU 0.995, max deviation 1.25 native px, p99 1.0 px (`_work/overlay_trace-vs-original_v01.png`, `_work/overlay_diff-map_v01.png`, `_work/trace_metrics_v01.txt`). There is slight micro-waviness on the long diagonals, visible only above about 3x the native size. The shapes were not restyled. The bottom speed line has a faint lighter tint toward its tail in the raster; the trace uses flat blue.
- Text lines under the wordmark: a **cleaned raster** (4x Lanczos upscale of the 1254 px source, background removed to transparency, edge colour snapped to the palette). Native resolution as used: about 223 ppi on the cover (logo 112 mm) and about 240 ppi on the back cover (104 mm). That is sharp on screen, but too low for large print.
- On the page, the two parts are positioned at their native coordinates, so the lockup is exactly as supplied.

## Checks run
- `check_arabic_pdf.py --expect "لبيه"`: **PASS**. Fonts embedded: Tajawal Regular, Medium, Bold and ExtraBold, with no fallback. 0 presentation-form characters.
- PDF text search: the only digits are the page, section and step numbers 01–10. No TBC, no lorem, no OTLOBNY or «اطلبني», no "draft", no credits or captions.
- Every page viewed at 110 dpi in the Chromium-based previews, and all pages re-rendered in Poppler (pdftoppm) as the second viewer, which showed the same result.
- Partner logos are shown at equal optical size (scaled by the square root of the ink-box area) on identical white tiles. Tasty.SA is used as supplied, on its own yellow tile.

## Known limits / not done
- Screen version only. No print PDF/X with CMYK, bleed and crop marks was made (it was not requested).
- The Arabic copy has not yet been proofread by a native reader.
- The vision, mission and all copy tagged agency-draft need the owner's approval (see `content-outline.md`).
