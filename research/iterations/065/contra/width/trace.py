"""Search for visible tracks, calibrated only on HT 93b.1. No restoration."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import median
from itertools import combinations
import subprocess,sys
from width import HERE,profiles

DIGEST="89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4"
# Approximate starting centers of five inner segments, as seen before measuring.
KNOWN=[(632,222),(659,218),(690,221),(631,298),(661,293)]

def get(pdf):
    assert sha256(Path(pdf).read_bytes()).hexdigest()==DIGEST
    src=subprocess.check_output(['pdftoppm','-scale-to','4200','-f','184','-l','184',
             '-gray','-singlefile','-x','1080','-y','430','-W','1190','-H','850',str(pdf)])
    hdr,size,col,pixels=src.split(b'\n',3)
    assert (hdr,size,col)==(b'P5',b'1190 850',b'255')
    return pixels


def window(pixels):
    # Integral image to compute paired central and flank mean intensities.
    w=1190
    sums=[[0]*(w+1)]
    for y in range(850):
        row=[0]
        total=0
        for x in range(w):
            total+=pixels[y*w+x]
            row.append(total+sums[-1][x+1])
        sums.append(row)
    def area(x,y):
        return sums[y+5][x+3]-sums[y][x+3]-sums[y+5][x-2]+sums[y][x-2]
    return area


def edge(y):
    p=profiles["photo"]
    for (u,l,r),(v,a,b) in zip(p,p[1:]):
        if u<=y<=v:
            return l+(a-l)*(y-u)/(v-u),r+(b-r)*(y-u)/(v-u)
    raise ValueError(y)


def search(area):
    def score(x,y,step):
        # Six consecutive 5x5 windows, each contrasted to flanks 11 pixels away.
        cen=[]
        dif=[]
        for i in range(6):
            u=x+i*step
            v=y+5*i
            c=area(u,v)
            cen.append(c)
            dif.append(area(u-11,v)+area(u+11,v)-2*c)
        # Ignore one poor sample of the six in each series.
        return sorted(cen)[-2], sorted(dif)[1]
    steps=(-2,-1,0,1,2)
    def best(x,y):
        return max((score(x+dx,y,s)[1],-score(x+dx,y,s)[0],x+dx,y,s)
                    for dx in range(-4,5) for s in steps)
    known=[best(x,y) for x,y in KNOWN]
    cutoff=min(k[0] for k in known)
    gray=-min(k[1] for k in known)
    assert cutoff>0
    yield "field\tstrength\tx\ty\tstep\tgray25\tcontrast50"
    for c,g,x,y,s in known:
        yield f"known\t1\t{x}\t{y}\t{s}\t{-g}\t{c}"
    # Additional lenient screen, half contrast and mid-point to gray 200.
    for denom in (1,2):
        for field in ("known_area","wear","blank"):
            found=[]
            yrange={"known_area":range(205,320,2),"wear":range(330,585,2),"blank":range(392,634,2)}[field]
            for y in yrange:
                if field=="wear":
                    # Keep the whole sampled central strip away from the break.
                    lo=max(edge(y)[0],edge(y+30)[0])+5
                    hi=min(edge(y)[1],edge(y+30)[1])-5
                elif field=="blank":
                    lo,hi=453,730
                else:
                    lo,hi=619,696
                for s in steps:
                    for x in range(int(lo-min(0,5*s))+1,int(hi-max(0,5*s)),2):
                        gray25,dif50=score(x,y,s)
                        if (dif50*denom>=cutoff and gray25*denom<=gray+(denom-1)*5000):
                            found.append((dif50,-gray25,x,y,s))
            # Count a local track once, by descending contrast. Preserve
            # multiple vertical tiers if their centers are sufficiently far apart.
            kept=[]
            for d,g,x,y,s in sorted(found,reverse=True):
                if any(abs(x+2*s-u-2*st)<15 and abs(y-v)<35 for u,v,st in kept): continue
                kept.append((x,y,s))
                yield f"{field}\t1/{denom}\t{x}\t{y}\t{s}\t{-g}\t{d}"


def triples(pts):
    # Two units in a tier 18..65 px apart, then a third in that tier
    # or 45..115 px below and nearly aligned with either top unit.
    out=set()
    for (x,y),(u,v) in combinations(pts,2):
        if not (abs(y-v)<=18 and 18<=abs(x-u)<=65):continue
        for w,z in pts:
            if (w,z) in {(x,y),(u,v)}:continue
            if (max(z,v,y)-min(z,v,y)<=18 and
                min(abs(x-w),abs(u-w))>=18 and max(x,u,w)-min(x,u,w)<=130):
                out.add(tuple(sorted(((x,y),(u,v),(w,z)))))
            if 45<=z-(v+y)/2<=115 and min(abs(w-x),abs(w-u))<=17:
                out.add(tuple(sorted(((x,y),(u,v),(w,z)))))
    return out


def check(pdf=None,write=False):
    path=HERE/'tracks.tsv'
    if pdf is not None:
        data='\n'.join(search(window(get(pdf))))+'\n'
        if write:path.write_text(data)
        assert data==path.read_text()
    groups=defaultdict(list)
    rows=[r.split('\t') for r in path.read_text().splitlines()[1:]]
    known=[list(map(int,r[2:])) for r in rows if r[0]=='known']
    assert len(known)==5
    g=max(row[3] for row in known)
    c=min(row[4] for row in known)
    print("Known thresholds",g/25,c/50)
    for name,level,x,y,s,gray,dif in rows:
        den=2 if level=="1/2" else 1
        assert int(dif)*den>=c and int(gray)*den<=g+(den-1)*5000
        groups[name,level].append((int(x)+2*int(s),int(y)))
    assert all(len(groups["known_area",level])==6 and len(triples(groups["known_area",level]))==8
               for level in ("1/1","1/2"))
    assert len(groups["wear","1/1"])==0 and len(groups["wear","1/2"])==2
    assert not groups["blank","1/1"] and not groups["blank","1/2"]
    assert not triples(groups["wear","1/2"])
    for level in ("1/1","1/2"):
        for name in ("known_area","wear","blank"):
            pts=groups[name,level]
            print(name,level,len(pts),len(triples(pts)),pts[:12])


if __name__=="__main__":
    check(sys.argv[1] if len(sys.argv)>1 else None,"--write" in sys.argv)
