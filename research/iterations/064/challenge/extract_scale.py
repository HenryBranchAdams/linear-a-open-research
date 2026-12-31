"""Optional private re-extraction for the untuned-scale challenge.

Input PDF retained outside Git. Outputs only unilateral row extrema on
three possible contacts. Requires pdfimages, NumPy, SciPy and Pillow.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
import extract_photos as photo
from extract_rivals import EXTRA
from registration import FRAMES

HERE = Path(__file__).resolve().parent
ORIGINS = {"22": (683,971), "41": (755,642), "29": (760,180)}


def one_edge(key, mask):
    result = []
    for row in mask:
        marks = np.flatnonzero(row)
        result.append(None if len(marks) == 0 else int(marks[0 if key == "41" else -1]))
    return {"px":[mask.shape[1],mask.shape[0]], "edge":result}


def extract(source):
    anchors = json.loads((HERE/"photo_measurements.json").read_text())
    assert hashlib.sha256(source.read_bytes()).hexdigest() == anchors["sha256"]
    anchors["input"].update(json.loads((HERE/"rival_measurements.json").read_text())["photos"]["input"])
    photo.CASES.update(EXTRA)
    result = {"photo":{}, "drawing":{}}
    with TemporaryDirectory() as tmp:
        for key, (a,b,_) in FRAMES.items():
            data, info = photo.read_photo(int(key),source,Path(tmp))
            assert all(anchors["input"][key][k] == v for k,v in info.items())
            labels,_ = photo.ndimage.label(data < info["threshold"])
            largest = 1 + np.bincount(labels.ravel())[1:].argmax()
            mask = labels == largest
            box, = photo.ndimage.find_objects(mask.astype(np.uint8))
            y,x = box
            assert [x.start,y.start,x.stop-x.start,y.stop-y.start] == list(b)
            result["photo"][key] = one_edge(key,mask[box])

            origin_x,origin_y = ORIGINS[key]
            x,y,w,h = a
            area = (origin_x+math.floor(x), origin_y+math.floor(y),
                    origin_x+math.ceil(x+w),origin_y+math.ceil(y+h))
            drawing = np.asarray(Image.open(Path(tmp)/f"{info['page']}-000.jpg").crop(area))
            result["drawing"][key] = one_edge(key,drawing<180)
    return result


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_gorila_iii_pdf",type=Path)
    parser.add_argument("new_result",type=Path)
    args = parser.parse_args()
    output = extract(args.private_gorila_iii_pdf)
    with args.new_result.open("x") as f:
        f.write(json.dumps(output,sort_keys=True,separators=(",",":"))+"\n")
