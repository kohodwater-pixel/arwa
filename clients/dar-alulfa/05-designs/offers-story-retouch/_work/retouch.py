#!/usr/bin/env python3
"""Deterministic retouch of the Dar Alulfa offers story.

Removes (1) the logo disc + monogram (variant A keeps the rays, B removes them)
and (2) the three price numbers 80 / 130 / 200.  Classical pixel work only:
thresholded masks, Laplace/Poisson (harmonic) fill solved with scipy, an
arc-wise linear interpolation along the arch edge, Lanczos upscaling.
No generative or learned model is used anywhere.

Run:  python3 retouch.py
"""
import os
import numpy as np
import cv2
from PIL import Image
from scipy import sparse
from scipy.sparse.linalg import spsolve

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
CLIENT = os.path.dirname(os.path.dirname(OUT))
SRC = os.path.join(CLIENT, '_originals', 'dar-alulfa_offers-story_original_ar.jpg')
STEM = 'dar-alulfa_offers-story_no-logo-no-prices-'

orig = np.asarray(Image.open(SRC).convert('RGB'))
H, W = orig.shape[:2]
A = orig.astype(np.float64)
R, G, B = A[..., 0], A[..., 1], A[..., 2]
YY, XX = np.mgrid[0:H, 0:W]


# --------------------------------------------------------------------------
def poisson_fill(img, unknown, bad=None, guide=None):
    """Solve Laplace(f) = Laplace(guide) on `unknown`, Dirichlet values taken
    from `img` on known neighbours.  Known neighbours flagged in `bad`
    (contaminated by a neighbouring glyph / halo) are ignored (Neumann)."""
    out = img.copy()
    ys, xs = np.nonzero(unknown)
    n = len(ys)
    idx = -np.ones(unknown.shape, np.int64)
    idx[ys, xs] = np.arange(n)
    if bad is None:
        bad = np.zeros_like(unknown)
    rows, cols, vals = [], [], []
    diag = np.zeros(n)
    rhs = np.zeros((n, img.shape[2]))
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        ny, nx = ys + dy, xs + dx
        inside = (ny >= 0) & (ny < H) & (nx >= 0) & (nx < W)
        nyc, nxc = np.clip(ny, 0, H - 1), np.clip(nx, 0, W - 1)
        unk = inside & unknown[nyc, nxc]
        kn = inside & ~unknown[nyc, nxc] & ~bad[nyc, nxc]
        use = unk | kn
        diag += use
        k = np.nonzero(unk)[0]
        rows.append(k); cols.append(idx[nyc[k], nxc[k]]); vals.append(-np.ones(len(k)))
        k = np.nonzero(kn)[0]
        rhs[k] += img[nyc[k], nxc[k]]
        if guide is not None:
            k = np.nonzero(use)[0]
            rhs[k] += guide[ys[k], xs[k]] - guide[nyc[k], nxc[k]]
    assert (diag > 0).all()
    rows.append(np.arange(n)); cols.append(np.arange(n)); vals.append(diag)
    M = sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    sol = spsolve(M.tocsc(), rhs)
    out[ys, xs] = sol.reshape(n, -1)
    return out


def dilate(m, r):
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return cv2.dilate(m.astype(np.uint8), k).astype(bool)


# --------------------------------------------------------------------------
# 1. PRICE DIGITS
# line box (x0,y0,x1,y1) used to estimate the flat ground; digit column range
# [dx0,dx1] chosen from the column profile so that it stops short of the riyal
# symbol (left) and of the word (right).
PRICES = {
    '80':  dict(box=(360, 496, 520, 548), dx=(401, 443)),
    '130': dict(box=(350, 882, 520, 934), dx=(392, 448)),
    '200': dict(box=(360, 1186, 530, 1238), dx=(401, 462)),
}
fill = A.copy()
digit_masks = {}
all_digit = np.zeros((H, W), bool)
for name, p in PRICES.items():
    x0, y0, x1, y1 = p['box']
    reg = A[y0:y1, x0:x1]
    bg = np.median(reg.reshape(-1, 3), 0)
    dev = np.zeros((H, W))
    dev[y0:y1, x0:x1] = np.abs(reg - bg).max(2)
    glyph = dev > 14
    cols = (XX >= p['dx'][0]) & (XX <= p['dx'][1])
    digit = glyph & cols
    other = glyph & ~cols
    # mask: digit glyphs + 5 px (covers anti-aliasing and the JPEG ringing
    # that belongs to the digits), clipped to the digit column range
    m = dilate(digit, 5) & cols
    # never closer than 2 px to a neighbouring glyph
    m &= ~dilate(other, 2)
    # plus the faint JPEG ringing of the digits further out (deviation > 2
    # levels within 9 px of a digit), still inside the digit columns and at
    # least 4 px from the neighbouring glyphs
    extra = (dev > 2) & dilate(digit, 9) & cols & ~dilate(other, 4)
    m |= dilate(extra, 1) & cols & ~dilate(other, 2)
    # known pixels that carry neighbour-glyph ink/halo must not act as
    # boundary colour for the fill
    bad = (dilate(other, 4) | (dev > 2)) & ~m
    fill = poisson_fill(fill, m, bad=bad)
    digit_masks[name] = m
    all_digit |= m
    ys, xs = np.nonzero(m)
    print(f'digit mask {name}: bbox x {xs.min()}-{xs.max()}  y {ys.min()}-{ys.max()}  px {m.sum()}  ground {bg}')

# --------------------------------------------------------------------------
# 2. LOGO
CX, CY = 435.5, 203.5          # disc centre (measured from the blue pixels)
RDISC = 57.5
rad = np.hypot(XX - CX, YY - CY)

# arch (panel) top edge: fit a circle to the strongest radial gradient
ax0, ay0, ar0 = 448.5, 396.5, 274.5
lum = cv2.GaussianBlur(A.mean(2), (0, 0), 1.0)
pts = []
for th in np.deg2rad(np.arange(200, 341, 0.5)):
    rr = np.arange(ar0 - 8, ar0 + 8, 0.25)
    px, py = ax0 + rr * np.cos(th), ay0 + rr * np.sin(th)
    v = cv2.remap(lum.astype(np.float32), px.astype(np.float32)[None], py.astype(np.float32)[None], cv2.INTER_LINEAR)[0]
    g = np.abs(np.gradient(v))
    k = g.argmax()
    if g[k] > 6:
        pts.append((px[k], py[k]))
pts = np.array(pts)
for _ in range(4):  # least-squares circle with outlier rejection
    Mx = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]
    sol = np.linalg.lstsq(Mx, (pts ** 2).sum(1), rcond=None)[0]
    AX, AY = sol[0], sol[1]
    AR = np.sqrt(sol[2] + AX ** 2 + AY ** 2)
    res = np.hypot(pts[:, 0] - AX, pts[:, 1] - AY) - AR
    pts = pts[np.abs(res) < max(0.6, 2 * res.std())]
print(f'arch circle: centre ({AX:.2f},{AY:.2f}) r {AR:.2f}  fit rms {res.std():.2f} on {len(pts)} pts')
rho = np.hypot(XX - AX, YY - AY)
theta = np.arctan2(YY - AY, XX - AX)

# rays: orange pixels, elongated components whose axis passes through the disc
zone = (rad > 50) & (rad < 200) & (YY < 245) & (XX > 235) & (XX < 565)
strong = (R - B > 45) & (R - G > 20) & (R > 150) & zone
weak = (R - B > 27) & (R - G > 6) & (A.min(2) > 120) & zone
orange2 = (R - B > 40) & (R - G > 15) & (R > 100) & zone
nlab, lab, stats, cent = cv2.connectedComponentsWithStats(strong.astype(np.uint8), 8)
GAP = 30
RAY_GROW = 4
ray_core = np.zeros((H, W), bool)
ray_band = np.zeros((H, W), bool)
rays = []
for i in range(1, nlab):
    if stats[i, cv2.CC_STAT_AREA] < 100:
        continue          # small bits are picked up as faint tips below
    ys, xs = np.nonzero(lab == i)
    c = np.array([xs.mean(), ys.mean()])
    d = np.c_[xs, ys] - c
    w, v = np.linalg.eigh(d.T @ d / len(xs))
    u = v[:, 1]
    if u @ (c - (CX, CY)) < 0:
        u = -u
    nrm = np.array([-u[1], u[0]])
    miss = abs((np.array([CX, CY]) - c) @ nrm)
    elong = np.sqrt(w[1] / max(w[0], 1e-6))
    if miss > 45 or elong < 5:
        print(f'  rejected orange component at ({c[0]:.0f},{c[1]:.0f}) area {len(xs)} miss {miss:.1f} elong {elong:.1f}')
        continue
    t = d @ u
    # extend along the axis while faint (tapered) ray pixels continue
    T = (np.c_[XX.ravel(), YY.ravel()] - c) @ u
    P = np.abs((np.c_[XX.ravel(), YY.ravel()] - c) @ nrm)
    T, P = T.reshape(H, W), P.reshape(H, W)
    cand = (weak | strong | orange2) & (P <= 2.5) & (T > t.max()) & (T < t.max() + 75)
    # walk outwards; stop at the first gap (30 px allowed on the panel, where
    # the tapered tip breaks up; 5 px over the photo)
    t_end = t.max()
    order = np.argsort(T[cand])
    for tv, rv in zip(T[cand][order], rho[cand][order]):
        if tv - t_end <= (30 if rv < AR - 2 else 5):
            t_end = tv
        else:
            break
    ray_core |= (lab == i)
    if t_end > t.max() + 1:
        ext = (P <= 3.5) & (T > t.max() - 2) & (T <= t_end + 2)
        ray_core |= (strong | orange2) & ext
        ray_band |= weak & ext
    rays.append((c, u, t.min(), t.max(), t_end))
    print(f'  ray at ({c[0]:.0f},{c[1]:.0f}) len {t.max()-t.min():.0f} px, faint tip +{t_end - t.max():.0f} px, axis miss {miss:.1f}')
print('rays found:', len(rays))
# 4 px growth on the light panel (peach JPEG halo is visible there),
# 2 px over the dark photo so as few real photo pixels as possible are replaced
ray_mask = np.where(rho > AR + 1.0, dilate(ray_core, 2), dilate(ray_core, RAY_GROW)) | dilate(ray_band, 3)
ray_mask &= rad > 50

disc_mask = rad <= RDISC + 5.0          # disc + its anti-aliased / JPEG edge
logo_all = disc_mask | ray_mask

# 2a. edge zone and outside the panel: interpolate along arcs concentric with
#     the arch, so the arch edge is continued exactly and nothing is smeared
#     radially across it.
EDGE_IN = 7.0
EDGE_OUT = 2.5
edge_zone = logo_all & (rho > AR - EDGE_IN)
src = A.astype(np.float32)
blocked = dilate(logo_all, 1)
ys, xs = np.nonzero(edge_zone)
r_ = rho[ys, xs]; t_ = theta[ys, xs]


def march(sign):
    val = np.zeros((len(ys), 3)); dist = np.full(len(ys), np.inf)
    done = np.zeros(len(ys), bool)
    for step in np.arange(0.5, 60, 0.5):
        tt = t_ + sign * step / r_
        px, py = AX + r_ * np.cos(tt), AY + r_ * np.sin(tt)
        ix, iy = np.clip(np.round(px).astype(int), 0, W - 1), np.clip(np.round(py).astype(int), 0, H - 1)
        # need a clean 1 px margin so no ray halo is sampled
        ok = ~done & ~blocked[iy, ix]
        if ok.any():
            s = cv2.remap(src, px[ok].astype(np.float32)[None], py[ok].astype(np.float32)[None], cv2.INTER_LINEAR)[0]
            val[ok] = s; dist[ok] = step; done |= ok
        if done.all():
            break
    return val, dist


v1, d1 = march(+1); v2, d2 = march(-1)
wgt = (d2 / (d1 + d2))[:, None]
arc = fill.copy()
arc[ys, xs] = v1 * wgt + v2 * (1 - wgt)
# photo outside the panel (rays over the leaves): classical Telea inpainting
outside = logo_all & (rho > AR + EDGE_OUT)
band = edge_zone & ~outside
fill[band] = arc[band]
base8 = np.clip(np.round(fill), 0, 255).astype(np.uint8)   # band already repaired
OUTSIDE = os.environ.get('OUTSIDE', 'telea')
if OUTSIDE == 'arc':
    fill[outside] = arc[outside]
else:
    flag = cv2.INPAINT_TELEA if OUTSIDE == 'telea' else cv2.INPAINT_NS
    tel = cv2.inpaint(base8, outside.astype(np.uint8) * 255, 3, flag).astype(np.float64)
    fill[outside] = tel[outside]

# 2b. inside the panel: harmonic (Laplace) fill from the surrounding panel
inner = logo_all & ~edge_zone
fill_smooth = poisson_fill(fill, inner)

# matched grain: high-pass residual of clean panel next to the logo (same
# file, same JPEG noise) transplanted as the guidance field of the solve
def highpass(block, sigma):
    return block - cv2.GaussianBlur(block, (0, 0), sigma)


DON = (196, 262, 336, 416)     # clean panel, left of the name (x0,y0,x1,y1)
don = A[DON[1]:DON[3], DON[0]:DON[2]]
GRAIN_SIGMA = 2.0
hp = highpass(don, GRAIN_SIGMA)
print('panel fine-grain std (high-pass sigma 2) per channel:', hp.reshape(-1, 3).std(0).round(2))
dh, dw = hp.shape[:2]
# reflect-tile the donor residual over the logo area, disc inside one tile
ty = (YY - 138) % (2 * dh); ty = np.where(ty >= dh, 2 * dh - 1 - ty, ty)
tx = (XX - 366) % (2 * dw); tx = np.where(tx >= dw, 2 * dw - 1 - tx, tx)
guide = hp[ty, tx]
fill_grain = poisson_fill(fill, inner, guide=guide)

FILL = {'smooth': fill_smooth, 'grain': fill_grain}

# --------------------------------------------------------------------------
# 3. COMPOSE
def compose(fillimg, mask):
    out = orig.copy()
    out[mask] = np.clip(np.round(fillimg[mask]), 0, 255).astype(np.uint8)
    return out


MASK_A = all_digit | disc_mask
MASK_B = all_digit | logo_all
np.save(os.path.join(HERE, 'mask_a.npy'), MASK_A)
np.save(os.path.join(HERE, 'mask_b.npy'), MASK_B)
Image.fromarray((MASK_A * 255).astype(np.uint8)).save(os.path.join(HERE, 'mask_rays-kept.png'))
Image.fromarray((MASK_B * 255).astype(np.uint8)).save(os.path.join(HERE, 'mask_rays-removed.png'))

if __name__ == '__main__':
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else 'smooth'
    for tag, mask in (('rays-kept', MASK_A), ('rays-removed', MASK_B)):
        for k, f in FILL.items():
            Image.fromarray(compose(f, mask)).save(os.path.join(HERE, f'trial_{tag}_{k}.png'))
        final = compose(FILL[mode], mask)
        Image.fromarray(final).save(os.path.join(OUT, f'{STEM}{tag}-1x_ar_v01.png'), optimize=True)
    print('written with logo fill mode:', mode)
