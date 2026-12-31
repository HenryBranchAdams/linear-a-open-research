"""C062. Frozen blind procedure for two disjoint DĀMOS slices. Never reads an answer key."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from statistics import median
import json
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Opaque designations chosen on development. No textual key, hand, place or x feature.
CHARGE = ("I1873855", "I3198310", "I5290531", "I3926504", "I5163673", "I7404354")
BASE = CHARGE[-1]
PAY, LEFT, EXCEPT, SECOND = "W4241454", "W9999444", "W6442359", "W7482208"
PY_ROLES = {
    PAY: "settlement", LEFT: "residual", EXCEPT: "exemption", SECOND: "prior_balance",
    "W3458909": "affected_group", "W4759305": "qualifier",
    "W1540491": "qualifier", "W4224466": "qualifier",
}
HEAD, PART, OUTPUT = "I55b2ce25", "I87049f07", "Ia7fa65ea"
SMALL = "Ude8f2411"
SHORT, A, B = "Wefab4730", "W4ae36796", "W6ddf4f9e"
KN_ROLES = {SHORT: "shortfall", A: "subtype", B: "subtype"}


def raw(family, held=False):
    folder = HERE / ("flocks" if family == "KN" else "benchmark")
    file = folder / (("test" if family == "KN" else "holdout") + ".json" if held else "development.json")
    record = folder / ("FREEZE.md" if family == "KN" else "COMMITMENTS.sha256")
    blob = file.read_bytes()
    digest = hashlib.sha256(blob).hexdigest()
    assert any(digest in ln and file.name in ln for ln in record.read_text().splitlines())
    documents = json.loads(blob)["documents"]
    assert len({d["id"] for d in documents}) == len(documents)
    assert len(documents) == ({"KN":194, "PY":10} if held else {"KN":389, "PY":21})[family]
    return documents


def clean(d):
    """Retain original array indices and physical line designations, including blanks."""
    return [[dict(t=t["t"], v=t["v"], flags=t["flags"], pos=[l["line"], i], row=j)
             for i,t in enumerate(l["tokens"]) if "erased" not in t["flags"]]
            for j,l in enumerate(d["lines"])]


def flat(lines):
    return [t for line in lines for t in line]


def ptr(t):
    return {k:t[k] for k in ("row","pos","v","flags")}


def call(t, role, **extra):
    return dict(ptr(t), role=role, **extra)


def clear(*ts):
    return all(not t["flags"] and t["t"] not in {"gap","trace"} for t in ts)


def pick(d, kind):
    return [t for t in flat(clean(d)) if t["t"] == kind]


def rounded(r):
    z = r + Q(1,2)
    return z.numerator // z.denominator


def py_vector(d):
    """Last item, optional one unit, and numeral. Exactly one entry per item."""
    line = clean(d)
    if not line:
        return {}
    row = line[0]
    out = {}
    for i,t in enumerate(row):
        if t["v"] not in CHARGE:
            continue
        if t["v"] in out:
            return {}
        j = i+1
        u = None
        if j < len(row) and row[j]["t"] == "unit":
            u = row[j]["v"]
            j += 1
        if j < len(row) and row[j]["t"] == "number":
            out[t["v"]] = dict(unit=u, number=ptr(row[j]), strict=clear(*row[i:j+1]))
    return out if len(out) >= 3 else {}


def slopes(documents):
    result = {}
    for item in CHARGE[:-1]:
        z = [Q(r[item]["number"]["v"],r[BASE]["number"]["v"]) for r in map(py_vector,documents)
             if item in r and BASE in r and r[item]["strict"] and r[BASE]["strict"]]
        assert z
        result[item] = str(median(z))
    return result


def complements(rows, gross):
    """A residual is attached to the nearest preceding amount on the same line."""
    pairs = []
    for line in rows[1:]:
        for m, term in enumerate(line):
            if term["v"] != LEFT:
                continue
            prev = [i for i in range(m) if line[i]["t"] == "number"]
            if not prev:
                continue
            p = prev[-1]
            tag = [i for i in range(p) if line[i]["t"] == "item"]
            if not tag:
                continue
            h = tag[-1]
            item = line[h]["v"]
            if item not in gross or any(t["t"]=="word" for t in line[h+1:m]):
                continue
            j = m+1
            while j < len(line) and line[j]["t"] in {"item","unit","divider"}:
                j += 1
            if j == len(line) or line[j]["t"] != "number":
                continue
            if any(t["t"]=="item" and t["v"]!=item for t in line[m+1:j]):
                continue
            ref = gross[item]
            gross_value = ref["number"]["v"]
            unit = ref["unit"]
            payment = [t["v"] for t in line[h:p] if t["t"]=="unit"]
            remainder = [t["v"] for t in line[m:j] if t["t"]=="unit"]
            explicit = payment == remainder == ([unit] if unit else [])
            compatible = all(v == unit for v in payment+remainder)
            if not compatible:
                continue
            pairs.append(dict(item=item, gross=ref["number"], prior=ptr(line[p]), target=ptr(line[j]),
                              forecast=gross_value-line[p]["v"], settlement_label=any(
                                  t["v"]==PAY for t in line[:h]), explicit_unit=explicit,
                              strict=explicit and ref["strict"] and clear(*line[h:j+1])))
    return pairs


def pylos(d, rates):
    rows = clean(d)
    terms = flat(rows)
    items = {t["v"] for t in terms if t["v"] in CHARGE}
    calls = [call(t,PY_ROLES[t["v"]]) for t in terms if t["v"] in PY_ROLES]
    vector = py_vector(d)
    if vector:
        prefix = []
        for t in rows[0]:
            if t["t"]=="item":
                break
            if t["t"]=="word":
                prefix.append(t)
        if len(prefix)==1 and prefix[0]["v"] not in PY_ROLES:
            calls.append(call(prefix[0],"assessed_locality"))
    schedule = []
    if BASE in vector:
        base = vector[BASE]
        for item in CHARGE[:-1]:
            if item not in vector:
                continue
            v = vector[item]
            estimate = rounded(Q(rates[item])*base["number"]["v"])
            delta = v["number"]["v"]-estimate
            schedule.append(dict(item=item, target=v["number"], forecast=estimate,
                                 draft_change=delta, strict=base["strict"] and v["strict"]))
    # The apparatus test uses only unqualified amounts. Negative = a reduction.
    dif = [abs(row["draft_change"]) for row in schedule if row["strict"] and row["draft_change"]]
    for row in schedule:
        row["nominate"] = bool(dif) and row["strict"] and abs(row["draft_change"]) == max(dif)
    coupled = None
    x,y = CHARGE[:2]
    if x in vector and y in vector:
        coupled = dict(prior=vector[x]["number"], target=vector[y]["number"],
                       strict=vector[x]["strict"] and vector[y]["strict"])
    return dict(family="assessment" if len(items)>=2 else "control",
                supported=len(items)>=2 or any(t["v"] in {PAY,LEFT,EXCEPT,SECOND} for t in terms),
                calls=calls, pairs=complements(rows,vector), coupled=coupled, schedule=schedule)


def parse_counts(lines):
    """Line-local pairs, excluding assignments across another item, word, gap or line."""
    pairs = []
    for line in lines:
        for i,t in enumerate(line):
            if t["t"]!="item":
                continue
            j = i + 1
            if j == len(line) or line[j]["t"]!="number":
                continue
            extra = 0
            if j+2 < len(line) and line[j+1]["v"]==SMALL and line[j+2]["t"]=="number":
                extra = line[j+2]["v"]
            prior = next((p for p in reversed(line[:i]) if p["t"]!="divider"), None)
            word = prior if prior and prior["t"]=="word" else None
            pairs.append(dict(item=t["v"], number=ptr(line[j]), small=extra,
                              word=ptr(word) if word else None,
                              strict=clear(*line[i:j+1+(2 if extra else 0)])))
    return pairs


def people(rows, freq):
    roles = []
    for line in rows:
        if not line:
            continue
        label = line[0]["pos"][0]
        if label not in (".A",".B",".b",""):
            continue
        words = []
        for t in line:
            if t["t"]=="item" or t["v"] in KN_ROLES:
                break
            if t["t"]=="word":
                words.append(t)
        if label==".A":
            if len(words)==1:
                roles.append(call(words[0],"supervisor"))
        elif len(words)==2:
            u,v = words
            a,b = freq[u["v"]],freq[v["v"]]
            rec = ["person","locality"] if a<b else ["locality","person"] if a>b else [None,None]
            roles.extend([call(u,"person",reuse=rec[0]),call(v,"locality",reuse=rec[1])])
    return roles


def value(pair):
    return Q(pair["number"]["v"]) + Q(pair["small"],3)


def knossos(d, freq, baseline):
    rows = clean(d)
    terms = flat(rows)
    signs = {t["v"] for t in terms}
    family = ("output" if OUTPUT in signs or SMALL in signs else
              "count" if signs & {HEAD,PART} else "control")
    calls = [call(t,KN_ROLES[t["v"]]) for t in terms if t["v"] in KN_ROLES]
    if family != "control":
        calls += people(rows, freq)
    pairs = parse_counts(rows)
    marked = []
    for i,p in enumerate(pairs):
        if not p["word"] or p["item"] not in (HEAD, PART, OUTPUT):
            continue
        if p["item"] not in [q["item"] for q in pairs[:i]]:
            continue
        # Hide that word; do not select it by identity.
        w = p["word"]
        old = any(q["word"] and q["word"]["v"] in (A,B) for q in pairs[:i])
        forecast = SHORT if p["item"]==OUTPUT or old else A if value(p)<=3 else SHORT
        marked.append(dict(item=p["item"],target=w, forecast=forecast,
                           strict=p["strict"] and not w["flags"] and all(q["strict"] for q in pairs[:i])))
    reading = None
    strict = (all(p["strict"] for p in pairs)
              and len(pairs)==sum(t["t"]=="item" for t in terms)
              and len(pairs)+sum(bool(p["small"]) for p in pairs)==sum(t["t"]=="number" for t in terms))
    if family=="count" and pairs and all(p["item"] in {HEAD,PART} and not p["small"] for p in pairs):
        # Predict the last count with all earlier counts visible. No use of its value.
        subtotal = sum(p["number"]["v"] for p in pairs[:-1])
        reading = dict(prior=subtotal, target=pairs[-1]["number"],
                       single=len(pairs)==1, repeated=pairs[-1]["item"] in [p["item"] for p in pairs[:-1]],
                       strict=strict, forecast=100-subtotal%100,
                       by50=50-subtotal%50, by10=10-subtotal%10, baseline=baseline)
    if (family=="output" and len(pairs)>=3 and pairs[-1]["item"]==OUTPUT
          and sum(p["item"]==OUTPUT for p in pairs)==2 and any(p["item"]==HEAD for p in pairs)
          and all(p["item"] in {HEAD,OUTPUT} for p in pairs)):
        head = sum(value(p) for p in pairs if p["item"]==HEAD)
        first = next(value(p) for p in pairs if p["item"]==OUTPUT)
        # The last output's entire magnitude including subunits is concealed.
        est = head/4-first
        reading = dict(head=str(head), prior=str(first), target=str(value(pairs[-1])),
                       forecast=str(est), down=str(Q((3*est)//1,3)),
                       copy=str(first), strict=strict)
    return dict(family=family, calls=calls, markers=marked, pairs=pairs, reading=reading)


def fit():
    py = raw("PY")
    kn = raw("KN")
    freq = Counter(w for d in kn for w in {t["v"] for t in pick(d,"word")})
    eligible = [pairs[-1]["number"]["v"] for d in kn if len(pairs:=parse_counts(clean(d)))>=2
                and all(p["item"] in {HEAD,PART} and p["strict"] for p in pairs)]
    return slopes(py),freq,rounded(Q(median(eligible)))


def generate(held=False):
    rates,freq,baseline = fit()
    k, p = raw("KN",held),raw("PY",held)
    if held:
        for site,ds in [("KN",k),("PY",p)]:
            assert not {d["id"] for d in ds} & {d["id"] for d in raw(site)}
    return dict(attribution="Masked DĀMOS derivatives, F. Aurora, University of Oslo. CC BY-NC-SA 4.0. "
                "Frequencies, quantitative comparisons and role predictions added.",
                rates=rates,baseline=baseline,KN={d["id"]:knossos(d,freq,baseline) for d in k},
                PY={d["id"]:pylos(d,rates) for d in p})


def run(held, save):
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    result = generate(held)
    path = HERE / ("predictions.json" if held else "training.json")
    data = json.dumps(result,ensure_ascii=False,separators=(",",":"))+"\n"
    if save:
        path.write_text(data)
    else:
        assert path.read_text()==data
    print("Held out" if held else "Development", result["rates"], "count median",result["baseline"])
    for site in ("KN","PY"):
        print(site,len(result[site]),Counter(d["family"] for d in result[site].values()))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--held", action="store_true")
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    run(args.held, args.save)
