"""Check the repeated-looking seal details in Karnava fig. 94 with the FWF PDF."""
from hashlib import sha256
from math import floor, sqrt
from pathlib import Path
import sys

from measure import DIGEST, HERE


def corr(pairs):
    a,b=zip(*pairs)
    x,y=sum(a)/len(a),sum(b)/len(b)
    c=sum((v-x)*(w-y) for v,w in zip(a,b,strict=True))
    return c/sqrt(sum((v-x)**2 for v in a)*sum((w-y)**2 for w in b))


def run(path):
    import fitz
    assert sha256(path.read_bytes()).hexdigest()==DIGEST
    doc=fitz.open(path)
    assert any(r[0]==649 for r in doc[192].get_images())
    im=fitz.Pixmap(doc,649)
    assert (im.width,im.height,im.n)==(1654,1101,1)
    p=im.samples

    def value(x,y):
        i,j=floor(x),floor(y)
        u,v=x-i,y-j
        offset=1654*j+i
        return (1-v)*((1-u)*p[offset]+u*p[offset+1])+v*((1-u)*p[offset+1654]+u*p[offset+1655])

    output=["region\tpixels\tr_raw\tr_registered"]
    for name,xx,yy in (("fit",range(117,473,3),range(78,461,3)),
                       ("left",range(78,117),range(50,490)),
                       ("right",range(473,522),range(50,490)),
                       ("top",range(117,473),range(48,78)),
                       ("bottom",range(117,473),range(461,497))):
        pts=[(x,y) for x in xx for y in yy]
        line=[name,str(len(pts))]
        for s,dx,dy in ((1,1044,1),(.99235,1046.52,3.54)):
            r=corr((p[y*1654+x],value(s*x+dx,s*y+dy)) for x,y in pts)
            line.append(f"{r:.4f}")
        output.append("\t".join(line))
    return "\n".join(output)+"\n"


if __name__=="__main__":
    text=run(Path(sys.argv[1]))
    out=HERE/"panels.tsv"
    if sys.argv[2:]==["--generate"]:
        out.write_text(text)
    assert out.read_text()==text
    print(text,end="")
