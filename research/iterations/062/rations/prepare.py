"""C062 Pylos Ab benchmark. Read a verified DĀMOS v2 file, emit derivatives.

The label-blind split used by the scorer is retained as development.json
and holdout.json. Key released after prediction, never used to choose a row.
"""
from pathlib import Path
from hashlib import sha256
import json
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCE = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
ATTRIBUTION = ("DĀMOS, F. Aurora, University of Oslo, https://damos.hf.uio.no/, "
               "CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/. "
               "Selected, normalized, pseudonymized and annotated.")
# Public reproducibility parameter once the script is released, no secret.
SALT = "AegeanC062/PYAb/d882dfa2f3ee6fbc2b"
DOT = "\u0323"
TOKEN = re.compile(
    r"vacat|vac\.|sup\. mut\.|inf\. mut\.|"
    r"[\[\]⟦⟧⌞⌟]|[^\s\[\]⟦⟧⌞⌟]+")
VOCAB = {}
JOIN_IDS = set()


def opaque(tag, value):
    if value is None:
        return None
    bits = sha256((SALT + "/" + tag + "/" + value).encode()).hexdigest()
    code = tag + str(int(bits[:12], 16) % 10000000).zfill(7)
    assert VOCAB.setdefault(code, value) == value
    return code


def samples(source):
    assert sha256(source.read_bytes()).hexdigest() == SOURCE
    rows = [doc for doc in json.loads(source.read_bytes())["documents"]
            if doc["site"]=="Pylos" and doc["series"]+doc["subseries"]=="Ab"]
    assert len(rows)==47
    def key(r):
        return sha256(("C062-PY-Ab-v1/"+r["id"]).encode()).hexdigest(),int(r["id"])
    result = {}
    for rank,row in enumerate(sorted(rows,key=key)):
        n=int(re.search(r" (\d+)$",row["heading_short"])[1])
        joined=[int(v) for v in re.findall(r"(?:\+|\[\+\])\s*(\d+)",row["joins"] or "")]
        assert not JOIN_IDS.intersection([n,*joined])
        JOIN_IDS.update([n,*joined])
        split = "development" if rank < (len(rows)+1)//3 else "holdout"
        result[opaque("D",row["id"])] = row,n,"Ab",split
    assert len(result)==47
    return result


def plain(s):
    return s.replace(DOT, "")


def tokenize(raw,unlabelled):
    """Preserve gaps within words as separate tokens. No restoration by the preparer."""
    m = re.match(r"\.(?:[AB][ab]?|\d+[a-zA-Z]?)", raw)
    line = m.group() if m else unlabelled
    start = m.end() if m else 0
    if raw=="v.":
        return dict(line="v.",tokens=[])
    spans = []
    erased = restored = False

    def add(t, v, x, flags=()):
        opts = set(flags)
        if erased:
            opts.add("erased")
        if restored:
            opts.add("restored")
        spans.append(dict(t=t, v=v, x=x, flags=sorted(opts)))

    mask = [" "] * len(raw)
    for piece in TOKEN.finditer(raw, pos=start):
        x, end = piece.span()
        token, norm = piece.group(), plain(piece.group())
        mask[x:end] = token
        flags = set()
        if DOT in token:
            flags.add("uncertain")
        if (x > 0 and raw[x-1] == "]") or raw[end:end+1] == "[":
            flags.add("fragment")
        if norm in ("⟦", "⟧"):
            erased = norm == "⟦"
            add("mark", "deletion_start" if erased else "deletion_end", x)
        elif norm in ("⌞", "⌟"):
            add("mark", "corner_start" if norm == "⌞" else "corner_end", x)
        elif norm in ("[", "]"):
            restored = norm == "["
            add("gap", "open" if restored else "close", x)
        elif norm == "sup. mut.":
            add("gap", "top", x)
        elif norm in ("inf. mut.", "mutila"):
            add("gap", "bottom" if norm.startswith("inf") else "lost", x)
        elif norm in ("vac.", "vacat"):
            add("vacat", "space", x)
        elif norm == ",":
            add("divider", "separator", x, flags)
        elif norm == "qs":
            add("trace", "unknown", x, flags)
        elif norm.isdigit():
            assert int(norm) > 0
            add("number", int(norm), x, flags)
        elif norm=="T":
            add("unit", opaque("U", norm), x, flags)
        elif norm in ("MUL", "VIR", "TA", "DA", "NI", "GRA"):
            add("item", opaque("I", norm), x, flags)
        else:
            assert re.fullmatch(r"[\-a-z*0-9]+", norm) and re.search("[a-z]", norm), norm
            if norm.startswith("-") or norm.endswith("-"):
                flags.add("fragment")
            add("word", opaque("W", norm), x, flags)
    assert "".join(mask)[start:] == raw[start:] and not erased
    return dict(line=line, tokens=spans)


def read(rows):
    docs = {}
    for uid, (raw, _, _, _) in sorted(rows.items()):
        lines = [tokenize(t,"edge"+str(i)) for i,t in enumerate(raw["content"].splitlines(),1)]
        assert len({r["line"] for r in lines}) == len(lines)
        doc = dict(id=uid, hand=opaque("H", raw["scribe"]),
                   place=opaque("P", raw["find_area"]), lines=lines)
        docs[uid] = doc
    return docs


def save(dest, data):
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")


def generate(source, output):
    VOCAB.clear()
    JOIN_IDS.clear()
    rows = samples(source)
    docs = read(rows)
    for fold in ("development", "holdout"):
        items = [doc for uid, doc in docs.items() if rows[uid][3] == fold]
        save(output / (fold + ".json"), dict(schema=1, attribution=ATTRIBUTION, documents=items))
    return rows, docs


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("python3 -B prepare.py /path/to/damos.json NEW_DIRECTORY")
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=False)
    records, documents = generate(Path(sys.argv[1]), dest)
    from roles import key
    save(dest / "key.json", key(records, documents, VOCAB, ATTRIBUTION, SOURCE))
