"""Optional source replay of the whole Zakros control exercise.

Uses Pillow, NumPy and SciPy only for source measurements. Local filenames
ZA{face}_{n}.png use 1-based SigLA occurrence n. Source URLs end in
ZA%20{face}/ZA%20{face}_{n-1}.png. No images or masks enter the repository.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
GRID=32


def get(path,shape):
    from PIL import Image
    from numpy import asarray
    alpha=Image.open(path).convert('RGBA').getchannel('A').point(lambda x:255 if x>=128 else 0)
    assert min(alpha.getextrema())==0
    src=alpha.crop(alpha.getbbox())
    if shape=='square':
        target=src.resize((GRID,GRID),Image.Resampling.NEAREST)
    else:
        x,y=[max(1,round(GRID*n/max(src.size))) for n in src.size]
        target=Image.new('L',(GRID,GRID),0)
        target.paste(src.resize((x,y),Image.Resampling.NEAREST),((GRID-x)//2,(GRID-y)//2))
    return asarray(target)>0


def generate(folder):
    import numpy as np
    from scipy.ndimage import distance_transform_edt
    data=json.loads((HERE/'pi_index.json').read_text())
    paths=[]
    for r in data:
        p=folder/f'{r["face"].replace(" ","")}_{r["n"]}.png'
        assert sha256(p.read_bytes()).hexdigest()==r['sha256']
        paths.append(p)
    results={}
    for k in ('square','preserve'):
        masks=[get(p,k) for p in paths]
        assert min(m.sum() for m in masks)>0
        values=np.stack([m.ravel().astype(np.float64) for m in masks])
        distances=np.stack([distance_transform_edt(~m).ravel() for m in masks])
        # For each point of a, distance to closest point of b, averaged over a
        directed=values@distances.T/values.sum(axis=1)[:,None]
        paired=(directed+directed.T)/2
        assert not np.any(np.diagonal(paired))
        # Record every pair to one millionth of a cell, no shape coordinates.
        results[k]=[list(map(int,np.rint(paired[i,:i]*10**6))) for i in range(len(data))]
    return results


if __name__=='__main__':
    print(json.dumps(generate(Path(sys.argv[1])),separators=(',',':')))
