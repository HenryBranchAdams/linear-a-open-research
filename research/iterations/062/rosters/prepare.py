"""Independent five-object supplement. Preserve and pseudonymize DĀMOS records.

Run with the pinned file and a new output directory. See PROTOCOL.md.
The annotation module supplies only the answer key after data transformation.
"""
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

SOURCE = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
ATTRIBUTION = ("DĀMOS, F. Aurora, University of Oslo, https://damos.hf.uio.no/, "
               "CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/. "
               "Five selected, normalized, pseudonymized and annotated objects.")
SALT = "UnitSequences-137a0264bc4d7e49"
TARGETS = {"57": ("KN V-(2) 60", 661), "49": ("KN V-(-) 52", 658),
           "5570": ("MY Fo(-) 101", 2328), "4985": ("PY Tn(-) 316", 5357),
           "4334": ("PY An(7) 192", 4705)}
STAGES = ("stripped", "untyped", "typed")
PIECES = re.compile(r"pe-ta-\[•\]|[\[\]⟦⟧⌞⌟]|[^\s\[\]⟦⟧⌞⌟]+")
MARKS = {"⟦":"deletion_start", "⟧":"deletion_end", "⌞":"corner_start",
         "⌟":"corner_end", "[":"open", "]":"close", ",":"separator", "/":"slash"}
ITEMS = set("VIR MUL AUR *215VAS *213VAS *216VAS AUR+*213VAS OLE+WE".split())


def alias(prefix, namespace, name, book):
    unique = "/".join((SALT, namespace, prefix, name))
    suffix = int(sha256(unique.encode()).hexdigest()[:13], 16) % 100000000
    code = prefix + str(suffix).zfill(8)
    assert book.setdefault(code, name) == name
    return code


def segment(s):
    """Finite transcription conventions on these five records."""
    restored = erased = False
    tokens = []
    chars = [" "] * len(s)
    for m in PIECES.finditer(s):
        a, b = m.span()
        chars[a:b] = m.group()
        v = m.group().replace("\u0323", "")
        opts = set()
        if m.group() != v:
            opts.add("uncertain")
        if v in MARKS:
            if v in "[]":
                restored = v == "["
            if v in "⟦⟧":
                erased = v == "⟦"
            t = "gap" if v in "[]" else "divider" if v in ",/" else "mark"
            v = MARKS[v]
        elif v in ("vacat", "vac."):
            t, v = "vacat", "space"
        elif v == "vest.":
            t, v = "trace", "unknown"
        elif v == "angustum":
            t, v = "mark", "narrow"
        elif v.isdigit():
            t, v = "number", int(v)
            assert v > 0
        elif v in ITEMS:
            t = "item"
        elif v in ("S", "V"):
            t = "unit"
        else:
            t = "word"
            assert v == "pe-ta-[•]" or re.fullmatch(r"[a-z*0-9-]+", v), v
            if "•" in v:
                opts.update(["uncertain", "fragment"])
            if v.startswith("-") or v.endswith("-"):
                opts.add("fragment")
        if t in ("word", "number", "item", "unit") and (s[b:b+1] == "[" or (a and s[a-1] == "]")):
            opts.add("fragment")
        if restored:
            opts.add("restored")
        if erased:
            opts.add("erased")
        tokens.append(dict(t=t, v=v, flags=sorted(opts)))
        if v == "pe-ta-[•]":
            tokens.append(dict(t="gap", v="internal", flags=[]))
    assert not erased and "".join(chars) == s
    return tokens


def lines(content):
    face, extra = "r", 0
    result = []
    for s in content.splitlines():
        s = s.strip()
        if s in ("v.", "lat. inf."):
            face = "v" if s == "v." else "edge"
            label = face + ".start"
            tokens = [dict(t="mark", v="face" if face=="v" else "edge", flags=[])]
        else:
            m = re.match(r"^\.\d+[ab]?", s)
            if m:
                label, s = face + m[0], s[m.end():]
            else:
                extra += 1
                label = face + ".extra" + str(extra)
            if s == "reliqua pars sine regulis":
                tokens = [dict(t="mark", v="unruled", flags=[])]
            else:
                tokens = segment(s)
        result.append(dict(line=label, tokens=tokens))
    assert len(set(l["line"] for l in result)) == len(result)
    return result


def blind(rows, stage, ids, vocab):
    result = []
    for uid in sorted(ids):
        out = []
        for line in rows[uid]:
            items = []
            for t in line["tokens"]:
                kind = t["t"]
                if stage == "stripped" and kind in ("item", "unit"):
                    continue
                if kind in ("word", "item", "unit"):
                    k = "group" if stage == "untyped" else kind
                    prefix = k[0].upper()
                    v = alias(prefix, stage, t["v"], vocab)
                    items.append(dict(t=k, v=v, flags=t["flags"]))
                else:
                    items.append(t)
            out.append(dict(line=line["line"], tokens=items))
        result.append(dict(id=uid, lines=out))
    return dict(schema=1, attribution=ATTRIBUTION, stage=stage, documents=result)


def generate(source):
    source = Path(source)
    assert sha256(source.read_bytes()).hexdigest() == SOURCE
    selected = {d["id"]:d for d in json.loads(source.read_bytes())["documents"] if d["id"] in TARGETS}
    ids, rows, vocab = {}, {}, {}
    assert set(selected) == set(TARGETS)
    for i, d in sorted(selected.items()):
        heading, locator = TARGETS[i]
        assert d["heading_short"] == heading and d["support"] == "tablet"
        uid = alias("D", "objects", i, vocab)
        ids[uid] = dict(damos_id=i, heading=heading, joins=d["joins"], url=d["permalink"],
                        liber="https://liber.cnr.it/tablet/view/"+str(locator))
        rows[uid] = lines(d["content"])
    files = {stage: blind(rows, stage, ids, vocab) for stage in STAGES}
    return files, ids, rows, dict(sorted(vocab.items()))


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1)+"\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("python3 -B prepare.py /path/to/damos.json NEW_DIRECTORY")
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=False)
    files, ids, rows, vocab = generate(sys.argv[1])
    for stage, data in files.items():
        save(dest / (stage+".json"), data)
    from roles import annotate
    save(dest / "key.json", annotate(ids, rows, vocab, SOURCE, ATTRIBUTION))
