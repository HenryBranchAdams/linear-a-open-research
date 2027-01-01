"""Vessel-only AB 67 and 67-26 tests. Reconstruction uses C047, never a sound chart."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from io import StringIO
from math import comb, factorial
from pathlib import Path
import sys
import unicodedata as u

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import selection as q  # noqa: E402

KI, KU, RU, QE, I = "𐘸𐙂𐘘𐘿𐘚"


def label(c):
    if c == q.GAP:
        return "?"
    n = u.name(c).split()[-1].lstrip("AB")
    return f"{int(n):02}" if n.isdigit() else n.replace("-", "/")


def code(w):
    return "-".join(map(label, w))


def object_id(k):
    if k in {"HTZb158a", "HTZb158b"}:
        return "HTZb158"
    if k == "LAZb1(bis)":
        return "LAZb1"
    return k


def data():
    d, _, _ = q.source()
    docs = {k: v["words"] for k,v in d.items() if not k.startswith(("KH","PH","ZA10","PE1"))
            and q.physical(k,v["support"])}
    assert len(docs) == 153 and d["THEZg16"]["words"] == [QE, I+KI+RU+QE]
    assert code(I+KI+RU+QE) == "28-67-26-78" and label(KU) == "81"
    return docs


def ledger(docs):
    with (HERE / "ki_objects.tsv").open() as f:
        keys = list(csv.DictReader(f,delimiter="\t"))
    groups = defaultdict(list)
    for k, words in sorted(docs.items()):
        for w in words:
            if KI in w:
                groups[object_id(k)].append(code(w))
    assert len(groups) == len(keys) == 14
    assert sum(map(len,groups.values())) == 15
    for row in keys:
        words = groups[row["id"]]
        assert row["groups"] == "/".join(words), row
        assert (row["eligible"] == "single") == (words == ["67"])
    n = Counter((r["eligible"],r["cup"]) for r in keys)
    assert n == {("single","yes"):2, ("multi","?"):2, ("multi","no"):10}
    independent = {r["family"] for r in keys if r["cup"] == "no"}
    assert len(independent) == 6
    assert len([r for r in keys if r["control"] == "new" and r["cup"] == "no"]) == 6
    with (HERE.parents[1] / "fields.tsv").open() as f:
        cups = {r["id"] for r in csv.DictReader(f,delimiter="\t")
                if r["id"] in docs and r["form"] == "cup"}
    assert cups == {"IOZa6"} and not any(KI in w for w in docs["IOZa6"])


def exact_endings(pairs, tests):
    """Rook-count distribution for hits under uniform redistribution of final signs.
    Each labelled cell assigns one ending to a two-sign carrier and matches at
    least one window on a distinct object. Count carriers, not matching windows.
    """
    edges = [{j for j, (_, donor) in enumerate(pairs)
              if any(k != other and w[0]+donor[1] == t for other,t in tests)}
             for k,w in pairs]
    observed = sum(i in row for i,row in enumerate(edges))
    edges = [sorted(row) for row in edges if row]
    poly = Counter({0: 1})
    for row in sorted(edges, key=len):
        new = poly.copy()
        for used, count in poly.items():
            for j in row:
                if not (used >> j & 1):
                    new[used | (1<<j)] += count
        poly = new
    # Each matching of m marked cells extends to (n-m)! permutations.
    # Summing (z-1)^m over all subsets of the hit cells yields z^hits.
    hist = Counter()
    n = len(pairs)
    for bits, ways in poly.items():
        m = bits.bit_count()
        for h in range(m+1):
            hist[h] += (-1)**(m-h)*comb(m,h)*ways*factorial(n-m)
    assert min(hist.values()) >= 0 and sum(hist.values()) == factorial(n)
    assert sum(h*z for h,z in hist.items()) == sum(len(row) for row in edges)*factorial(n-1)
    tail = lambda t: Fraction(sum(z for h,z in hist.items() if h>=t), factorial(n))
    return observed, tail(1), tail(observed)


def write(rows):
    dest = StringIO()
    writer = csv.writer(dest, delimiter="\t", lineterminator="\n")
    writer.writerows(rows)
    return dest.getvalue()


def experiment():
    docs = data()
    ledger(docs)
    full = [(object_id(k), w) for k in sorted(docs) for w in docs[k] if q.exact(w)]
    pairs = [(k,w) for k,w in full if len(w)==2]
    fours = [(k,w) for k,w in full if len(w)==4]
    assert (len(full),len(pairs),len(fours)) == (146,23,18)
    shell = [("shell67", I+KI+RU+QE), ("shell81", I+KU+RU+QE)]
    traces = [["object","group","test","start","end","candidate","direct","reversed","marked"]]
    counts = Counter()

    def test(k,w,tag,start,end):
        t = w[start:end]
        def found(needle):
            return ",".join(j for j,z in full if j!=k and z == needle) or "-"
        marked = [j for j,words in docs.items() if object_id(j) != k
                  for z in words if q.GAP in z and t in z]
        traces.append([k,code(w),tag,start+1,end,code(t),found(t),found(t[::-1]),",".join(marked) or "-"])
        counts[(tag,found(t) != "-")] += 1

    for k,w in full:
        if len(w)<3:
            continue
        for left,right in ((1,0),(0,1),(1,1)):
            if left and w[0]!=I or right and w[-1]!=QE or len(w)-left-right<2:
                continue
            test(k,w,"edges",left,len(w)-right)
    for k,w in fours:
        for i in range(3):
            test(k,w,"middle" if i==1 else "outside",i,i+2)
    for k,w in shell:
        for i in range(3):
            for end in range(i+2,5):
                test(k,w,"shell",i,end)
    assert counts == {("edges", False):7, ("middle",True):1, ("middle",False):17,
                      ("outside", True):1, ("outside",False):35, ("shell",True):1, ("shell",False):11}
    robust = [r for r in traces[1:] if r[6] != "-"]
    assert [(r[0],r[6]) for r in robust] == [
        ("IOZa16","IOZa12"), ("THEZb2","THEZb15"), ("shell67","MIZb1")]
    null = [["test","two_sign_records","slots","distinct_windows","observed_carriers",
             "chance_at_least_one","tail_at_observed"]]
    for tag, chosen, loc in (
          ("middle",fours,[1]), ("any",fours,[0,1,2]), ("KI_middle",shell[:1],[1]),
          ("KU_middle",shell[1:],[1]), ("both_middle",shell,[1]),
          ("both_any",shell,[0,1,2]), ("combined",fours+shell,[0,1,2])):
        windows = [(k,w[i:i+2]) for k,w in chosen for i in loc]
        for scope, words in (("raw",pairs), ("omit_lamp",[p for p in pairs if p[0]!="THEZb15"])):
            null.append([tag+"_"+scope,len(words),len(windows),len({t for k,t in windows}),
                         *exact_endings(words, windows)])
    # The two accidental comparators each fail an independent source check.
    # Remove the lamp two-sign token and join both splits of JA-SA-SA-RA-ME.
    for k,n in (("IOZa12",2),("IOZa16",2)):
        words=docs[k]
        assert words[n+1]=="\n"
        assert code(words[n]+words[n+2])=="57-31-31-60-13"
    new_pairs=[r for r in pairs if r[0] not in ("THEZb15","IOZa12")]
    new_fours=[r for r in fours if r[0]!="IOZa16"]
    for tag, chosen in (("source_controls",new_fours),("source_combined",new_fours+shell)):
        windows=[(k,w[i:i+2]) for k,w in chosen for i in range(3)]
        results=exact_endings(new_pairs,windows)
        assert results[0]==int(tag=="source_combined")
        null.append([tag,len(new_pairs),len(windows),len({t for k,t in windows}),*results])
    return {"ki_matches.tsv":write(traces), "ki_nulls.tsv":write(null)}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name,text in experiment().items():
        if sys.argv[1:] == ["--generate"]:
            (HERE / name).write_text(text)
        else:
            assert text == (HERE / name).read_text()
    print("AB 67: 15 records on 14 objects, 2 exposed isolated cups, "
          "one forward shell–base interior match. Edge transfer 0/7.")
