"""Measure printed HT 95 traces in two renderings. Optional source replay only.

Usage: python3 -B measure.py GORILA-Vol1.pdf sig95a.png sig95b.png
Requires Pillow and pdftoppm. No source images are written to the repository.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import json
import sys

HASHES = (
    "89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4",
    "0e7b2e55b220f62357cae486ea43c7959c51591f82f412a019cd9b3560657096",
    "a76f1669734d45d0ff3f0a715f7575eda3ee7ad101b6ed3e6686b8d9ba7d6021",
)
# Windows (x0,y0,x1,y1), half-open. GORILA rendered at 150 dpi. SigLA
# display coordinates mapped back to unscaled native PNGs, without resampling.
WINDOWS = {
    "a_header": ((437,885,447,893),(487,97,501,114)),
    "b_header": ((877,877,888,893),(313,83,333,108)),
    "a_DAME": ((337,936,358,952),(255,214,308,243)),
    "a_MINUTE": ((478,946,502,964),(575,242,624,266)),
    "a_KUNISU": ((249,1070,273,1087),(68,516,118,546)),
    "a_DIDERU": ((413,1077,439,1094),(435,526,478,557)),
    "b_DAME": ((932,938,957,955),(437,214,477,248)),
    "b_MINUTE": ((841,1005,865,1026),(240,365,288,409)),
    "b_KUNISU": ((761,1062,782,1082),(44,496,96,532)),
    "b_DIDERU": ((937,1089,959,1108),(445,553,508,592)),
    "b_QERA2U": ((859,1159,880,1175),(269,715,316,741)),
    "a_SARU_top": ((339,1003,360,1024),(263,362,310,402)),
    "a_SARU_bottom": ((332,1026,363,1048),(253,415,311,451)),
    "b_SARU": ((980,872,1007,895),(540,74,598,110)),
}


def largest(ink,window,threshold):
    x0,y0,x1,y1=window
    active={(x,y) for y in range(y0,y1) for x in range(x0,x1) if ink[x,y]<=threshold}
    components=[]
    while active:
        seed=min(active)
        active.remove(seed)
        stack=[seed]
        comp=set(stack)
        while stack:
            x,y=stack.pop()
            for a in range(x-1,x+2):
                for b in range(y-1,y+2):
                    if (a,b) in active:
                        active.remove((a,b))
                        comp.add((a,b))
                        stack.append((a,b))
        components.append(comp)
    selected=max(components,key=len)
    xs,ys=zip(*selected)
    return dict(width=max(xs)-min(xs)+1,height=max(ys)-min(ys)+1,area=len(selected),
                edge=min(xs)==x0 or max(xs)+1==x1 or min(ys)==y0 or max(ys)+1==y1,
                runner_up=max([len(a) for a in components if a!=selected] or [0]))


def extract(pdf,sig_a,sig_b):
    from PIL import Image
    assert tuple(sha256(p.read_bytes()).hexdigest() for p in (pdf,sig_a,sig_b))==HASHES
    with TemporaryDirectory() as tmp:
        target=Path(tmp)/"i154"
        run(["pdftoppm","-png","-singlefile","-r","150","-f","190","-l","190",str(pdf),str(target)],check=True)
        g=Image.open(target.with_suffix(".png")).convert("L")
        assert g.size==(1232,1618)
        sig={}
        for prefix,src,width in (("a",sig_a,679),("b",sig_b,653)):
            raw=Image.open(src).convert("RGBA")
            white=Image.new("RGBA",raw.size,"white")
            white.alpha_composite(raw)
            sig[prefix]=(white.convert("L"),raw.width/width,raw.height/940)
        for name,(one,two) in WINDOWS.items():
            face,X,Y=sig[name[0]]
            real=[round(a*f) for a,f in zip(two,[X,Y,X,Y])]
            for edition,image,window in (("I.154",g,one),("SigLA",face,real)):
                for cut in (94,150,205):
                    yield dict(mark=name,source=edition,cut=cut,window=window,
                               **largest(image.load(),window,cut))


if __name__=="__main__":
    assert len(sys.argv)==4
    print(json.dumps(list(extract(*map(Path,sys.argv[1:]))),indent=1))
