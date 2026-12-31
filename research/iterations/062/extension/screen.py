"""Rebuild the extension's selection register from pinned DĀMOS v2.

Selection uses no amount, equality, shared date, hand, condition or word order.
The KN X 409 historical alias is KN Ga 409 in this source.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

SOURCE = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
ATTRIBUTION = ("DĀMOS, F. Aurora, University of Oslo, https://damos.hf.uio.no/. "
               "CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/. "
               "Selected identifiers, lexical and numerical features with our annotations.")
WORDS = set("a-pu-do-si do-so-mo do-si-mi-ja di-do-si di-do-to o-u-di-do-si e-re-u-te-ro "
            "e-re-u-te-ra e-re-u-te-ro-se o-pe-ro o-pe-ro-si o-o-pe-ro-si".split())
VARIANTS = {"o-u-di-do-to": "negative_passive", "re-u-te-ra": "spelling_variant"}
RESERVED = {"49", "57", "4334", "4985", "5570"}
FRAGMENTS = {
    "a-pu-do": "a-pu-do-?", "di-do-": "di-do-?", "do-si": "?-do-si",
    "u-te-ro": "?-u-te-ro", "e-re-u-te": "e-re-u-te-?", "e-re-u": "e-re-u-?",
}
ROLE = {
    "a-pu-do-si":"payment", "o-u-di-do-si":"nonperformance", "e-re-u-te-ro":"free",
    "e-re-u-te-ra":"free", "re-u-te-ra":"free", "e-re-u-te-ro-se":"release",
    "o-pe-ro":"deficit", "o-o-pe-ro-si":"owe", "o-pe-ro-si":"owe", "o":"candidate_shortfall",
    "o-u-di-do-to":"negative_passive", "do-so-mo":"contribution", "do-si-mi-ja":"due",
    "di-do-si":"giving", "di-do-to":"transfer", "o-da-a2":"transition",
}
DOT = "\u0323"


def primary(row):
    if row["id"] in RESERVED:
        return False
    if row["site"] == "Pylos":
        return row["series"] == "N"
    if row["site"] == "Knossos":
        return (row["series"] + row["subseries"] in ("Ga","Og","Fh") or
                bool(re.match(r"KN X(?:\([^)]*\))? 409(?:\D|$)", row["heading"])))
    text = row["content"].replace(DOT,"").lower()
    return bool(WORDS.intersection(re.findall(
        r"(?<![a-zA-Z0-9*\-])(?:[a-z0-9*]+-)+[a-z0-9*]+(?![a-zA-Z0-9*\-])", text)))


def selection(raw):
    assert sha256(raw).hexdigest() == SOURCE
    docs = json.loads(raw)["documents"]
    original = [r for r in docs if primary(r)]
    assert len(original) == 362
    ids = {r["id"] for r in original}
    ge = [r for r in docs if r["site"]=="Mycenae" and r["series"]+r["subseries"]=="Ge"]
    assert len(ge)==6 and [r["id"] for r in ge if r["id"] in ids] == ["5574"]
    for r in original:
        yield r,"primary"
    for r in ge:
        if r["id"] not in ids:
            yield r,"companion"


def terms(row):
    out = []
    for no,line in enumerate(row["content"].splitlines(),1):
        match = re.match(r"^\s*(\.(?:\d+[abAB]?|[abAB]))\b",line)
        label = match[1] if match else "line_"+str(no)
        for i,m in enumerate(re.finditer(r"\S+",line)):
            p = m.group()
            norm = p.replace(DOT,"").strip("⟦⟧⌞⌟,'")
            cleaned = re.sub(r"[\[\]?]", "", norm)
            spec = ROLE.get(cleaned)
            if not spec and cleaned in FRAGMENTS and ("[" in p or "]" in p):
                spec = "fragment"
                cleaned = FRAGMENTS[cleaned]
            if not spec:
                continue
            qualifiers = []
            if DOT in p:
                qualifiers.append("underdot")
            if "[" in p or "]" in p or "?" in p:
                qualifiers.append("break_or_supply")
            if line[:m.start()+1].count("⟦") > line[:m.start()+1].count("⟧"):
                qualifiers.append("erased")
            if cleaned in VARIANTS:
                qualifiers.append(VARIANTS[cleaned])
            out.append([label,i,cleaned,spec,qualifiers])
    return out


def numbers(row):
    # Used only after selection. For PY N tablets the commodity is SA.
    if row["site"] != "Pylos":
        return None
    values=[]
    for no,line in enumerate(row["content"].splitlines(),1):
        for p in line.split():
            s = p.replace(DOT,"").strip("⌞⌟[]")
            if s.isdecimal():
                values.append([no,int(s),("qualified" if s!=p else "printed")])
    return values


def make(raw):
    data=[]
    for row, kind in selection(raw):
        vals = terms(row)
        item = dict(id=row["id"], heading=row["heading_short"], joins=row["joins"],
                    hand=row["scribe"], series=row["series"]+row["subseries"], selected=kind,
                    terms=vals)
        if row["site"]=="Pylos":
            item["sa"] = numbers(row)
        data.append(item)
    # Uninterpreted overlap screen. Prefixes and endings at breaks, grammatical
    # words, homographs and uncertain readings can enter. Never treat as joins.
    labels = {}
    for row,_ in selection(raw):
        labels[row["id"]] = set(re.findall(
            r"(?<![a-zA-Z0-9*\-])(?:[a-z0-9*]+-)+[a-z0-9*]+(?![a-zA-Z0-9*\-])",
            row["content"].replace(DOT, ""))) - WORDS - VARIANTS.keys()
    for r in data:
        if r["id"] in {"4888","4889","5574","377","395","1364","1365","321","330","1814"}:
            same_site = [q for q in data if r["heading"][:2]==q["heading"][:2] and q!=r]
            r["overlap"] = {q["id"]:sorted(labels[q["id"]]&labels[r["id"]])
                            for q in same_site if labels[q["id"]]&labels[r["id"]]}
    data.sort(key=lambda r:int(r["id"]))
    return dict(attribution=ATTRIBUTION, sha256=SOURCE, documents=data)


def save(dest,data):
    dest.write_text(json.dumps(data,ensure_ascii=False,indent=1)+"\n")


if __name__ == "__main__":
    if len(sys.argv)!=3:
        sys.exit("python3 -B screen.py DĀMOS_INPUT OUTPUT_JSON")
    target=Path(sys.argv[2])
    assert not target.exists()
    data = make(Path(sys.argv[1]).read_bytes())
    save(target,data)
    print(Counter(r["series"] for r in data["documents"]))
