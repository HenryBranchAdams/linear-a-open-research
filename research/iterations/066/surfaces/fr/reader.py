"""DĀMOS Fr-only mask. No full source or answer key exported."""
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
SOURCE = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"


def code(value, prefix):
    return prefix + hashlib.sha256(("C066 | " + str(value)).encode("utf-8")).hexdigest()[:9]


def docs(source):
    data = source.read_bytes()
    assert hashlib.sha256(data).hexdigest() == SOURCE
    records = {}
    for r in json.loads(data)["documents"]:
        if (r["site"], r["series"], r["subseries"]) != ("Pylos", "F", "r"):
            continue
        tag = code(r["id"], "d")
        assert tag not in records
        records[tag] = r
    return dict(sorted(records.items()))


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


def encode(r):
    # Case, punctuation and digit positions only. Lowercase indices (e.g. CV3)
    # stay part of the syllable label. Uppercase tail tags are kept separately.
    stream, unmask = [], {}
    damaged = any(x in r["content"] for x in "[]⌞⌟±")
    uncertain = strip(r["content"]) != r["content"]
    hand = code(r["scribe"], "h") if r["scribe"] else "-"
    unknown_hand = not r["scribe"] or "?" in r["scribe"]
    for line, row in enumerate(r["content"].splitlines(), 1):
        for raw in row.split():
            plain = strip(raw)
            token = plain.strip("[]⌞⌟")
            if not token or token.startswith(".") or token.endswith("."):
                continue
            value = re.sub(r"[\[\]⌞⌟]", "", token)
            item = {"row": line, "mark": value != raw}
            if value == ",":
                item["type"] = "D"
            elif value.isdigit():
                item["type"] = "N"
            elif value.islower():
                form = value.strip("-")
                assert re.fullmatch(r"[a-z]+[23]?(?:-[a-z]+[23]?)*", form)
                signs = form.split("-")
                word = code(form, "w")
                item.update(type="W", word=word, n=len(signs), last=code(signs[-1], "s"))
                assert unmask.setdefault(word, form) == form
            else:
                assert value.isupper()
                head = re.split(r"[+±]", value, 1)[0]
                t = {1: "U", 2: "X", 3: "C"}[len(head)]
                if "±" in value:
                    t = "X"
                item.update(type=t, shape=code(value, "g"))
            stream.append(item)
    return dict(stream=stream, damage=damaged, marked=uncertain, hand=hand, handq=unknown_hand), unmask


def mask(source):
    masked, key = {}, {}
    for tag, r in docs(source).items():
        masked[tag], names = encode(r)
        for k, v in names.items():
            assert key.setdefault(k, v) == v
    return json.dumps(masked, sort_keys=True, separators=(",", ":"))+"\n"


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("python3 -B reader.py path/to/source.json")
    print(mask(Path(sys.argv[1])), end="")
