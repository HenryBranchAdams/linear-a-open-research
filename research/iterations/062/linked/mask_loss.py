"""Exploratory after seeing the ZA 15a break. Requires the private PNGs."""
from pathlib import Path
import json
import sys
from hashlib import sha256
from PIL import Image
import numpy as np
from scipy.ndimage import label,distance_transform_edt
from pi import validate

# Use the bounding box of the original drawing including editorial marks.
# Delete only the clearly separated cluster of small dots on the target.
def generate(folder):
    refs=validate()
    full=[]
    clipped=[]
    for r in refs:
        p=folder/f'{r["face"].replace(" ","")}_{r["n"]}.png'
        assert sha256(p.read_bytes()).hexdigest()==r['sha256']
        im=Image.open(p).convert('RGBA').getchannel('A').point(lambda x:255 if x>=128 else 0)
        src=im.crop(im.getbbox())
        if r['sign']=='?':
            tagged,_=label(np.asarray(src)>0,np.ones((3,3)))
            sizes=np.bincount(tagged.ravel())[1:]
            big=sorted(sizes,reverse=True)
            assert len(sizes)==34 and big[:3]==[1447,563,120]
            src=Image.fromarray(np.isin(tagged,np.argsort(sizes)[-2:]+1))
        flat=np.asarray(src.resize((32,32),Image.Resampling.NEAREST))>0
        full.append(flat)
        y,x=np.mgrid[:32,:32]
        band=((x>=12)&(x<19)&(y<5))|((x<7)&(y>=16)&(y<31))
        clipped.append(flat if r['sign']=='?' else flat & band)
    masks=np.stack([v.ravel() for v in clipped]).astype(float)
    distance=np.stack([distance_transform_edt(~v).ravel() for v in full])
    scores=masks@distance.T/np.maximum(1,masks.sum(axis=1))[:,None]
    rows=[]
    eligible=[i for i,r in enumerate(refs) if r['carrier'] not in (4,5,15)]
    for k in (1,2):
        count=0
        recall,miss,false,absent=[],[],[],[]
        for i in eligible+[len(refs)-1]:
            r=refs[i]
            if masks[i].sum()==0:
                absent.append(r['id'])
                if r['sign']=='PI':
                    miss.append(r['id'])
                continue
            means={}
            for j in eligible:
                if refs[j]['carrier']!=r['carrier']:
                    means.setdefault(refs[j]['sign'],[]).append(scores[i,j])
            ranked=sorted((float(np.mean(sorted(d)[:k])),s) for s,d in means.items() if len(d)>=k)
            call=ranked[0][1] if ranked[0][0]<ranked[1][0] else 'tie'
            if r['sign']=='?':
                best=call
                top=[[m+1,s,round(d,6)] for m,(d,s) in enumerate(ranked) if m<4 or s=='PI']
            else:
                count+=int(call==r['sign'])
                if r['sign']=='PI':
                    (recall if call=='PI' else miss).append(r['id'])
                elif call=='PI':
                    false.append(r['id'])
        rows.append(dict(k=k,n=len(eligible),absent=absent,hits=count,correct_pi=recall,
                         missed_pi=miss,false_pi=false,target=best,ranking=top))
    return rows


if __name__=='__main__':
    print(json.dumps(generate(Path(sys.argv[1])),indent=1))
