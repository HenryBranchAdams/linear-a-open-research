"""C064. Can an incised numeral hide in the possible lower register?

A finite test on damaged printed tracings, not a 3-D join. A 2-D
projection crossing elsewhere on the object can invalidate a position.
"""
from collections import Counter
import csv
from io import StringIO
from math import sqrt
from pathlib import Path
import json
import sys

from spacing import HERE, KH22, KH41, RAYS, interp, sx, sy, tx, ty


def read(name):
    return json.loads((HERE.parent/"challenge"/(name+".json")).read_text())


def placements():
    reg, sc = read("registration"), read("scale")["photo"]["pairs"]["22"]
    for clear in (False, True):
        key = "clear" if clear else "fit"
        sk = "22_clear" if clear else "22_shift"
        for name, flags in (("catalogue", "all"), ("secure", "clear"), ("affine", "all")):
            mode = "affine" if name == "affine" else "similarity"
            m = reg[flags][mode]["placements"][sk]["mapping"]
            if name == "catalogue":
                assert max(abs(v-sc["axes"][key+"_"+k]) for v, k in zip(m, "abcdef")) < .0001
            yield name+"_"+key, m
        for name in ("native", "common"):
            yield name+"_"+key, [sc[name][key+"_"+k] for k in "abcdef"]


def transform(m, px, py):
    a,b,c,d,e,f = m
    x,y = (px-80)*tx, (py-54)*ty
    return a*x+b*y+e, c*x+d*y+f


def ellipse(m, cx, y):
    """Left tip of a horizontal section of the mapped ellipse.

    For unit circle point t and map projections X,Y along x,y, the
    constraint Y.t = dy fixes the component parallel to Y. Minimizing
    X.t takes the remaining component opposite X's residual direction.
    """
    if not cx:
        return None
    ox, oy = transform(m, cx, 418)
    a,b,c,d,*_ = m
    rx,ry = (223-cx)*tx,56*ty
    xx,xy,yy = (a*rx)**2+(b*ry)**2, a*c*rx**2+b*d*ry**2, (c*rx)**2+(d*ry)**2
    dy = y-oy
    if dy**2 > yy:
        return None
    x = ox+xy*dy/yy - sqrt(max(0,(xx-xy*xy/yy)*(1-dy*dy/yy)))
    # Independent inverse transform and source ellipse check.
    det = a*d-b*c
    assert det > 0
    p = (d*(x-ox)-b*dy)/det
    q = (a*dy-c*(x-ox))/det
    assert abs((p/rx)**2+(q/ry)**2-1)<1e-10
    return x


def limits(m, cx, extended=False):
    edge = [transform(m, x, y)[::-1] for y,x in KH41]
    assert all(p[0]<q[0] for p,q in zip(edge,edge[1:]))
    # A short upright crosses the lower arc in the drawing. Include
    # a generous envelope of x=148..159, y=454..485 even below the arc.
    remnant = [transform(m, p, q) for p in (148,159) for q in (454,485)]
    low_y, high_y = min(y for x,y in remnant), max(y for x,y in remnant)
    walls, hits = {}, []
    heights = range(171,340) if extended else range(180,300)
    for i in heights:
        y = i/10
        if not edge[0][0] <= y <= edge[-1][0]:
            continue
        L = (max(interp(RAYS,43+y/sy),interp(KH22,43+y/sy))-38)*sx
        R = interp(edge,y)
        if low_y <= y <= high_y:
            R = min(R,min(x for x,y in remnant))
        cap = ellipse(m,cx,y)
        if cap is not None:
            hits.append((cap-L,y))
            R = min(R,cap)
        # Quantize to micrometres for the discrete comparison only.
        walls[i] = (round(L*1000),round(R*1000))
    assert sorted(walls) == list(range(min(walls),max(walls)+1))
    return walls, min(hits) if hits else None


def width(walls, h):
    """Maximal fixed-x rectangle width for h tenth-mm steps."""
    def cases():
        for i in range(min(walls),max(walls)-h+1):
            lo = max(walls[j][0] for j in range(i,i+h+1))
            hi = min(walls[j][1] for j in range(i,i+h+1))
            yield (hi-lo,i,lo)
    return max(cases())


def slope_solutions(walls, delta=0, starts=range(180,260), h=40):
    """Compute the full slope interval for each start using integer inequalities.

    A strip [x+s*j,x+s*j+600] lies inside every expanded slice if and only
    if for every pair i,k, L_i-delta-s*i <= R_k+delta-600-s*k.
    With k>i this supplies an upper bound on s. Reversing gives a lower
    bound. s in micrometres per 0.1 mm lies in [-20,20]. Require i=k too.
    """
    from fractions import Fraction as F
    out=[]
    for start in starts:
        if start not in walls or start+h not in walls:
            continue
        rows = [walls[j] for j in range(start,start+h+1)]
        if any(hi-lo+2*delta < 600 for lo,hi in rows):
            continue
        low,high = (-20,1),(20,1)
        for i,(l,r) in enumerate(rows):
            for k in range(i+1,len(rows)):
                a,b = rows[k]
                bot,top = a-r+600-2*delta, b-l-600+2*delta
                if bot*low[1] > low[0]*(k-i):
                    low = bot,k-i
                if top*high[1] < high[0]*(k-i):
                    high = top,k-i
            if low[0]*high[1] > high[0]*low[1]:
                break
        else:
            m,M = F(*low),F(*high)
            s = min(max(m,F(0)),M)
            x = max(lo-delta-s*i for i,(lo,_) in enumerate(rows))
            assert all(l-delta<=x+s*i and x+s*i+600<=r+delta
                       for i,(l,r) in enumerate(rows))
            out.append((start, x, s, m, M))
    return out


def registered():
    out, results = [], {}
    for key,m in placements():
        for cx in (153,160,165,0):
            band,hits = limits(m,cx)
            widths = [width(band,h) for h in (30,40,50,60)]
            assert all(a[0]>=b[0] for a,b in zip(widths,widths[1:]))
            best,start,x = widths[1]
            row = dict(pose=key, KA=cx, first=min(band)/10, last=max(band)/10,
                       arc_clearance=round(hits[0],3) if hits else "NA",
                       arc_level=hits[1] if hits else "NA",
                       x=x/1000,y=start/10,**{"w"+str(h):w[0]/1000
                                               for h,w in zip((3,4,5,6),widths)})
            for delta,tag in ((-300,"contract"),(0,"base"),(300,"expand")):
                slopes = slope_solutions(band,delta)
                vert = [s for s in slopes if s[2]==0]
                assert bool(vert) == (best+2*delta>=600)
                row[tag+"_vertical"] = len(vert)
                row[tag+"_slant"] = len(slopes)
                if delta==0:
                    # The two tiers of normal units in KH 22 start near y350
                    # and y455 of the crop. Allow ±0.6 mm at each start.
                    for k,position in [("top",350),("bottom",455)]:
                        row[k] = sum(abs(s[0]/10-(position-43)*sy)<=.6 for s in slopes)
                    row["witness"] = ",".join(str(v) for v in slopes[0][:3]) if slopes else "-"
            out.append(row)
            results[key,cx] = band
    return out, results


def csv_text(rows):
    buf=StringIO()
    f=csv.DictWriter(buf,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
    f.writeheader()
    f.writerows(rows)
    return buf.getvalue()


def external():
    # No use of a neighbouring quantity to classify an initial mark.
    base = json.loads((HERE/"registers.json").read_text())
    solo = []
    for r in base["links"]:
        if r["place"]!="solo" or r["confidence"]=="open":
            continue
        assert r["face"] not in ("KH105","HT86b")
        if r["face"]=="KH14" and r["slot"]==5:
            assert r["sign"]=="A303"
            r=dict(r,sign="A626",corrected="GORILA V p. 78")
        if r["sign"] in {"A303","A626"}:
            solo.append(r)
    groups = []
    for sign in ["A303","A626"]:
        for site in ("KH","non-KH"):
            for confidence in ("intact","facing"):
                obs = [r for r in solo if r["sign"]==sign and
                       (r["site"]=="Khania")==(site=="KH") and
                       (confidence=="facing" or r["confidence"]=="intact")]
                kinds = Counter(t["type"] for t in obs)
                assert len(obs)==kinds["number"]+kinds["fraction"]
                groups.append(dict(sign=sign,site=site,scope=confidence,links=len(obs),
                    carriers=len({t["carrier"] for t in obs}),whole_start=kinds["number"],
                    fraction=kinds["fraction"],
                    references=" ".join(f"{r['face']}.{r['slot']}" for r in obs)))
    return groups


def check():
    assert __debug__ and sys.argv[1:] in ([], ["--save"])
    save = bool(sys.argv[1:])
    rows,bands = registered()
    tables = {"poses.tsv": rows, "next.tsv":external()}
    for filename, data in tables.items():
        text=csv_text(data)
        path=HERE/filename
        if save:
            path.write_text(text)
        else:
            assert path.read_text()==text
    for kind in ("fit","clear"):
        group=[z for z in rows if z["pose"].endswith("_"+kind) and z["KA"]]
        print(kind,len(group), {q:sum(z[q]>0 for z in group) for q in
              ["base_vertical","base_slant","contract_slant","top","bottom","arc_clearance"]})
    # Examine tier coverage separately from free vertical positioning.
    assert all(z["w3"]>=z["w4"]>=z["w5"]>=z["w6"] for z in rows)
    print("C064 registered fields and corrected tablet adjacencies verified")


if __name__=="__main__":
    check()
