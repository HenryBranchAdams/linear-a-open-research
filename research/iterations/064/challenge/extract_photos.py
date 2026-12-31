"""Optional measurement from a privately held copy of GORILA III.

Reads no network resources and exports no photograph or whole tablet
outline. Requires pdfimages, NumPy, SciPy and Pillow. This script records
the order and settings of an exploratory calibration, not a blind test.
"""
import argparse
import hashlib
import json
import math
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
from scipy import ndimage

# PDF index, whole photograph (left, top, width, height), foreground and
# background windows on the cropped photograph (x0, y0, x1, y1), width,
# height in mm. Image origins top left. No cuts along the seam.
CASES = {
    22: (79, (200, 1020, 400, 300), (216, 67, 285, 135), (358, 50, 388, 260), 53, 39),
    41: (93, (255, 686, 260, 230), (125, 84, 170, 190), (8, 24, 42, 190), 28, 35),
    54: (101, (230, 672, 318, 230), (120, 38, 202, 99), (15, 34, 56, 168), 39, 27),
}
OFFSETS = (-18, -10, 0, 10, 18)


def read_photo(i, source, scratch):
    page, (x, y, w, h), fg, bg, _, _ = CASES[i]
    prefix = scratch / str(page)
    subprocess.run(["pdfimages", "-f", str(page), "-l", str(page),
                    "-j", str(source), str(prefix)], check=True)
    photo = scratch / f"{page}-000.jpg"
    img = Image.open(photo)
    assert img.size == (1232, 1624) and img.mode == "L"
    z = np.asarray(img.crop((x, y, x+w, y+h)), dtype=float)
    z = ndimage.gaussian_filter(z, 2)
    def median(rect):
        a, b, c, d = rect
        return float(np.median(z[b:d, a:c]))
    f, b = median(fg), median(bg)
    info = dict(page=page, sha256=hashlib.sha256(photo.read_bytes()).hexdigest(),
                foreground=round(f, 3), background=round(b, 3), threshold=round((f+b)/2))
    return z, info


def trim(mask):
    box, = ndimage.find_objects(mask.astype(np.uint8))
    return mask[box]


def contour(i, mask, scale):
    height, width = mask.shape
    w, h = CASES[i][-2:]
    if scale == "width":
        h = height*w/width
    elif scale == "height":
        w = width*h/height
    elif scale == "scan":
        h, w = height*25.4/150, width*25.4/150
    else:
        assert scale == "axes"
    y, x = np.where(mask)
    xs, ys = x*w/width, y*h/height
    edge = []
    for j in np.arange(.5, h, 1):
        band = xs[np.abs(ys-j) <= .5]
        x = max(band) if i == 22 else min(band)
        edge.append(round(float(x), 3))
    return edge


def extract(source):
    data = {"sha256": hashlib.sha256(source.read_bytes()).hexdigest(), "input": {}, "series": {}}
    with TemporaryDirectory() as tmp:
        for i in CASES:
            z, info = read_photo(i, source, Path(tmp))
            info["envelopes_px"] = {}
            data["input"][str(i)] = info
            for offset in OFFSETS:
                label, _ = ndimage.label(z < info["threshold"] + offset)
                largest = 1 + np.bincount(label.ravel())[1:].argmax()
                mask = trim(label == largest)
                height, width = mask.shape
                info["envelopes_px"][str(offset)] = [width, height]
                for scale in ("axes", "width", "height", "scan"):
                    data["series"].setdefault(f"{scale}/{offset}", {})[str(i)] = contour(i, mask, scale)
                if offset:
                    continue
                if i == 22:
                    # Level the reference only. The top of 41 is rounded.
                    columns = np.arange(width)
                    inside = (columns >= .20*width) & (columns <= .90*width)
                    slope = np.polyfit(columns[inside], mask.argmax(0)[inside], 1)[0]
                    info["upper_angle_deg"] = round(math.degrees(math.atan(slope)), 3)
                    for deg in (-5, -3, -2, 2, 3, 5):
                        rotated = trim(ndimage.rotate(mask, deg, reshape=True, order=0))
                        data["series"].setdefault(f"rotate/{deg}", {})[str(i)] = contour(i, rotated, "axes")
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_gorila_iii_pdf", type=Path)
    parser.add_argument("new_result", type=Path)
    args = parser.parse_args()
    output = extract(args.private_gorila_iii_pdf)
    with args.new_result.open("x") as f:
        f.write(json.dumps(output, sort_keys=True, separators=(",", ":")) + "\n")
