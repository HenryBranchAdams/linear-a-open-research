"""Can scribal templates be completely hidden by the observed taper?"""
from pathlib import Path
from statistics import median
from fractions import Fraction as Q
from collections import Counter
import csv,sys,json
from functools import lru_cache
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
ITER=HERE.parents[2]
sys.path[:0]=[str(ITER/"056"),str(ITER)]
from cases import Study
from check_056_060 import replay

def read(stem):
    return list(csv.DictReader((HERE/(stem+'.tsv')).read_text().splitlines(),delimiter="\t"))

scale={i["page"]:Q(int(i["mm_width"]),int(i["diagram_width"])) for i in read("origins")}
dimensions={i["id"]:((int(i["x1"])-int(i["x0"]))*scale[i["page"]],
                      (int(i["y1"])-int(i["y0"]))*scale[i["page"]]) for i in read("templates")}
margin=[(int(i["first_x"])-int(i["clay_x"]))*scale[i["page"]] for i in read("margins")]
profiles={k:[tuple(int(t[f]) for f in ("y","left_damaged","right_damaged"))
             for t in read("profiles") if t["source"]==k] for k in ("photo","drawing")}
front,phot,draw=read("lines")
tops=list(map(int,front["first_ink"].split(",")))
steps=[b-a for a,b in zip(tops,tops[1:])]
lines={"early":min(steps), "median":median(steps), "late":max(steps),
       "lower":int(median(steps))+40}
sources={s["source"]:(int(s["face_width"]),int(s["first_x"]),int(s["first_ink"]))
         for s in (phot,draw)}
# Stylized center lines within boxes of gross measured extent. Coordinates
# in twentieths. They can be removed in favor of the stricter full box.
RECT=[[(0,0),(20,0),(20,20),(0,20),(0,0)]]
J=[[(4,0),(0,19),(20,18)]]
F=[[(0,3),(5,0),(10,1),(12,4),(10,7),(10,20)],[(0,10),(10,9),(20,10)]]
K=[[(0,0),(20,1)],[(10,1),(7,20)]]
JF=[[(5,0),(2,8),(17,5)],[(0,12),(5,10),(10,10),(12,12),(10,14),(10,20)],
    [(0,15),(10,14),(20,15)]]
THREE=[[(2,0),(0,8)],[(20,0),(18,8)],[(2,12),(0,20)]]
FOUR=THREE+[[(20,12),(18,20)]]
FIVE=THREE+[[(10,0),(10,8)],[(12,12),(10,20)]]
SEVEN=[[(x,0),(x,8)] for x in (0,7,14,20)]+[[(x,12),(x,20)] for x in (0,7,14)]
TEN=[[(0,10),(20,10)]]
dimensions.update({"7":(Q(8),Q(9)),"10":(Q(1),Q(1)),
                   "item":(Q(6),Q(10)), "3flat":(Q(5),Q(4))})
LAYOUT={"3":["U3d"],"4":["U4a"],"5":["U5f"],
        "3J":["U3d","J6"],"3JF":["U3d","JF"],"3JFshort":["U3d","JE4"],
        "3JFfront":["U3b","JF"],"3JFwide":["U3e","JF"],"3JFflat":["3flat","JF"],
        "3J+F":["U3d","J6","F9"],"4K":["U4a","K"],"4Ksmall":["U4a","K2"],
        "7JF":["7","JF"],"13JF":["10","U3d","JF"],
        "item3JF":["item","U3d","JF"],"item4K":["item","U4a","K"]}
GLYPHS={"U3d":THREE,"U3b":THREE,"U3e":THREE,"U4a":FOUR,"U5f":FIVE,
        "3flat":[[(x,0),(x,20)] for x in (0,10,20)],
        "JF":JF,"JE4":JF,"J6":J,"F9":F,"K":K,"K2":K,"item":RECT,"10":TEN,"7":SEVEN}

def prep(ids,style,gap,shrink,align=Q(1,2)):
    x=Q(0)
    ink=[]
    h=max(dimensions[k][1] for k in ids)
    for k in ids:
        a,b=dimensions[k]
        top=(h-b)*align
        for stroke in RECT if style=='box' else GLYPHS[k]:
            ink.append([((x+i*a/20)*shrink,(top+j*b/20)*shrink) for i,j in stroke])
        x+=a+gap
    return ink,(x-gap)*shrink,h*shrink

@lru_cache(None)
def bounds(name,y):
    p=profiles[name]
    for (u,l,r),(v,a,b) in zip(p,p[1:]):
        if u<=y<=v:
            t=(y-u)/(v-u)
            return l+(a-l)*t,r+(b-r)*t
    return 2000,-2000

def edges(ink,name,top):
    # Exact for polygonal strokes because every interval between a
    # stroke endpoint and a profile knot has affine x and y.
    lo,hi=0,2000
    for path in ink:
        for (u,v),(w,z) in zip(path,path[1:]):
            v+=top
            z+=top
            knots=[(u,v),(w,z)]
            if v!=z:
                knots+=[(u+(w-u)*(k-v)/(z-v),Q(k)) for k,_,_ in profiles[name]
                        if min(v,z)<k<max(v,z)]
            for x,y in knots:
                l,r=bounds(name,y)
                lo=max(lo,l-x)
                hi=min(hi,r-x)
    return lo,hi


def placement(name,line,label,style,shrink=Q(1),gap=Q(3,2),align=Q(1,2)):
    wide,start,first=sources[name]
    px=Q(wide,61)
    top=first+Q(lines[line])*wide/int(front['face_width'])
    ink,w,h=prep(LAYOUT[label],style,gap,shrink,align)
    lo,hi=edges(
        [[(x*px,y*px) for x,y in stroke] for stroke in ink],name,top)
    # In millimeters measured horizontally from the estimated margin origin.
    return (lo-start)/px,(hi-start)/px,w,h,top


def fixed(a):
    return f"{float(a):.3f}"


def full():
    yield "source\tline\tlabel\tstyle\tsize\tgap_mm\ttop_px\twidth_mm\theight_mm\tmin_mm\tmax_mm\tfit\tcontract1\texpand1\tmedian_start"
    for name in profiles:
        for line in lines:
            for label in LAYOUT:
                for style in ("box","ink"):
                    for size,gap in [(Q(1),Q(3,2)),(Q(1),Q(3,4)),(Q(1),Q(5,2)),(Q(4,5),Q(3,2))]:
                        lo,hi,w,h,top=placement(name,line,label,style,size,gap)
                        def ok(err):
                            return int(max(min(margin),lo-err)<=min(max(margin),hi+err))
                        yield "\t".join([name,line,label,style,*map(fixed,(size,gap,top,w,h,lo,hi)),
                                    *map(str,(ok(0),ok(-1),ok(1),int(lo<=median(margin)<=hi)))])


def lit(u):
    n,d=u.numerator,u.denominator
    p=f"(/ {abs(n)} {d})"
    return f"(- {p})" if n<0 else p


def verify(p):
    sim=Study(p,"x")
    for name in profiles:
        for line in lines:
            for label in ("3JF","4K"):
                lo,hi,*_=placement(name,line,label,"ink")
                base={"min_start":f"(>= x {lit(min(margin))})",
                      "max_start":f"(<= x {lit(max(margin))})",
                      "left":f"(>= x {lit(lo)})","right":f"(<= x {lit(hi)})"}
                fit=max(min(margin),lo)<=min(max(margin),hi)
                sim.test("_".join((name,line,label)),base,"sat" if fit else "unsat",not fit)
    sim.save()
    return {k:v["status"] for k,v in sim.answers.items()}


def check(write=False):
    data="\n".join(full())+"\n"
    file=HERE/"placements.tsv"
    if write:
        file.write_text(data)
        verify(HERE)
    assert data==file.read_text()
    with TemporaryDirectory() as folder:
        p=Path(folder)
        assert verify(p)=={k:v["status"] for k,v in json.loads((HERE/"results.json").read_text())["cases"].items()}
        count=Counter()
        assert {f.name for f in (HERE/"queries").glob("*.smt2")}=={f.name for f in (p/"queries").glob("*.smt2")}
        for f in (p/"queries").glob("*.smt2"):
            q=HERE/"queries"/f.name
            assert f.read_bytes()==q.read_bytes()
            replay(q,p/"again.smt2",count)
        print("PASS template placement",dict(count))


if __name__=="__main__":
    check(sys.argv[1:]==["--write"])
