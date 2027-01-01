"""Optional check from private copies of the public DAI search pages. No network I/O."""
from collections import defaultdict
import json
from pathlib import Path
import re
import sys

import matrix


def retrieve(root, prefix, total):
    seen = set()
    for start in range(0, total, 100):
        data = json.loads((root / f"{prefix}{start}.json").read_text(encoding="utf8"))
        assert data["size"] == total and data["searchParameters"]["offset"] == start
        for entry in data["entities"]:
            identity = entry["entityId"]
            assert identity not in seen
            seen.add(identity)
            summary = re.sub("<[^>]*>", "", "\n".join(entry["highlights"]["searchableContent"]))
            inventory = "".join(entry["title"].split("\n")[-1].split())
            yield identity, inventory, entry["title"].split("\n")[0].strip(), summary
    assert len(seen) == total


def form(name):
    if name == "n":
        return "?"
    if "Rückseite" in name:
        code = "O" if "Ende offen" in name else "S" if "steil" in name else "B"
    else:
        assert "Pyramide" in name
        code = "C" if "Basis" in name else "P"
    return code + ("?" if "?" in name else "")


def main(root):
    carriers = {}
    negative = defaultdict(set)
    inventory454 = {}
    for key, size in [("ht", 861), ("no", 231)]:
        for eid, inventory, title, summary in retrieve(root, key, size):
            codes = re.findall(r"CMS\s*- Nummer:\s*II,6\s*(\d+)", summary)
            if len(codes) != 1:
                continue
            cms = int(codes[0])
            m = re.search(r"SchriftzeichenHT\s*Wa\s*(\d+)", summary)
            if inventory.startswith("HMs454/"):
                suffix = inventory.split("/")[-1]
                assert suffix not in inventory454
                inventory454[suffix] = (str(eid), m[1] if m else "-", str(cms))
            if cms not in {11,13,28,85,110,134}:
                continue
            if key == "no":
                assert "Schriftzeichennein" in summary
                negative[cms].add(eid)
            elif m:
                wa = int(m[1])
                assert wa not in carriers
                carriers[wa] = (cms, form(title), eid)
            else:
                assert eid == 1161490 and "Wc 3015" in summary
    assert carriers == matrix.links()
    assert negative == {11: {1162952,1162955,1162956}, 28: {1163216},
                        110: {1161681,1161686}, 134: {1163270}}
    assert inventory454 == {
        r["hm454"]: (r["entity"], r["wa"], r["cms"])
        for r in matrix.tsv("omitted/hm454.tsv")}
    print("DAI catalogue cross-check passed. 506 Wa links, 7 negative fields, 31 HMs 454 rows.")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run python3 -B verify_catalogue.py DIRECTORY with assertions enabled.")
    main(Path(sys.argv[1]))
