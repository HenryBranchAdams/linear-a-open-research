"""KH 22 and KH 27 earlier marks. Default replay uses no image library.

Read the source notes before attempting an optional independent replication.
"""
from __future__ import annotations

from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics as st
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from registration import apply, fit, inverse

FILES = {"kh22":"0d9a066f8519918321711c11d3c8df2854853f19207adf4ae312cf70880781ad",
         "kh27":"b3eeab44a204bac0b8d600f875fdf72668fca72e8bc8a1729d344e0b47d6829a",
         "preview":"a1d3b1388799a2a5e00df2f1ea1c8ad0935e173d517af9f4eb25bba2524475ea"}


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def audit():
    rows = read("ledger.tsv")
    selected = {(r["draw"],r["hand"]) for r in read("../edges.tsv") if r["hand"] in ("1","2","1?")}
    assert len(rows)==38 and {(r["kh"],r["hand"]) for r in rows}==selected
    counts = {}
    for hand in ("1","2","1?"):
        group = [r for r in rows if r["hand"]==hand]
        objects = {}
        for row in group:
            key = row["kh"].rstrip("ab")
            objects.setdefault(key,set()).add(row["prior"])
        counts[hand] = dict(faces=len(group),objects=len(objects),
                            marked=sum("marked" in v for v in objects.values()),
                            any=sum(v!={"none"} for v in objects.values()))
    assert [(r["objects"],r["marked"],r["any"]) for r in counts.values()]==[
        (27,3,6),(9,2,4),(1,0,0)]
    return counts


def pairs():
    lookup = {(r["group"],r["feature"]):r for r in read("../registration.tsv") if r["id"]=="22"}
    out = []
    for row in read("anchors.tsv"):
        g = row["group"]
        r = lookup[g,row["feature"]]
        out.append((g,False,(200+int(r["photo_x"]),1020+int(r["photo_y"])),
                    (int(row["u"]),int(row["v"]))))
    assert len(out)==28
    return out


def models():
    for mode in ("similarity","affine"):
        for exclude in (False,True):
            rows = [r for r in pairs() if not exclude or r[0]!="A626"]
            m = fit(rows,mode)
            errors = []
            for name in sorted(set(r[0] for r in rows)):
                held = [r for r in rows if r[0]==name]
                train = [r for r in rows if r[0]!=name]
                other = fit(train,mode)
                errors += [math.dist(apply(other,r[2]),r[3]) for r in held]
            err = dict(n=len(rows),held_rms=round(math.sqrt(st.mean(x*x for x in errors)),3),
                       worst=round(max(errors),3))
            yield mode+("_held" if exclude else "_all"),m,err


def ends(r):
    return [(int(r["x"+i]),int(r["y"+i])) for i in ("0","1")]


def line(p,q,step):
    n = max(1,math.ceil(math.dist(p,q)/step))
    return [(p[0]+i*(q[0]-p[0])/n,p[1]+i*(q[1]-p[1])/n) for i in range(n+1)]


def transform(r,m):
    old = ends(r)
    if r["kind"]=="preview":
        return [apply(inverse(m),p) for p in old],old
    return old,[apply(m,p) for p in old]


def printed(im,p,q):
    # The halftone is suppressed on the private image before sampling.
    length = math.dist(p,q)
    u,v = (q[1]-p[1])/length,(p[0]-q[0])/length
    def sample(x,y,d):
        return im.getpixel((round(x+u*d),round(y+v*d)))
    values = []
    for x,y in line(p,q,1.5):
        val = max(.5*(sample(x,y,d-4)+sample(x,y,d+4))-sample(x,y,d)
                  for d in (-1,0,1))
        values.append(val)
    return dict(n=len(values),median=round(st.median(values),2),
                above10=sum(k>10 for k in values),minimum=min(values))


def preview(image,p,q):
    out = {}
    for r in (4,8,12,16):
        lo = []
        for u,v in line(p,q,6):
            x,y = round(u),round(v)
            lo.append(image.crop((x-r,y-r,x+r+1,y+r+1)).getextrema()[0])
        out[str(r)] = dict(n=len(lo),minimum=min(lo),maximum=max(lo),
                           median=st.median(lo),under150=sum(k<150 for k in lo))
    return out


def analyze(images=None):
    out = dict(audit=audit(),views={})
    for key,m,err in models():
        view = dict(calibration=err,paths={})
        for r in read("probes.tsv"):
            printpoints,viewpoints = transform(r,m)
            row = dict(print=[[round(v,3) for v in p] for p in printpoints],
                       preview=[[round(v,3) for v in p] for p in viewpoints])
            if images is not None:
                row["photo_metric"] = printed(images["kh22"],*printpoints)
                row["surface_metric"] = preview(images["preview"],*viewpoints)
            view["paths"][r["name"]]=row
        out["views"][key]=view
    if images is not None:
        out["control27"] = {r["name"]:printed(images["kh27"],*ends(r)) for r in read("earlier.tsv")}
    return out


def extract(paths):
    from PIL import Image,ImageFilter
    images = {}
    for (name,digest),src in zip(FILES.items(),paths,strict=True):
        path = Path(src)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
        im = Image.open(path).convert("L")
        if name!="preview":
            im = im.filter(ImageFilter.GaussianBlur(1))
        images[name]=im
    return analyze(images)


def validate():
    original = json.loads((HERE/"measurements.json").read_text())
    copy = json.loads(json.dumps(original))
    controls = copy.pop("control27")
    assert set(controls)=={r["name"] for r in read("earlier.tsv")}
    for view in copy["views"].values():
        for row in view["paths"].values():
            photo = row.pop("photo_metric")
            assert 0<=photo["above10"]<=photo["n"]
            rendered = row.pop("surface_metric")
            for a,b in zip(("4","8","12"),("8","12","16")):
                assert rendered[a]["minimum"]>=rendered[b]["minimum"]
                assert rendered[a]["maximum"]>=rendered[b]["maximum"]
                assert rendered[a]["under150"]<=rendered[b]["under150"]
    assert copy==analyze()
    return original


if __name__=="__main__":
    if sys.argv[1:]:
        assert len(sys.argv)==6 and sys.argv[1]=="--extract"
        results = extract(sys.argv[2:5])
        with Path(sys.argv[5]).open("x") as f:
            json.dump(results,f,sort_keys=True,indent=1)
            f.write("\n")
    else:
        results = validate()
    print(results["audit"])
    for k,data in results["views"].items():
        print(k,data["calibration"])
        if k=="affine_all":
            for p,w in data["paths"].items():
                a = w["surface_metric"]["8"]
                print(p,w["preview"],w["photo_metric"]["median"],
                      a["minimum"],a["maximum"],a["under150"],"/",a["n"])
    print("KH27",[(k,w["median"]) for k,w in results["control27"].items()])
