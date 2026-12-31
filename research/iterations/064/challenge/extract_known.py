"""Optional known KH 79 and 79+89 photograph comparison. No scans distributed."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
from scipy import ndimage

# GORILA III p.94 and V p.38, native scans at 150 dpi.
SOURCE = {
    "III": (119, (115,1106,500,390), (190,238,280,260), (105,120,130,325)),
    "V": (91, (276,125,600,583), (145,340,246,368), (60,250,90,450)),
}
PIXEL = 25.4/150


def read(volume, path, private):
    page, (x,y,w,h), fg, bg = SOURCE[volume]
    subprocess.run(["pdfimages","-f",str(page),"-l",str(page),"-j",str(path),str(private/volume)],check=True)
    photo = private / f"{volume}-000.jpg"
    img = Image.open(photo)
    z = ndimage.gaussian_filter(np.asarray(img.crop((x,y,x+w,y+h)),dtype=float),1.5)
    def median(box):
        a,b,c,d=box
        return float(np.median(z[b:d,a:c]))
    f,b=median(fg),median(bg)
    return z,dict(page=page,sha256=hashlib.sha256(photo.read_bytes()).hexdigest(),
                  foreground=round(f,3),background=round(b,3),threshold=round((f+b)/2))


def largest(z, threshold):
    lab,_=ndimage.label(z<threshold)
    mask=lab==1+np.bincount(lab.ravel())[1:].argmax()
    yy,xx=np.where(mask)
    return mask,int(xx.min()),int(yy.min())


def measure(old, joined, old_threshold, joined_threshold):
    a,x,y=largest(old,old_threshold)
    b,X,_=largest(joined,joined_threshold)
    upper,lower=[],[]
    for mm in range(2,30):
        i=round(mm/PIXEL)
        upper.append(int(b[:,X+i].argmax()-a[:,x+i].argmax()))
        lower.append(int((b.shape[0]-1-b[::-1,X+i].argmax()) -
                         (a.shape[0]-1-a[::-1,x+i].argmax())))
    profiles={}
    for label,diffs in (("upper",upper),("lower",lower),("both",lower+upper)):
        shift=float(np.median(diffs))
        left,seam=[],[]
        for j in range(2,28):
            u=round(y+(j+.5)/PIXEL)
            v=round(u+shift)
            left.append(int(np.where(a[u-3:u+3])[1].max()-x))
            seam.append(int(joined[v-3:v+3,288:322].mean(axis=0).argmin()+288-X))
        profiles[label]=dict(shift=shift,old_right=left,seam=seam)
    return dict(upper=upper,lower=lower,profiles=profiles)


def extract(iii, v):
    with TemporaryDirectory() as tmp:
        old,a=read("III",iii,Path(tmp))
        joined,b=read("V",v,Path(tmp))
        return dict(sources={"III":a,"V":b},runs={
            str(e):measure(old,joined,a["threshold"]+e,b["threshold"]+e)
            for e in (-10,0,10)})


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_gorila_iii_pdf",type=Path)
    parser.add_argument("private_gorila_v_pdf",type=Path)
    parser.add_argument("new_result",type=Path)
    args=parser.parse_args()
    output=extract(args.private_gorila_iii_pdf,args.private_gorila_v_pdf)
    with args.new_result.open("x") as f:
        f.write(json.dumps(output,sort_keys=True,separators=(",",":"))+"\n")
