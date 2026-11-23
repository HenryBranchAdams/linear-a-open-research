"""Reproduce KH 6 facsimile stroke heights from the GORILA III scan, printed p. 26.

Render input first with:
    pdftoppm -f 51 -l 51 -scale-to 1900 -png GORILA-Vol3.pdf KH
Then pass KH-051.png as the first positional argument. Outputs vertical extent
in page-image pixels, not incision length. Rectangles exclude adjacent signs.
"""
import csv
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import find_objects, label

windows = [
    (".5", "unit after first animal sign", (1008, 1035, 1036, 1095)),
    (".5", "unit after second animal sign", (1260, 1092, 1278, 1150)),
    (".6", "disputed after ]RE", (990, 1156, 1008, 1207)),
    (".6", "unit after *334", (1084, 1163, 1104, 1221)),
    (".7", "disputed after AU-RE-TE", (1207, 1311, 1238, 1370)),
    (".7", "unit after *306", (1348, 1313, 1368, 1383)),
]
page = Image.open(sys.argv[1]).convert("L")
if page.size != (1442, 1900):
    raise ValueError("Use the 1442 × 1900 page render from the specified scan")
writer = csv.writer(sys.stdout)
writer.writerow(["line", "reading", "gray_cutoff", "ink_height_px"])
for line, reading, window in windows:
    pixels = np.asarray(page.crop(window))
    for cutoff in (120, 160, 200):
        components, _ = label(pixels < cutoff)
        ink = [(np.sum(components[bounds] == index), bounds)
               for index, bounds in enumerate(find_objects(components), 1) if bounds]
        _, bounding_box = max(ink, key=lambda component: component[0])
        y = bounding_box[0]
        writer.writerow([line, reading, cutoff, y.stop - y.start])
