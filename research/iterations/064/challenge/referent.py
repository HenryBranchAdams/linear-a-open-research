"""Which spelling sequences support either side of the Archanes proposal?"""
import argparse
from collections import Counter
from pathlib import Path
import re
import json

from edges import SOURCE

HERE = Path(__file__).resolve().parent
QUERIES = {"KA-NE": ("KA","NE"),"A-KA-NE":("A","KA","NE"),
           "KI-PI-A314":("KI","PI","A314"),"KI-PI":("KI","PI"),
           "PI-A314":("PI","A314"),
           # Added after the fifth-century comparandum Acharna was located.
           "KA-NA":("KA","NA"),"A-KA-NA":("A","KA","NA")}


def run():
    records = json.loads(SOURCE.read_text())["documents"]
    hits = {q:[] for q in QUERIES}
    total = Counter()
    seen_objects = set()
    represented = {d["document_face"] for d in records}
    def group(k):
        return k[:-1] if k[-1:] in ("a","b") and {k[:-1]+"a",k[:-1]+"b"}<=represented else k
    for record in records:
        face = record["document_face"]
        if face.startswith("ARKH "):
            continue
        seen_objects.add(group(face))
        total["faces"] += 1
        total["faces_with_groups"] += bool(record["sequences"])
        genre = (record["metadata_text"] or "").split("found",1)[0].strip()
        for entry in record["sequences"]:
            total["groups"] += 1
            signs = entry["signs"]
            # Parallel tokenization of the literal spelling distinguishes
            # a sequence crossing an unknown sign from neighbours.
            form = entry["form"]
            raw = re.split("-",form.lstrip("]").rstrip("["))
            for q,query in QUERIES.items():
                n = len(query)
                indices = [i for i in range(len(raw)-n+1) if tuple(raw[i:i+n])==query]
                by_sign = [i for i in range(len(signs)-n+1) if tuple(signs[i:i+n])==query]
                if not indices and not by_sign:
                    continue
                hits[q].append({"face":face,"stem":group(face),"genre":genre,
                    "index":entry["sequence_index_zero_based"],"form":form,
                    "classes":entry["reading_classes"],"signs":signs,
                    "exact":form==q,"spelling_positions":indices,"sign_positions":by_sign,
                    "previous":[raw[i-1] if i else None for i in indices],"url":record["url"]})
    total["grouped_stems"] = len(seen_objects)
    summary = {}
    for k,rows in hits.items():
        summary[k] = {"exact":sum(r["exact"] for r in rows),
                      "literal_groups":sum(bool(r["spelling_positions"]) for r in rows),
                      "literal_stems":len({r["stem"] for r in rows if r["spelling_positions"]}),
                      "encoded_groups":sum(bool(r["sign_positions"]) for r in rows)}
    assert total["faces"]==792
    return {"coverage":dict(total),"summary":summary,"hits":hits}


if __name__=="__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args = parser.parse_args()
    result = run()
    print(result["coverage"])
    for q,row in result["summary"].items():
        print(q,row,[(r["face"],r["form"]) for r in result["hits"][q]])
    text = json.dumps(result,indent=1,ensure_ascii=False)+"\n"
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert (HERE/"referent.json").read_text()==text
