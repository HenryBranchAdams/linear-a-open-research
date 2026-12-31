"""Optional source replay with Pillow 13.0.0, as for silhouettes.py.

Expect external images {face_no_spaces}_{one_based_index}.png. Local
images retain the filename convention documented in silhouettes.py.
No shape data are distributed. Store only distances and row counts.
"""
from hashlib import sha256
from pathlib import Path
from itertools import groupby
from statistics import mean
import json
import sys

from limbs import check, selection
from silhouettes import mask, nearest


def raw(p):
    from PIL import Image
    alpha = Image.open(p).convert('RGBA').getchannel('A').point(lambda x:255 if x>=128 else 0)
    a = alpha.crop(alpha.getbbox())
    width,height=a.size
    rows=[y for y in range(height) if 62*height<=100*y<=86*height]
    sep=[]
    all_x=set()
    for y in rows:
        hit=[x for x in range(width) if a.getpixel((x,y))]
        all_x.update(hit)
        centers=[]
        for _,g in groupby(enumerate(hit),key=lambda v:v[1]-v[0]):
            xs=[x for _,x in g]
            centers.append(xs[0]+xs[-1])
        sep.append(centers[-1]-centers[0] if centers else 0)
    return dict(width=width,height=height,rows=rows,separations=sep,spread=max(all_x)-min(all_x)+1)


def extract(folder):
    local = []
    for r in check():
        p=folder / f's{r["face"]}{r["index"]:02d}.png'
        local.append(mask(p))
        yield dict(id=f'HT {r["face"]}#{r["index"]}',sha256=sha256(p.read_bytes()).hexdigest(),**raw(p))
    for r in selection():
        p=folder / f'{r["face"].replace(" ","")}_{r["index"]}.png'
        a=mask(p)
        dist=[round(mean([nearest(a,b),nearest(b,a)]),9) for b in local]
        yield dict(id=f'{r["face"]}#{r["index"]}',sha256=sha256(p.read_bytes()).hexdigest(),
                   symmetric=dist,**raw(p))


if __name__=='__main__':
    print(json.dumps(list(extract(Path(sys.argv[1]))),separators=(',',':')))
