"""Optional extraction for the KH 22 screen. No images travel with this study.

Run on a private copy of SigLA KH tablet drawings. Names are lowercase with
spaces removed, e.g. kh79+89.png. The frozen ledger carries document URLs.
Reads Pillow, NumPy and SciPy, writes measurements to a NEW supplied path.
The replay script edges.py needs only the standard library.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from statistics import median
from urllib.parse import quote

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "base/corpus/sigla_sequences_2026-09-07.json"


def mask_for(path):
    """Separate ink and crop the outer blank border."""
    pixels = np.asarray(Image.open(path).convert("RGBA"))
    ink = (pixels[:, :, 3] >= 128) & (pixels[:, :, 0] < 180)
    box, = ndimage.find_objects(ink.astype(np.uint8))
    return ink[box]


def band(y, height, rows, half_width=0.85):
    return slice(max(0, int((y - half_width) * rows / height)),
                 min(rows, int((y + half_width) * rows / height)))


def estimate(ink, dims, right):
    width, height, _ = dims
    rows, cols = ink.shape
    label, _ = ndimage.label(ink, np.ones((3, 3)))
    boxes = ndimage.find_objects(label)
    spans = [0] + [max((a.stop-a.start) * height / rows,
                       (b.stop-b.start) * width / cols) for a, b in boxes]
    # Longest projected continuous segment within 2 mm of the top.
    top_labels, _ = ndimage.label(ink[:max(1, int(2 * rows / height))], np.ones((3, 3)))
    top = max([(b.stop-b.start)*width/cols for _, b in ndimage.find_objects(top_labels)] or [0])
    # Keep only the potentially shared edge for the first 39 mm.
    offsets, classes = [], []
    for i in range(min(39, int(height))):
        strip = label[band(i + 0.5, height, rows)]
        yy, xx = np.where(strip > 0)
        if not len(xx):
            offsets.append(None)
            classes.append("?")
            continue
        j = xx.argmax() if right else xx.argmin()
        span = spans[strip[yy[j], xx[j]]]
        offsets.append(round(float(xx[j] * width / cols), 2))
        classes.append("s" if span >= 3.0 else "." if span <= 1.2 else "-")
    return dict(ink_box=[cols, rows], top_mm=round(top, 2), stroke="".join(classes),
                side="R" if right else "L", x_mm=offsets)


def joined_control(images):
    """Compare the old and new drawing of the same physical fragment.

    Axis scales use each catalogue separately. Align the old lower margin
    (x 2.5 through 29.5) to estimate the vertical shift. No sign matching.
    The smaller test window avoids writing on the central seam.
    """
    bottom = {}
    for name, (ink, (width, height, _)) in images.items():
        rows, cols = ink.shape
        bottom[name] = [round(float(np.where(ink[:, band(x+0.5, width, cols)])[0].max()
                                    * height / rows), 2) for x in range(2, 30)]
    shifts = [round(b-a, 2) for a,b in zip(bottom["79"], bottom["79+89"])]
    dy = median(shifts)
    deltas = []
    for y in range(16, 27):
        pair = {}
        for name, (ink, (width, height, _)) in images.items():
            rows, cols = ink.shape
            strip = ink[band(y + 0.5 + (dy if "+" in name else 0), height, rows)]
            xs = np.where(strip)[1] * width / cols
            if "+" in name:
                xs = xs[(33 <= xs) & (xs <= 37)]
                pair[name] = (xs.min() + xs.max()) / 2 if len(xs) else None
            else:
                pair[name] = xs.max()
        deltas.append(None if pair["79+89"] is None else
                      round(float(pair["79+89"] - pair["79"]), 2))
    return dict(lower_margin_shifts_mm=shifts, seam_minus_old_right_mm=deltas)


def extract(path):
    records = {}
    control = {}
    for doc in json.loads(SOURCE.read_text())["documents"]:
        name = doc["document_face"]
        if not re.match(r"^KH \d+", name):
            continue
        key = name[3:]
        dims = [round(float(x)*10, 2) for x in re.findall(r"([0-9.]+) cm", doc["metadata_text"])]
        assert len(dims) == 3 and key not in records
        png = path / (name.replace(" ", "").lower() + ".png")
        url = doc["url"].rsplit("/", 1)[0] + "/" + quote(name, safe="") + ".png"
        img = mask_for(png)
        if key in ("79", "79+89"):
            control[key] = (img, dims)
        records[key] = dict(url=url, dims_mm=dims, sha256=hashlib.sha256(png.read_bytes()).hexdigest(),
                            **estimate(img, dims, key == "22"))
    assert len(records) == 105
    return dict(source="SigLA, Ester Salgarella and Simon Castellan. "
                       "Derived measurements CC BY-NC-SA 4.0. See EDGES.md.",
                drawings=records, same_piece_control=joined_control(control))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_drawing_directory", type=Path)
    parser.add_argument("new_measurements_file", type=Path)
    args = parser.parse_args()
    data = extract(args.private_drawing_directory)
    with args.new_measurements_file.open("x") as f:
        f.write(json.dumps(data, separators=(",", ":"), sort_keys=True) + "\n")
