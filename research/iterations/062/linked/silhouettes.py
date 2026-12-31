"""Generate quantitative distances only from downloaded SigLA isolated drawings.

Optional source replay with Pillow 13.0.0. Files named s{face}{index:02d}.png
from the URL given in references.json. No shape, font or scan stored here.
"""
from pathlib import Path
from hashlib import sha256
from math import sqrt, fsum
import json
import sys

from selection import check

SIZE = 32


def mask(path):
    from PIL import Image
    alpha = Image.open(path).convert('RGBA').getchannel('A').point(lambda x: 255 if x >= 128 else 0)
    assert min(alpha.getextrema()) == 0
    cropped = alpha.crop(alpha.getbbox())
    standardized = cropped.resize((SIZE, SIZE), Image.Resampling.NEAREST)
    return {(x,y) for x in range(SIZE) for y in range(SIZE) if standardized.getpixel((x,y))}


def cavities(ink):
    blank = {(x,y) for x in range(SIZE) for y in range(SIZE)} - ink
    result = []
    while blank:
        stack = [blank.pop()]
        edge, n = False, 0
        while stack:
            x,y = stack.pop()
            edge |= x in (0,SIZE-1) or y in (0,SIZE-1)
            n += 1
            for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                if p in blank:
                    stack.append(p)
                    blank.remove(p)
        if not edge and n*100 >= SIZE**2:
            result.append(n)
    return sorted(result)


def nearest(a,b):
    return fsum(sqrt(min((u-x)**2+(v-y)**2 for u,v in b)) for x,y in a-b)/len(a)


def run(folder):
    data, masks = [], []
    for r in check():
        path = folder / f's{r["face"]}{r["index"]:02d}.png'
        ink = mask(path)
        masks.append(ink)
        data.append(dict(id=f'{r["face"]}#{r["index"]}', sha256=sha256(path.read_bytes()).hexdigest(),
                         ink=len(ink), cavities=cavities(ink)))
    for d,a in zip(data,masks,strict=True):
        d['symmetric'] = [round((nearest(a,b)+nearest(b,a))/2,9) for b in masks]
    return data


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=1))
