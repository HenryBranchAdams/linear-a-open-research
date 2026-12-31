"""Audit trial inputs without needing any other series or disclosing held texts.

Usage: python3 -B source.py /path/to/damos-corpus.json [training|predictor|outcome]
Keep windows, downloads and complete transcriptions off Git.
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

INPUT = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
SPLIT = {
    "training": ("En609", "En659", "Eo224", "Eo351", "Eo444"),
    "predictor": ("Eo160", "Eo211", "Eo247", "Eo268", "Eo269",
                  "Eo276", "Eo278", "Eo281", "Eo371", "Eo471"),
    "outcome": ("En74", "En467"),
}


def read(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == INPUT
    out = {}
    for doc in json.loads(raw)["documents"]:
        if doc["site"] != "Pylos" or doc["series"] != "E" or doc["subseries"] not in ("n", "o"):
            continue
        if doc["lost"] or not doc["content"] or doc["support"] != "tablet":
            continue
        name = "E" + doc["subseries"] + doc["heading_short"].split()[-1]
        assert name not in out
        assert str(doc["scribe"]) == ("1" if name.startswith("En") else "41")
        out[name] = doc
    assert sorted(out) == sorted(k for subset in SPLIT.values() for k in subset)
    return out


def plain(text):
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))


def lines(doc):
    return [" ".join(raw.split()) for raw in doc["content"].splitlines() if raw.strip()]


def digest(doc):
    return hashlib.sha256(doc["content"].encode()).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    src = read(Path(sys.argv[1]))
    if len(sys.argv) == 2:
        print("PY En/Eo. Training, predictor, outcome inventories", [len(v) for v in SPLIT.values()])
    else:
        for key in SPLIT[sys.argv[2]]:
            print(key, src[key]["id"], digest(src[key]))
            print("\n".join(lines(src[key])))
