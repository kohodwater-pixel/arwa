# Offers story retouch — notes

**Client:** dar-alulfa. **Date:** 2026-11-29. **Version:** v01 (not yet reviewed or approved).
**Source:** `_originals/dar-alulfa_offers-story_original_ar.jpg` (899 × 1599 JPEG, 4:2:0). The original was read only; it is unchanged.

## What was made

| File | Size (px) | What |
|---|---|---|
| `dar-alulfa_offers-story_no-logo-no-prices-rays-kept_ar_v01.png` / `.jpg` | 1798 × 3198 | Variant A, 2× upscale: disc + "DA" monogram removed, orange rays kept; prices 80 / 130 / 200 removed |
| `dar-alulfa_offers-story_no-logo-no-prices-rays-removed_ar_v01.png` / `.jpg` | 1798 × 3198 | Variant B, 2× upscale: disc, monogram and all nine rays removed; prices removed |
| `dar-alulfa_offers-story_no-logo-no-prices-rays-kept-1x_ar_v01.png` | 899 × 1599 | Variant A at original size |
| `dar-alulfa_offers-story_no-logo-no-prices-rays-removed-1x_ar_v01.png` | 899 × 1599 | Variant B at original size |

PNG is lossless. JPG is quality 95, 4:4:4 (no chroma subsampling). No text was typed, redrawn or changed; no copy was written.

## Method (deterministic, no generative or AI tool)

Python with PIL, numpy, scipy and OpenCV. Reproducible: `python3 _work/retouch.py` then `python3 _work/finish.py`.

- **Prices.** The digit glyphs were found by thresholding against the flat arch colour, limited to the columns between the riyal symbol and «عرض», grown 5 px (plus the faint JPEG ringing of the digits), and kept at least 2 px away from the neighbouring glyphs. Filled with a Laplace (harmonic) solve from the clean surrounding ground. The arch grounds measure perfectly flat away from text (deviation 0), so no grain was added: adding noise there would have been a visible patch.
- **Logo disc.** Circle of radius 62.5 px around (435.5, 203.5) (disc radius 57.5 plus its soft edge). Filled with a harmonic solve from the surrounding panel, with the rays excluded as a colour source so no orange bleeds in.
- **Rays (variant B only).** Nine rays detected by colour and shape. On the panel: harmonic fill. Across the arch edge: interpolation along arcs concentric with the arch, so the edge continues exactly. Over the leaves above the arch: OpenCV Telea inpainting (classical, 3 px radius).
- **Upscale.** 2× Lanczos, no sharpening. Bicubic, Lanczos and Lanczos + mild unsharp mask were compared at 300 % (`_work/upscale-compare_*`). The unsharp mask strengthened the light JPEG fringe that already surrounds the lettering, so it was not used.

## Verification (logs in `_work/verify.log`)

- Pixels changed outside the masks: **0**; maximum difference outside the masks: **0** (both variants).
- Changed areas at 1× — A: logo x 374–497, y 142–265; price 80 x 401–443, y 504–541; price 130 x 392–448, y 895–928; price 200 x 401–462, y 1188–1231. B: same three price areas; logo x 245–556, y 86–265.
- Riyal symbol and «عرض» on all three lines: maximum difference 0 (pixel-identical at 1×).
- Viewed: `_work/ba300_*` (300 % before/after of the logo and each price line), `_work/ghostcheck_x8contrast_prices.png` (8× contrast: no digit ghost), `_work/diffmap_*`.

## Honest limits

- Classical upscaling enlarges the image; it adds no detail. Text is the same shape as in the source, only larger and smooth-edged; the softness and JPEG fringes of the 899 px source are still there at 2×.
- Variant A: where the disc was, the panel is a smooth fill. The faint leaf shadows visible through the panel stop at the old disc outline, so a very faint, even round area can be seen on close inspection. The rays now end on a clean arc where the disc edge was, leaving an empty centre.
- Variant B: the top ray crossed small sky gaps between the leaves above the arch; the repair there (about 12 × 35 px at 1×) is slightly soft. Not noticeable at normal viewing size.
- The fill behind the logo is a reconstruction: what was actually behind the disc is not in the file.
- In the 2× files, pixels next to the removed areas differ from a plain upscale of the original only through normal resampling of the edited neighbours (within about 3 px at 1×).

## Assumptions

- "Logo" means the disc with the monogram; whether the rays belong to it is open, hence two variants.
- 2× is the upscale factor (as briefed). The result, 1798 × 3198, is larger than a 1080 × 1920 story and has the same proportions to within a pixel.
- The Arabic name «دار الألفة» and tagline are part of the artwork and stay.
