"""Cut a Flow logo render (glossy letters on a plain white background) out to a transparent PNG.

Usage: python tools/logo_cutout.py in.jpg out.png
Background = low-saturation light pixels connected to the image border (so white highlights inside the
letters stay), grown by repeated 4-neighbour dilation. The 2-pixel rim keeps a soft alpha estimated from
saturation and is un-blended from white so no white fringe shows on dark pages. Cropped to the letters + margin.
"""
import sys

import numpy as np
from PIL import Image


def main(src, dst, margin=24):
    rgb = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    bgish = (sat < 0.16) & (mx > 150)          # white page and the grey floor shadow
    seed = np.zeros_like(bgish)
    seed[0, :] = seed[-1, :] = seed[:, 0] = seed[:, -1] = True
    bg = seed & bgish
    while True:
        g = bg.copy()
        g[1:, :] |= bg[:-1, :]; g[:-1, :] |= bg[1:, :]; g[:, 1:] |= bg[:, :-1]; g[:, :-1] |= bg[:, 1:]
        g &= bgish
        if (g == bg).all():
            break
        bg = g
    # Enclosed counters (the hole in P, O, A ...) are background too: large light grey-white islands. Small ones
    # are glossy highlights on the balloon and stay.
    rest = bgish & ~bg
    seen = np.zeros_like(rest)
    h, w = rest.shape
    for y0, x0 in zip(*np.nonzero(rest)):
        if seen[y0, x0]:
            continue
        stack, comp = [(y0, x0)], []
        seen[y0, x0] = True
        while stack:
            y, x = stack.pop(); comp.append((y, x))
            for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= yy < h and 0 <= xx < w and rest[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True; stack.append((yy, xx))
        if len(comp) > 0.0004 * h * w:  # ~430 px on a 1200x896 render
            ys_, xs_ = zip(*comp)
            if rgb[list(ys_), list(xs_)].mean() > 246:  # a hole shows the pure white page; highlights carry a tinted halo
                bg[list(ys_), list(xs_)] = True
    alpha = np.where(bg, 0.0, 1.0)
    # rim: foreground pixels within 2 px of background get a soft alpha
    near = bg.copy()
    for _ in range(2):
        n = near.copy()
        n[1:, :] |= near[:-1, :]; n[:-1, :] |= near[1:, :]; n[:, 1:] |= near[:, :-1]; n[:, :-1] |= near[:, 1:]
        near = n
    rim = near & ~bg
    alpha[rim] = np.clip(sat[rim] / 0.45, 0.15, 1.0)
    a = alpha[..., None]
    out = np.where(a > 0, (rgb - 255.0 * (1 - a)) / np.maximum(a, 1e-3), 0)
    rgba = np.dstack([np.clip(out, 0, 255), alpha * 255]).astype(np.uint8)
    ys, xs = np.where(alpha > 0.5)
    box = (max(xs.min() - margin, 0), max(ys.min() - margin, 0), min(xs.max() + margin, rgb.shape[1]), min(ys.max() + margin, rgb.shape[0]))
    Image.fromarray(rgba, "RGBA").crop(box).save(dst)
    print(dst, box)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
