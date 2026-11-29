#!/usr/bin/env python3
"""v02 of the logo-area repair (review r1).

Same masks and digit fills as v01 (imported from retouch.py).  The logo area
is now rebuilt by classical exemplar cloning (Criminisi-style patch copy of
real neighbouring pixels of this same image, chosen by masked sum of squared
differences), then blended seamlessly into its surroundings with a Poisson
solve.  Deterministic; no learned model.

Run:  python3 retouch_v02.py B        (or A, or A B)
"""
import os, sys
import numpy as np, cv2
from PIL import Image
import retouch as r1

H, W = r1.H, r1.W
orig = r1.orig


def exemplar_fill(img, target, source_ok, box, patch=9):
    """Criminisi-style exemplar inpainting inside `box` (x0,y0,x1,y1).
    img: float HxWx3 (known pixels valid). target: bool mask to fill.
    source_ok: bool mask of pixels that may be copied from."""
    x0, y0, x1, y1 = box
    h = patch // 2
    I = img[y0:y1, x0:x1].astype(np.float32).copy()
    T = target[y0:y1, x0:x1].copy()
    S = source_ok[y0:y1, x0:x1] & ~T
    assert not T[:h + 1].any() and not T[-h - 1:].any() and not T[:, :h + 1].any() and not T[:, -h - 1:].any()
    C = (~T).astype(np.float32)
    # positions (top-left) whose whole patch is valid source
    inval = cv2.boxFilter((~S).astype(np.float32), -1, (patch, patch), normalize=False, anchor=(0, 0), borderType=cv2.BORDER_CONSTANT)
    ph, pw = I.shape[0] - patch + 1, I.shape[1] - patch + 1
    valid_tl = inval[:ph, :pw] < 0.5
    n_iter = 0
    while T.any():
        Tu = T.astype(np.uint8)
        front = T & (cv2.erode(Tu, np.ones((3, 3), np.uint8)) == 0)
        fy, fx = np.nonzero(front)
        # confidence term
        csum = cv2.boxFilter(C, -1, (patch, patch), normalize=True, borderType=cv2.BORDER_CONSTANT)
        # data term: isophote strength along the front normal
        gray = I.mean(2); gray[T] = np.nan
        gy, gx = np.gradient(gray)
        gy = np.nan_to_num(gy); gx = np.nan_to_num(gx)
        mag = np.hypot(gx, gy)
        k = np.ones((patch, patch), np.uint8)
        # strongest known gradient near each pixel
        mmax = cv2.dilate(mag.astype(np.float32), k)
        # data term: strength of the strongest known edge reaching the front
        D = mmax / 255.0 + 0.001
        pr = csum[fy, fx] * D[fy, fx]
        j = int(np.argmax(pr))
        py, px = fy[j], fx[j]
        ys_, xs_ = slice(py - h, py + h + 1), slice(px - h, px + h + 1)
        templ = I[ys_, xs_].copy()
        known = ~T[ys_, xs_]
        templ[~known] = 0
        m3 = np.repeat(known[..., None], 3, 2).astype(np.float32)
        res = cv2.matchTemplate(I * np.repeat((~T)[..., None], 3, 2), templ, cv2.TM_SQDIFF, mask=m3)
        res = np.where(valid_tl, res, np.inf)
        by, bx = np.unravel_index(np.argmin(res), res.shape)
        srcp = I[by:by + patch, bx:bx + patch]
        fillm = ~known
        I[ys_, xs_][fillm] = srcp[fillm]
        C[ys_, xs_][fillm] = csum[py, px]
        T[ys_, xs_] = False
        n_iter += 1
    out = img.copy()
    out[y0:y1, x0:x1] = I
    return out, n_iter


def build(variant):
    A = r1.A
    fill = r1.fill.copy()                    # digits + arch-edge band already repaired
    rho, AR = r1.rho, r1.AR
    lum_min = orig.min(2).astype(int); sat = orig.max(2).astype(int) - lum_min
    if variant == 'B':
        logo = r1.logo_all
        work = fill.copy()
        # --- photo above the arch (ray tips over the foliage): clone foliage
        outside = r1.outside
        src_out = (rho > AR + 3.5) & ~r1.dilate(logo, 2)
        # no orange/brown source pixels (ray halo, brown leaf): they would read as ray remnants
        src_out &= ~r1.dilate((r1.R - r1.B > 55) & (r1.R - r1.G > 20), 3)
        work[outside] = 0
        work, n1 = exemplar_fill(work, outside, src_out, (236, 60, 580, 240), patch=7)
        print('foliage clone iterations:', n1)
        inner = r1.inner
    else:
        # A: disc only, at its real soft edge; ray pixels are never touched
        ray_keep = r1.dilate(r1.ray_core | r1.ray_band, 1)
        disc = (r1.rad <= r1.RDISC + DISC_EDGE) & ~(ray_keep & (r1.rad > r1.RDISC - 0.5))
        logo = disc
        work = A.copy()
        for name, m in r1.digit_masks.items():
            work[m] = fill[m]
        inner = disc
    # --- panel behind the logo: clone real panel texture (leaf shadows included)
    text = r1.dilate(lum_min < 150, 5)                       # name / tagline lettering
    panel_src = (rho < AR - 6) & ~r1.dilate(r1.logo_all, 3) & ~text & (r1.YY < 420) & (lum_min > 170) & (sat < 60)
    if variant == 'A':
        panel_src &= ~r1.dilate(r1.strong | r1.orange2, 4)
    work[inner] = 0
    crim, n2 = exemplar_fill(work, inner, panel_src, (190, 120, 710, 420), patch=PATCH)
    print('panel clone iterations:', n2)
    # --- seamless blend: Poisson solve guided by the cloned texture
    bad = None
    if variant == 'A':
        bad = r1.dilate(r1.strong | r1.orange2, 3) & ~inner   # ray ink / halo is not a colour source
    base = work.copy(); base[inner] = crim[inner]
    out = r1.poisson_fill(base, inner, bad=bad, guide=crim)
    mask = r1.all_digit | logo
    return np.clip(np.round(np.where(mask[..., None], out, A)), 0, 255).astype(np.uint8), mask, crim


PATCH = int(os.environ.get('PATCH', 9))
DISC_EDGE = 2.5
if __name__ == '__main__':
    HERE, OUT, STEM = r1.HERE, r1.OUT, r1.STEM
    for v in sys.argv[1:] or ['B']:
        tag = {'A': 'rays-kept', 'B': 'rays-removed'}[v]
        img, mask, crim = build(v)
        np.save(os.path.join(HERE, f'mask_v02_{tag}.npy'), mask)
        Image.fromarray(img).save(os.path.join(OUT, f'{STEM}{tag}-1x_ar_v02.png'), optimize=True)
        print('written', tag)
