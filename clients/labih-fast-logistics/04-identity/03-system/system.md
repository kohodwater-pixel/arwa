# Labih Fast Logistics — working visual system v01

Status: **working**, built only from the supplied logo for the company profile v01, and not yet approved by the client. Values are in `tokens.json`.

## Colours (sampled from the supplied logo)

| Name | HEX | RGB | Where it comes from in the logo | Use |
|---|---|---|---|---|
| Labih Blue | #0651A8 | 6 81 168 | «لبيه», outer speed lines, LABIH | primary colour, large panels, headings in English |
| Labih Green | #0DA647 | 13 166 71 | centre speed line, FAST, tagline bullets | accent only; 3.2:1 on white, so never use it for body text |
| Labih Navy | #07143A | 7 20 58 | «شركة لبيه السريع التجارية» | text, dark grounds, depth |
| Labih Grey | #565656 | 86 86 86 | LOGISTICS, tagline line | secondary text |

The CMYK values are estimates and the Pantone references are candidates; both are listed in `tokens.json` and must be checked on a printed proof. The tints in `tokens.json` (blue-050 to blue-400, green-100) were added by the agency and do not appear in the logo.

## The motif: motion and precision, taken from the logo

- **Slant 20°.** The wordmark leans forward by 19.9° (measured on the alef). Panels, image masks and dividers use the same angle, with the top edge shifted to the right.
- **Three speed lines.** From top to bottom they are blue, green, blue, with lengths in the ratio 0.76 : 1 : 0.91. Each line runs from a point at the tail to full thickness at the root, and the root is cut on the 20° slant. The tails sit on the left, as in the logo. The device is used for dividers and motion accents and is never redrawn into a new logo.
- **Route.** A dashed blue line with round caps runs from a pickup pin (green ring) to a drop pin (solid blue). It repeats across the pages as the journey of an order or a parcel. The maps are abstract and show no real places.
- **Icons.** One set on a 48-unit grid, drawn with a 2.4 stroke and round caps and joins, in navy with one green accent: scooter, van, parcel, order bag, pin, clock, shield, phone tracking, handover and check. They are original drawings, kept in `06-profiles/assets/icons/`.

## Typeface

**Tajawal** (SIL OFL 1.1) is used for Arabic and for Latin. I compared it with Cairo and IBM Plex Sans Arabic against the lettering of «شركة لبيه السريع التجارية». Tajawal is the closest match: it has the same geometric forms, flat terminals, ع and ة, and Tajawal Light matches the thin tagline line. Using one family for both scripts keeps the stroke and tone matched, and its Latin is geometric like "LABIH FAST LOGISTICS".

Hierarchy (pt): Arabic display 44 with Latin 30, H1 34/24, H2 19/15, body 12.5/10.5, labels 9/7.5. Arabic is set about 15–20% larger than Latin so the two read at the same size. Arabic body text has a line height of 1.75 and is never tracked. Numerals are Western.

## Logo files (working extractions, pending the client's source file)

These files are in `04-identity/02-logo/`:
- `labih_wordmark_working-trace_v01.svg` is a vector trace of «لبيه» with its speed lines. Against the original it scores IoU 0.995 and deviates by at most 1.25 px at native size. The proof is in `_work/overlay_trace-vs-original_v01.png` and `_work/overlay_diff-map_v01.png`.
- `labih_logo-full_working-extraction_transparent_v01.png`, `labih_wordmark_…png` and `labih_logo-text_…png` are the raster cut-outs at 4x on a transparent background.
- The text lines under the wordmark are **not** vectorised. They stay raster, which is sharp for screen use at the profile's sizes but too soft for large print. A vector source from the client is still needed.
