"""Probe a hypothetical stroke on HT 118. Private renderings are optional."""
import argparse
from pathlib import Path
import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("depth", type=Path)
parser.add_argument("--private-render-dir", type=Path)
args = parser.parse_args()
depth = np.fromfile(args.depth, dtype="<f4").reshape(2150, 1630)
crop_x, crop_y = 970, 1600
ys = np.arange(310, 421)
for shift in (44, 48, 52, 56, 60):
    xs = np.rint(405 - (ys - 310) * (41 / 110) + shift).astype(int)
    retained = np.count_nonzero(depth[crop_y + ys, crop_x + xs] > -99)
    print(f"shift {shift}: {retained} inside silhouette, {len(ys) - retained} outside, {len(ys)} total")

if args.private_render_dir:
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    args.private_render_dir.mkdir(parents=True, exist_ok=True)
    smooth = gaussian_filter(depth, 2)
    gradient_y, gradient_x = np.gradient(smooth * 30)
    local_relief = (smooth - gaussian_filter(smooth, 6)) * 30
    for angle in (0, 45, 90, 135, 180, 270):
        radians = np.deg2rad(angle)
        slope = np.cos(radians) * gradient_x + np.sin(radians) * gradient_y
        shade = np.clip(150 + 85*np.tanh(1.6*slope) + 48*np.tanh(local_relief), 0, 255)
        shade[depth < -99] = 255
        Image.fromarray(shade.astype('uint8')).save(args.private_render_dir / f"relief_{angle}.png")
