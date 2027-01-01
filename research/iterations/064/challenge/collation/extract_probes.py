"""Optional HT 125a measurement, requiring pdfimages, Pillow, NumPy and SciPy."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = Path(__file__).resolve().parent
BOOK = "89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4"
PHOTO = "b83bb8803c23be8f0731a3a9524b78b8736bdd1ab980918362231ff5e6458d50"


def image_data(source):
    assert hashlib.sha256(source.read_bytes()).hexdigest() == BOOK
    with TemporaryDirectory() as scratch:
        subprocess.run(["pdfimages","-f","250","-l","250","-j",str(source),
                        str(Path(scratch)/"page")],check=True)
        photo = Path(scratch)/"page-000.jpg"
        assert hashlib.sha256(photo.read_bytes()).hexdigest() == PHOTO
        img = Image.open(photo)
        assert img.size==(1232,1618) and img.mode=="L"
        return np.asarray(img.crop((180,242,600,722)),dtype=float)


def measure(img):
    with (HERE/"probes.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    result = {"book":BOOK,"photo":PHOTO,
              "ledger":hashlib.sha256((HERE/"probes.tsv").read_bytes()).hexdigest(),
              "profiles":{}}
    for row in rows:
        pt = np.array([[int(row[axis+i]) for axis in "xy"] for i in "01"])
        tang = pt[1]-pt[0]
        length = math.hypot(*tang)
        normal = np.array([-tang[1],tang[0]])/length
        path = np.linspace(*pt,num=1+round(length))
        result["profiles"][row["key"]] = series = {}
        for sigma in (.7,.93,1.4):
            grey = gaussian_filter(img,sigma)
            # Sample the preset line and two symmetric pairs of flanks.
            # Emit local flank-minus-centre means, never a photograph.
            def sample(z):
                return map_coordinates(grey,(path+normal*z).T[::-1],order=1)
            mid = sample(0)
            series[str(sigma)] = {
                str(z): np.round((sample(-z)+sample(z))/2-mid,2).tolist()
                for z in (3,5)}
    return result


if __name__=="__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_gorila_i_pdf",type=Path)
    parser.add_argument("new_result",type=Path)
    args = parser.parse_args()
    out = measure(image_data(args.private_gorila_i_pdf))
    with args.new_result.open("x") as f:
        f.write(json.dumps(out,sort_keys=True,separators=(",",":"))+"\n")
