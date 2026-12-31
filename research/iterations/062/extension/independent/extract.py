"""Independent coverage audit. See ../COVERAGE.md and REVIEW.md.

Rebuild observed features from a local copy of the pinned DĀMOS v2 release.
The full source is unnecessary for offline replay. No quantity selects a row.
"""
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCE = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
ATTRIBUTION = ("DĀMOS v2, Federico Aurora, University of Oslo, https://damos.hf.uio.no/, "
               "CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/. "
               "Selected fields, normalized, filtered and annotated.")
TERMS = set("a-pu-do-si do-so-mo do-si-mi-ja di-do-si di-do-to o-u-di-do-si e-re-u-te-ro "
            "e-re-u-te-ra e-re-u-te-ro-se o-pe-ro o-pe-ro-si o-o-pe-ro-si".split())
TOKEN = re.compile(r"(?<![a-zA-Z0-9*\-])(?:[a-z0-9*]+-)+[a-z0-9*]+(?![a-zA-Z0-9*\-])")
EXCLUDE = {"49","57","4334","4985","5570"}
# Supplementary damaged and lexical control readings. Never use as full matches.
PROBES = {
    "5200":"e-re-u-te-ri","5253":"a-pu[-wa","5288":"a-pu[-wa","5441":"]do-si",
    "5527":"a-pu-do-ke","5547":"o-pe-[","5549":"o-pe[","5600":"o-pe-ra-no-re",
    "5606":"o-pe-[","5620":"o-pe-ra-no-ro",
}
# Candidate name, product, measure and slot sets. These refer to the token
# before a number unless the entry contains an incomplete product.
# M, V or Z by itself never identifies a commodity.
MATCH_NAMES = {
    "5572": [".1 pe-se-ro",".2 pu2-ke",".3 pe-ke-u",".4B ka-e-se-we",".5B ke-po"],
    "5573": [".1 ke-po",".2 pu-ke-o",".3 i-na-o",".4 ra-ke-da-no",
             ".5 a-ke-re-wi-jo",".6 pe-ke-u",".7 pu-wo"],
    "5574": [".1 ke-e-pe",".2 i-na-o-te",".3 ra-ke-da-no-re",
             ".4 a-ke-re-wi-jo",".5 pu-ke"],
    "5575": [".1 pe-se-ro",".2B pu2-ke",".3B pe-ke-u",".4B ka-e-se-u",".5 ke-po",".6B i-na-o"],
    "5576": [".2 a-ke-re-u-te"],
    "5577": [".4B pu2-ke"],
}
# Every quantity on Ge 603/604 with a potentially comparable product
# on the opposite tablet. Each entry is line -> (row, token preceding
# amount, local product key, optional interpretive qualification).
READINGS = {
    "5573":{
        ".1a":[(1,"*155VAS","*155VAS","upper")],
        ".1":[(1,"e-ru-ta-ra M","red M","")],
        ".2a":[(2,"ka-na-ko M","ka-na-ko M","upper"),(2,"*155VAS","*155VAS","upper")],
        ".2":[(2,"KU V","KU V",""),(2,"MA Z","MA Z",""),
              (2,"SA Z","SA Z",""),(2,"ko-no","ko-no","")],
        ".3":[(3,"KU V","KU V",""),(3,"ko-no","ko-no",""),(3,"e-ru M","red M","short")],
        ".4":[(4,"KU V","KU V",""),(4,"ko-no","ko-no",""),(4,"*155VAS","*155VAS","")],
        ".5":[(5,"KU V","KU V",""),(5,"MA V","MA V",""),
              (5,"no-ko","ko-no","inversion"),(5,"*155VAS","*155VAS","")],
        ".6":[(6,"KU V","KU V","compound Z"),(6,"MA V","MA V",""),
              (6,"ko-no","ko-no",""),(6,"ka-na-ko M","ka-na-ko M",""),
              (6,"*155VAS","*155VAS","")],
        ".7":[(7,"KU V","KU V",""),(7,"MA V","MA V","open"),
              (7,"DE","DE",""),(7,"*155VAS","*155VAS","")],
    },
    "5574":{
        ".1":[(1,"DE","DE",""),(1,"KU V","KU V","")],
        ".2":[(2,"KU V","KU V",""),(2,"SA V","SA V",""),
              (2,"ko-no","ko-no",""),(2,"se-ri-no M","se-ri-no M",""),
              (2,"*155VAS","*155VAS","added")],
        ".3":[(3,"e-ru-ta-ra M","red M",""),(3,"MA V","MA V",""),(3,"SA V","SA V","")],
        ".4":[(4,"e-ru-ta-ra M","red M","")],
        ".5":[(5,"ka-na-ko M","ka-na-ko M",""),(5,"MA Z","MA Z",""),(5,"SA Z","SA Z","")],
    },
}
DOT = "\u0323"


def words(line):
    return set(TOKEN.findall(line.replace(DOT,"").lower()))


def candidates(rows):
    selected = {}
    for sid, d in rows.items():
        if sid in EXCLUDE:
            continue
        s = d["site"]
        sub = d["series"]+d["subseries"]
        if s=="Pylos":
            eligible = d["series"]=="N"
        elif s=="Knossos":
            eligible = sub in ("Ga","Og","Fh") or re.match(r"KN X(?:\([^)]*\))? 409\b",d["heading"])
        else:
            eligible = bool(words(d["content"]) & TERMS)
        if eligible:
            selected[sid] = "primary"
    assert len(selected)==362
    for sid,d in rows.items():
        if d["site"]=="Mycenae" and d["series"]+d["subseries"]=="Ge":
            selected.setdefault(sid,"companion")
    assert len(selected)==367
    return selected


def amount_vectors(raw):
    """PY N, KN source contrasts, digits only. Keep the order in the edition."""
    found=[]
    for no,line in enumerate(raw.splitlines(),1):
        for token in line.split():
            clean=token.replace(DOT,"").strip("[]⌞⌟")
            if clean.isdecimal():
                found.append([no,int(clean),token])
    return found


def extract(file):
    raw = Path(file).read_bytes()
    assert sha256(raw).hexdigest()==SOURCE
    data = json.loads(raw)["documents"]
    rows = {r["id"]:r for r in data}
    assert len(rows)==len(data)
    selected = candidates(rows)
    assert rows["377"]["heading_short"]=="KN Ga(3) 409"
    assert rows["1364"]["joins"]=="+ 1531"
    assert {s for s in selected if rows[s]["site"]=="Mycenae"}==set(MATCH_NAMES)|{"5635"}
    counts, vectors = {}, {}
    for sid,stage in selected.items():
        r=rows[sid]
        key=stage+" "+r["site"]+" "+r["series"]+r["subseries"]
        counts[key]=counts.get(key,0)+1
        if r["site"]=="Pylos" or sid in {"395","431","1364","1365","1540","2323","2338"}:
            vectors[sid] = [r["heading_short"],amount_vectors(r["content"])]
    assert len(vectors)==113
    nn = rows["4888"]["content"]
    towns = sorted(words(nn)-{"o-o-pe-ro-si","ri-no","o-pe-ro"})
    assert len(towns)==9
    matches = {}
    for t in towns:
        matches[t]=[k for k in selected if rows[k]["site"]=="Pylos" and rows[k]["subseries"]=="a"
                    and t in words(rows[k]["content"])]
    extra = {}
    for sid,w in PROBES.items():
        r=rows[sid]
        assert sid not in selected and w in r["content"].replace(DOT,"")
        extra[sid] = [r["heading_short"],w]
    byname, events = {}, []
    for sid, rosters in MATCH_NAMES.items():
        r = rows[sid]
        assert r["series"]+r["subseries"]=="Ge"
        full = {p.split()[0]:" ".join(p.split()[1:]) for p in r["content"].split("v.→",1)[0].splitlines()
                if p.strip().startswith(".")}
        byname[sid]=[]
        for pair in rosters:
            n,w=pair.split()
            line=full[n]
            first=line.split().index(next(t for t in line.split() if w==t.replace(DOT,"")))
            byname[sid].append([n,line.split()[first]])
        for tag,spec in READINGS.get(sid,{}).items():
            line = full[tag]
            tokens = [t for t in line.split() if t != "]"]
            norm = " ".join(line.replace(DOT,"").replace("'","").replace("]","").split())
            for target,mark,code,flag in spec:
                pats = re.findall(r"(?<!\S)"+re.escape(mark)+r"\s+([0-9]+)(?=\s|\[|$)",norm)
                assert len(pats)==1,(sid,tag,mark,line)
                i=norm.split().index(mark.split()[0])
                raw_field = " ".join(tokens[i:i+len(mark.split())+1])
                check = raw_field.replace(DOT,"").replace("'","").strip("[]")
                assert check == mark+" "+pats[0],(sid,tag,raw_field)
                events.append([sid,tag,target,code,int(pats[0]),flag,raw_field])
    return dict(attribution=ATTRIBUTION,sha256=SOURCE,coverage=counts,vectors=vectors,
                outside=extra,na_matches=matches,ge_names=byname,ge_products=events)


if __name__=="__main__":
    assert __debug__
    result=extract(sys.argv[1])
    if len(sys.argv)>2:
        with Path(sys.argv[2]).open("x") as f:
            json.dump(result, f, ensure_ascii=False, indent=1)
            f.write("\n")
    else:
        assert json.loads((HERE/"observed.json").read_text())==result
        print("Input and selected features verified against original DĀMOS v2.")
