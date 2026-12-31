"""Word and mark extraction for the En/Eo test. No text is required for offline replay."""
import csv
import hashlib
import re
from pathlib import Path

import source

HERE = Path(__file__).resolve().parent
FORECAST = "aa0002069370e7da2c4c4968c3a1d42b0e5541a012b8610d99a9f8495ebd6275"


def tsv(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def qty(t):
    return tuple(t[k] for k in ("GRA", "T", "V"))


def forecasts():
    assert hashlib.sha256((HERE / "forecast.tsv").read_bytes()).hexdigest() == FORECAST
    rows = tsv("forecast.tsv")
    assert len(rows) == 25
    assert len({(r["source"], r["line"]) for r in rows}) == 25
    return rows


def plain(line):
    """DĀMOS convention. Retain supplied content in the lexical sensitivity layer."""
    line = re.sub(r"⟦.*?⟧", "", line)
    return re.sub(r"[\[\]⌞⌟,]", "", source.plain(line)).strip()


def amount(line):
    pieces = plain(line).split("GRA")
    if len(pieces) == 1:
        return ("-", "-", "-")
    assert len(pieces) == 2
    m = re.fullmatch(r"(?:(\d+)\s*)?(?:T\s*(\d+)\s*)?(?:V\s*(\d+)\s*)?", pieces[1].strip())
    assert m, pieces
    return m.groups("-")


def flags(items):
    result = []
    for item in items:
        # Number the source tokens whose extraction depends on an editorial mark.
        tests = [("q", source.plain(item) != item),
                 ("g", "[" in item or "]" in item),
                 ("r", "⟦" in item or "⟧" in item),
                 ("i", "⌞" in item or "⌟" in item)]
        result.append("".join(k for k, test in tests if test))
    return ",".join(f"{j}{x}" for j, x in enumerate(result, 1) if x) or "-"


def extract_held(docs):
    """Sparse outcome table. Common formulae use codes, avoiding full reproductions."""
    lines = ["en\tline\tkind\tlabel\tdescriptor\tclause\tGRA\tT\tV\tmarks"]
    for key in source.SPLIT["outcome"]:
        for original in source.lines(docs[key]):
            tag, raw = original.split(" ", 1)
            n = str(int(tag[1:]))
            values = plain(raw).split("GRA")[0].split()
            q = amount(raw)
            if values in (["angustum"], ["vac."]):
                kind, label, desc, clause = "space", "-", "-", values[0]
            elif values[0] == "o-da-a2":
                kind = "group"
                label = values[values.index("ko-to-na") - 1]
                assert values[1] == "o-na-te-re" and len(values) == 5
                clause = "early" if values[2] == "e-ko-si" else (
                    "late" if values[-1] == "e-ko-si" else "e-ke-si")
                if clause == "e-ke-si":
                    assert values[2] == "e-ke-si"
                desc = "-"
            else:
                assert values[-2:] == ["to-so-de", "pe-mo"]
                values = values[:-2]
                label = values[0]
                if "ko-to-na" in values:
                    kind, clause = "header", "seed"
                    desc = ",".join(values[1:])
                else:
                    assert values[-1] == "e-ke"
                    kind = "detail"
                    clause = "interest" if values[-2] == "o-na-to" else "bare"
                    desc = ",".join(values[1:-2] if clause == "interest" else values[1:-1])
            # Tokens are counted from the start of the line, punctuation excluded.
            marked = flags([item for item in raw.split() if item != ","])
            lines.append("\t".join((key[2:], n, kind, label, desc, clause, *q, marked)))
    return ("\n".join(lines) + "\n").encode()


def validate(path):
    docs = source.read(path)
    assert extract_held(docs) == (HERE / "observed.tsv").read_bytes()
    entries = tsv("register.tsv")
    assert len(entries) == len(docs) == 17
    assert len({item["photo_sha256"] for item in entries}) == 17
    for item in entries:
        doc = docs[item["document"]]
        assert item["damos"] == doc["id"] and item["inventory"] in doc["inventory"]
        assert source.digest(doc) == item["text_sha256"]
        assert item["split"] in source.SPLIT and item["document"] in source.SPLIT[item["split"]]
    # Check the source fields of every forecast, including supplied text.
    for row in forecasts():
        if row["kind"] == "group":
            continue
        key = "Eo" + row["source"]
        lines = source.lines(docs[key])
        if row["line"] == "only":
            (line,) = lines
        elif row["line"] in ("3B+A", "B+A"):
            stem = row["line"].split("+")[0][:-1]
            a, b = (next(t for t in lines if t.startswith(f".{stem}{letter} ")) for letter in "AB")
            line = b
            if row["Y"] != "-":
                assert row["Y"] in plain(a).split()
        else:
            line = next(t for t in lines if t.startswith("." + row["line"] + " "))
        assert amount(line) == qty(row)
        words = plain(line).split()
        if row["party_quality"] != "inferred":
            assert row["party"] in words
        if row["kind"] == "detail":
            assert "e-ke-qe" in words and "o-na-to" in words
            assert all(x in words for x in row["descriptor"].split(","))
            if row["line"] != "3B+A":
                assert row["Y"] in words


def load():
    forecast = forecasts()
    held = tsv("observed.tsv")
    assert [int(r["line"]) for r in held if r["en"] == "74"] == list(range(1, 25))
    assert [int(r["line"]) for r in held if r["en"] == "467"] == list(range(1, 6))
    return forecast, held
