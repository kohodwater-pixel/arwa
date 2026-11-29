# Offers story retouch — notes

**Client:** dar-alulfa. **Date:** 2026-11-29. **Version:** v02 of variant B (rays removed) after review r1; variant A v02 is still to be built. v01 files are in `_archive/`. Not yet approved.
**Source:** `_originals/dar-alulfa_offers-story_original_ar.jpg` (899 × 1599 JPEG, 4:2:0). The original was read only; it is unchanged.

## v02 — changes after review r1 (2026-11-29)

**Done: variant B (rays removed).** Files: `dar-alulfa_offers-story_no-logo-no-prices-rays-removed_ar_v02.png` / `.jpg` (1798 × 3198) and `...rays-removed-1x_ar_v02.png` (899 × 1599). **Not done yet: variant A v02** (`_work/retouch_v02.py A` is prepared but has not been run or checked).

Why v01 failed: its smooth fill behind the logo was 10–13 levels lighter than the leaf shadow just outside the lower arc, so the shadow was cut on a clearly visible circular curve above the name. The v01 note that called this "very faint" understated it. In B the top-ray repair over the foliage was also a soft grey-blue smear.

What changed (same masks, same digit fills, still no AI tool):
- **Panel behind the logo:** rebuilt by classical exemplar cloning (Criminisi-style): 9 × 9 px patches of real panel pixels from this same image, picked by masked sum of squared differences and copied in from the edge inwards, then blended into the surroundings with a Poisson solve. The leaf-shadow tone and its edges now run through the area.
- **Top ray over the foliage (and the other ray tips above the arch):** rebuilt the same way from neighbouring foliage (7 × 7 px patches, orange/brown source pixels excluded). The arch edge is still continued by arc interpolation and stays crisp.
- Script: `python3 _work/retouch_v02.py B`, then `python3 _work/check_v02.py rays-removed` (log: `_work/verify_v02_rays-removed.log`).

Verification of B v02: changed pixels outside the masks 0, maximum difference outside 0; changed areas unchanged from v01 (logo x 245–556, y 86–265; prices as listed above); riyal symbols and «عرض» pixel-identical. Viewed: `_work/v02_ba300_rays-removed_logo.png` (300 %), `_work/v02_x10contrast_rays-removed_logo.png` (10× contrast: no circular edge), `_work/v02_topray800_rays-removed.png`, `_work/v02_2x_logo-area_rays-removed.png`.

Limits of B v02:
- The leaf shadows inside the old logo area are cloned from the neighbouring panel: plausible, not the real ones.
- At 10× contrast, a few thin faint lines (a few levels) can still be made out along where some rays lay; they are not visible at 300 % normal contrast.
- The foliage repair above the arch is made of copied 7 px patches; at 800 % it looks slightly blocky, with no smear.

The sections below describe v01 and remain valid for the prices, the masks and the upscale; the logo-area method and the "Variant A / Variant B" limits there are superseded by this section.

## What was made (v01, now in `_archive/`)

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
