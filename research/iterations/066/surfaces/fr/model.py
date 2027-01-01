"""Post-key role ambiguity and recurrence pressure in the Pylos oil frame."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

from grade import HERE, data, write

sys.path.insert(0, str(HERE.parents[2] / "063/physical/copy"))
from formal import Archive, both, either, finite  # noqa: E402


def frame_list():
    return [r for r in data() if r["run"] == "base"]


def placements(records):
    return {r["fr"]: r["words"] for r in records}


def enumerate_pointers(rows, required):
    """Exact cover with repeated word identity, traversed by whole frame."""
    seen = {}
    current = []

    def generate(i):
        if i == len(rows):
            yield tuple(current)
            return
        k, words = rows[i]
        for j in range(int(k in required), len(words)+1):
            local = {w: j == s for s, w in enumerate(words, 1)}
            if all(seen.get(w, flag) == flag for w, flag in local.items()):
                additions = set(words) - seen.keys()
                seen.update(local)
                current.append(j)
                yield from generate(i+1)
                current.pop()
                for w in additions:
                    del seen[w]
    return generate(0)


def chosen(rows, xs):
    return {words[j-1] for (_, words), j in zip(rows, xs, strict=True) if j}


def encode(rows, required):
    occur = defaultdict(list)
    domains = {}
    for k, words in rows:
        domains["range_"+str(k)] = finite("p"+str(k), range(int(k in required), len(words)+1))
        for j, w in enumerate(words, 1):
            occur[w].append(f"(= p{k} {j})")
    terms = domains.copy()
    for i, conditions in enumerate(occur.values(), 1):
        if len(conditions) > 1:
            terms[f"same_{i}"] = both(f"(= {conditions[0]} {x})" for x in conditions[1:])
    cost = "(+ "+" ".join(f"(ite {test[0]} 1 0)" for test in occur.values())+")"
    return terms, cost, occur


def score(rows, eligible, cases):
    gold = [eligible.get(k, 0) for k, _ in rows]
    hist = Counter(sum(a == b for a, b in zip(xs, gold, strict=True) if b) for xs in cases)
    return {str(k): hist[k] for k in sorted(hist)}


def setup():
    records = frame_list()
    rows = list(placements(records).items())
    gold = {r["fr"]: next(iter(r["core"])) for r in records if r["core"]}
    return rows, gold


def explored():
    rows, gold = setup()
    full = {k for k, words in rows}
    for scope, required in (("every", full), ("keyed", set(gold)), ("optional", set())):
        cases = list(enumerate_pointers(rows, required))
        tags = []
        for xs in cases:
            labels = chosen(rows, xs)
            tags.append((len(labels), ("pa-ko-we" in labels), ("po-se-da-o-ne" in labels)))
        for extra, condition in (
             ("free", lambda p,c: True),
             ("product", lambda p,c: not p),
             ("correction", lambda p,c: c),
             ("both", lambda p,c: not p and c)):
            selected = [i for i, (_, p, c) in enumerate(tags) if condition(p, c)]
            best = min(tags[i][0] for i in selected)
            opt = [cases[i] for i in selected if tags[i][0] == best]
            yield scope, required, extra, [cases[i] for i in selected], best, opt


def forced(rows, cases):
    return set.intersection(*(chosen(rows, xs) for xs in cases))


def slots(xs):
    return ",".join(str(j) for j in xs)


def audit_scope(a, label, rows, required, extra, cases, best, opt, claims):
    stmt, cost, occur = encode(rows, required)
    names = ["p"+str(k) for k, _ in rows]
    if extra in ("product", "both"):
        stmt["product"] = "(not "+occur["pa-ko-we"][0]+")"
    if extra in ("correction", "both"):
        stmt["correction"] = occur["po-se-da-o-ne"][0]
    a.check(label+"_base", names, stmt, cases)
    theory = stmt | {"limit": f"(<= {cost} {best})"}
    a.check(label+"_opt", names, theory, opt)
    a.check(label+"_better", names, stmt | {"lower": f"(< {cost} {best})"}, [])
    for word in claims:
        if word not in occur:
            continue
        for y in (True, False):
            term = occur[word][0]
            if not y:
                term = "(not "+term+")"
            expected = [x for x in opt if (word in chosen(rows, x)) == y]
            a.check(label+"_"+word.replace("-", "")+("_yes" if y else "_no"),
                    names, theory | {"claim": term}, expected)
    # A disjunction of exact blockers is insufficient. Require the negation
    # of *every* enumerated complete survivor in a single exhaustion test.
    if label in ("every_free", "keyed_free", "optional_free"):
        blockers = []
        for row in opt:
            same = both(f"(= {n} {j})" for n, j in zip(names, row, strict=True))
            blockers.append(f"(not {same})")
        a.check(label+"_complete", names, theory | {"block_all": both(blockers)}, [])
    if label == "every_free":
        allowed = [x for x in cases if len(chosen(rows, x)) == best+1 and
                   "po-ti-ni-ja" not in chosen(rows, x)]
        prem = {"relax": f"(= {cost} {best+1})", "omit_name": "(not "+occur["po-ti-ni-ja"][0]+")"}
        a.check("one_extra_without_name", names, stmt | prem, allowed)
        # Explicit counterpair preserving every observed frame.
        for word in ("pa-ko-we", "po-se-da-o-ne"):
            for y in (True, False):
                tests = occur[word][0] if y else "(not "+occur[word][0]+")"
                subset = [x for x in cases if (word in chosen(rows, x)) == y]
                a.check("unranked_"+word.replace("-", "")+("_yes" if y else "_no"),
                        names, stmt | {"claim": tests}, subset)


def changed(rows, opt):
    """Partition entire optima by independent positive/negative observation of a role."""
    names = sorted({w for _, phrase in rows for w in phrase})
    for word in names:
        yes = sum(word in chosen(rows, x) for x in opt)
        no = len(opt)-yes
        examples = [str(k) for k, phrase in rows if word in phrase]
        yield [word, ",".join(examples), yes, no, min(yes, no)]


def run():
    a = Archive()
    rows, gold = setup()
    models, decisions, rank = [], [], []
    for scope, required, extra, cases, best, opt in explored():
        tag = scope+"_"+extra
        claims = ("po-ti-ni-ja", "pa-ko-we", "po-se-da-o-ne") if extra == "free" else ()
        # Combined anchors are logically redundant in these frames. Retain
        # all enumeration results, verifying separate anchor effects in Z3.
        if extra != "both" and not (scope == "optional" and extra == "product"):
            audit_scope(a, tag, rows, required, extra, cases, best, opt, claims)
        if tag == "every_free":
            rank = sorted(changed(rows, opt), key=lambda r: (-r[-1], r[0]))
        forces = forced(rows, opt)
        decisions.append([scope, extra, len(cases), best, len(opt), " ".join(sorted(forces)) or "-",
                         json.dumps(score(rows, gold, opt), separators=(",", ":"))])
        for xs in opt:
            models.append([scope, extra, *xs, " ".join(sorted(chosen(rows, xs))) or "-"])
    remove = []
    # The deletion check is an influence diagnostic, never a prospective
    # test. Include two co-repeating names as paired dependencies.
    drops = [(k,) for k, _ in rows] + [(1219,1224),(1225,1236),(1221,1232)]
    for lost in drops:
        remain = [row for row in rows if row[0] not in lost]
        required = {k for k, _ in remain}
        cases = list(enumerate_pointers(remain, required))
        freq = {x:len(chosen(remain, x)) for x in cases}
        best = min(freq.values())
        opt = [x for x in cases if freq[x] == best]
        force = forced(remain, opt)
        label = "_".join(map(str, lost))
        remove.append([label, len(cases), best, len(opt), " ".join(sorted(force)) or "-",
                       slots(opt[0]), slots(opt[-1])])
        if lost in ((1206,), (1219,), (1221,), (1225,), (1226,)):
            audit_scope(a, "without_"+label, remain, required, "free", cases, best, opt,
                        ("po-ti-ni-ja", "pa-ko-we"))
    audit, query = a.audit()
    return {
        "model_counts.tsv": write(["scope", "anchor", "all", "cost", "optima", "forced",
                                   "hist_core_hits"], decisions),
        "model_assignments.tsv": write(["scope", "anchor", *(k for k, _ in rows), "heads"], models),
        "model_deletions.tsv": write(["absent", "all", "cost", "optima", "forced", "first", "last"], remove),
        "observations.tsv": write(["head", "contexts", "yes", "no", "eliminate_min"], rank),
        "roles.smt2": query,
        "proofs.json": json.dumps(audit, indent=2, sort_keys=True)+"\n"
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name, text in run().items():
        (HERE / name).write_text(text)
