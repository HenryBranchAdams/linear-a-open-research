"""Optional private re-extraction of the Archanes exterior windows.

No image asset is output. Requires pdfimages, NumPy, SciPy and Pillow.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
PX = 25.4/150
# Forward and reflected reverse views. The reverse photograph has
# deep shadow against the flake and no usable independent silhouette.
VIEWS = {
  "a_ink": ((29,(400,866,535,1065)),(33,(397,765,835,1464))),
  "b_ink": ((27,(714,614,872,814)),(35,(401,813,845,1542))),
  "a_photo": ((29,(400,182,544,335)),(33,(408,66,834,732))),
}


def profile(raw,medium,offset,right):
    if medium=="ink":
        threshold = 180+offset
        labels,_ = ndimage.label(raw<threshold,np.ones((3,3)))
        keep = np.bincount(labels.ravel())>=3
        keep[0] = False
        mask = keep[labels]
        radius = .85
    else:
        # The flake and tablet have markedly different halftone densities.
        z = ndimage.gaussian_filter(raw.astype(float),2)
        threshold = (185 if right else 198)+offset
        labels,_ = ndimage.label(z<threshold)
        mask = labels==1+np.bincount(labels.ravel())[1:].argmax()
        radius = .5
    (extent,) = ndimage.find_objects(mask.astype(np.uint8))
    y0,x0 = [e.start for e in extent]
    ink = mask[extent]
    h,w = ink.shape
    y,x = (px*PX for px in np.where(ink))
    def row(d,r):
        return x[np.abs(y-d)<=r]
    def col(d,r):
        return y[np.abs(x-d)<=r]
    def points(coords,fun):
        vals = [(float(i),fun(i)) for i in coords]
        return [[round(i,4),round(float(min(v)),4)] for i,v in vals if len(v)]
    yy = np.arange(.5,min(24,h*PX),1)
    select = max if right else min
    info = {"threshold":threshold,"box":[x0,y0,w,h],
            "contact":[round(float(select(row(j,radius))),4) for j in yy]}
    if right:
        info["outer"] = points(np.arange(.34*h*PX,.86*h*PX,.5),lambda d:row(d,.32))
        info["apex"] = [round(float(np.median(x[y==0])),4),0.]
    else:
        info["outer"] = points(np.arange(.45*h*PX,.68*h*PX,1),lambda d:row(d,.5))
        info["rim"] = points(np.arange(.23*w*PX,.48*w*PX,1),lambda d:col(d,.5))
    return info


def extract(source):
    sha = hashlib.sha256(source.read_bytes()).hexdigest()
    assert sha==json.loads((HERE/"photo_measurements.json").read_text())["sha256"]
    result = {"sha256":sha,"input":{},"profiles":{}}
    with TemporaryDirectory() as tmp:
        images = {}
        for key,pair in VIEWS.items():
            side,medium = key.split("_")
            for tag,(p,crop) in zip(("flake","host"),pair):
                if p not in images:
                    subprocess.run(["pdfimages","-f",str(p),"-l",str(p),"-j",str(source),
                                    str(Path(tmp)/str(p))],check=True)
                    path = Path(tmp)/f"{p}-000.jpg"
                    result["input"][str(p)] = hashlib.sha256(path.read_bytes()).hexdigest()
                    images[p] = Image.open(path)
                raw = np.asarray(images[p].crop(crop))
                if side=="b":
                    raw = raw[:,::-1]
                for offset in (-10,0,10):
                    out = profile(raw,medium,offset,tag=="flake")
                    result["profiles"].setdefault(f"{key}/{offset}",{})[tag] = out
    return result


if __name__=="__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_gorila_iii_pdf",type=Path)
    parser.add_argument("new_result",type=Path)
    args = parser.parse_args()
    result = extract(args.private_gorila_iii_pdf)
    with args.new_result.open("x") as f:
        f.write(json.dumps(result,sort_keys=True,separators=(",",":"))+"\n")
