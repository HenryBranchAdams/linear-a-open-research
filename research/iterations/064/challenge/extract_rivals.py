"""Optional extraction of the reserved KH 12/29/60 edges and photographs."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from extract_edges import band, mask_for
import extract_photos as photos

HERE = Path(__file__).resolve().parent


def lower(private):
    old = json.loads((HERE/"edge_measurements.json").read_text())["drawings"]
    rev = json.loads((HERE/"reverse_measurements.json").read_text())["complement"]
    result = {}
    for key in ("12", "29", "60"):
        path = private / ("kh" + key + ".png")
        assert hashlib.sha256(path.read_bytes()).hexdigest() == old[key]["sha256"]
        mask = mask_for(path)
        rows, cols = mask.shape
        w,h,t = old[key]["dims_mm"]
        xs = []
        for i in range(50):
            xx = np.where(mask[band(i+.5, h, rows)])[1]
            x = xx.min() if key=="12" else xx.max()
            xs.append(round(float(x*w/cols),2))
        prior = old[key] if key=="12" else rev[key]
        assert xs[:39] == prior["x_mm"]
        result[key] = xs[39:]
    return result

# Same window convention as extract_photos.py. All three foreground
# rectangles sample the interior, background off the object.
EXTRA = {
    12: (65, (400,160,500,500), (140,70,285,275), (9,76,38,300), 72,71),
    29: (85, (288,180,285,357), (121,66,180,258), (248,78,262,282), 34,50),
    60: (107,(200,185,385,380), (115,48,264,225), (18,42,44,240), 53,50),
}


def supplemental(source):
    photos.CASES.update(EXTRA)
    result = dict(input={},series={})
    with TemporaryDirectory() as scratch:
        for k in EXTRA:
            z, info = photos.read_photo(k, source, Path(scratch))
            info["envelopes_px"] = {}
            result["input"][str(k)] = info
            for offset in (-10,0,10):
                lab,_ = photos.ndimage.label(z < info["threshold"] + offset)
                mask = photos.trim(lab == 1 + np.bincount(lab.ravel())[1:].argmax())
                h,w = mask.shape
                info["envelopes_px"][str(offset)] = [w,h]
                # Right hand contours are mirrored for the existing
                # left-edge sampler and converted back below.
                for mode in ("axes","width","height","scan"):
                    edge = photos.contour(k, mask if k==12 else mask[:, ::-1], mode)
                    if k != 12:
                        xspan = (w*25.4/150 if mode=="scan" else
                                 w*EXTRA[k][-1]/h if mode=="height" else EXTRA[k][-2])
                        edge = [round((w-1)*xspan/w-x,3) for x in edge]
                    result["series"].setdefault(f"{mode}/{offset}", {})[str(k)] = edge
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_drawing_directory",type=Path)
    parser.add_argument("private_gorila_iii_pdf",type=Path)
    parser.add_argument("new_result",type=Path)
    args = parser.parse_args()
    source = json.loads((HERE/"photo_measurements.json").read_text())
    assert hashlib.sha256(args.private_gorila_iii_pdf.read_bytes()).hexdigest()==source["sha256"]
    main = json.loads((HERE/"edge_measurements.json").read_text())
    data = dict(source=main["source"], additional_mm=lower(args.private_drawing_directory),
                photos=supplemental(args.private_gorila_iii_pdf))
    with args.new_result.open("x") as f:
        f.write(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n")
