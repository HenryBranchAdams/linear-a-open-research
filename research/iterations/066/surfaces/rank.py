"""All internal pair controls, exposed order and separately observed material fields."""
from collections import defaultdict
import json
import selection as q
import score


def fields():
    data = score.rows((q.HERE / "fields.tsv").read_text(encoding="utf-8"))
    result = {r["id"]: r for r in data}
    assert len(data) == len(result) == 28
    assert all(r["surface"] in {"L", "T", "-"} for r in data)
    assert all(None not in r and None not in r.values() for r in data)
    return result


def full_index():
    docs, meta, _ = q.source()
    signs = {}
    tokens = []
    for name, r in sorted(docs.items()):
        seq = r["words"]
        labels = r["transliteratedWords"]
        head, first = True, True
        for i, x in enumerate(seq):
            if x == "\n":
                head = True
                continue
            if q.basic(x):
                tokens.append((x, name, meta[name][0], r["support"], first, head))
                if len(seq) == len(labels) and labels[i] and "+" not in labels[i]:
                    alt = labels[i].split("-")
                    if len(alt) == len(x):
                        for a, b in zip(x, alt):
                            signs.setdefault(a, set()).add(b)
            if q.total_signs(x) or q.GAP in x or (x != q.DIV and x.strip()):
                first = head = False
    return tokens, {x: next(iter(v)) if len(v) == 1 else x for x, v in signs.items()}


def windows(tokens, flank):
    groups = defaultdict(list)
    for x, name, site, support, start, line in tokens:
        for j in range(flank, len(x) - flank - 1):
            groups[x[j:j+2]].append((x, j, name, site, support, start, line))
    return groups


def report(group):
    if not group:
        return {}
    return {"spellings": len(set(x[0] for x in group)), "records": len(set(x[2] for x in group)), "hits": len(group),
            "sites": len(set(x[3] for x in group if x[3])),
            "supports": len(set(x[4] for x in group if x[4])),
            "slot_34": sum(x[1] == 2 for x in group),
            "text_start": sum(x[5] for x in group), "row_start": sum(x[6] for x in group),
            "strict": sum(x[5] and x[1] == 2 and len(x[0]) >= 5 for x in group),
            "row_strict": sum(x[6] and x[1] == 2 and len(x[0]) >= 5 for x in group),
            "row_variants": len(set(x[0] for x in group if x[6] and x[1] == 2 and len(x[0]) >= 5))}


def rankings():
    tokens, labels = full_index()
    docs, _, _ = q.source()
    surface = [r for r in score.primary(score.read()) if r["surface"] != "-" and r["choice"] != "-"]
    forms = [r for r in score.primary(score.read()) if r["table"] != "-" and r["choice"] != "-"]
    cues = [q.TARGET, q.TARGET[::-1], q.TIS, q.RATE, q.OPEN[1:3], q.OPEN[3:5]]
    result, positions = {}, []

    def alias(pair):
        return "-".join(labels.get(x, x) for x in pair)

    def best(rows, key):
        peak = max(r[key] for r in rows)
        return {"best": peak, "ties": [r["pair"] for r in rows if r[key] == peak],
                "greater": sum(r[key] > next(t[key] for t in rows if t["glyph"] == q.TARGET) for r in rows)}

    def precision(group, panel, target):
        names = {x[2] for x in group}
        return sum((r["id"] in names) == (r[target] == "L") for r in panel)

    for flank in (0, 1, 2):
        groups = windows(tokens, flank)
        panel = []
        for pair, g in sorted(groups.items()):
            panel.append({"flank": flank, "glyph": pair, "pair": alias(pair), **report(g),
                          "surface_right": precision(g, surface, "surface"),
                          "form_right": precision(g, forms, "table")})
        positions.extend(panel)
        result[str(flank)] = {
            "pairs": len(groups), "positions": sum(map(len, groups.values())),
            "eligible_types": len({r[0] for r in tokens if len(r[0]) >= 2 * flank + 2}),
            "winners": {k: best(panel, k) for k in ("spellings", "sites", "supports", "row_variants",
                                                      "surface_right", "form_right")},
            "focal": {alias(c): report(groups.get(c)) for c in cues}}
    restricted = [r for r in tokens if r[0] != q.OPEN]
    for label, sample in [("all", tokens), ("omit_common_group", restricted),
                          ("omit_IO", [r for r in tokens if r[2] != "Iouktas"]),
                          ("omit_IO_AP_ZA", [r for r in tokens if r[2] != "Iouktas" and
                                             r[1] not in ("APZa1", "ZAZb3")])]:
        subset = {}
        for flank in (1, 2):
            groups = windows(sample, flank)
            ranks = [{"pair": alias(p), "glyph": p, **report(v)} for p, v in sorted(groups.items())]
            subset[str(flank)] = {"focal": report(groups[q.TARGET]), "spellings": best(ranks, "spellings"),
                                  "row_variants": best(ranks, "row_variants")}
        result[label] = subset
    names = sorted({x[2] for x in windows(tokens, 1)[q.TARGET]})
    assert len(names) == 13
    evidence = fields()
    anchors = [{"id": x[2], "group": alias(x[0]), "first": int(x[5]), "head": int(x[6]),
                "left": len(x[0][:x[1]]), "right": len(x[0][x[1]+2:]),
                "field": evidence[x[2]]["anchor"], "divider": evidence[x[2]]["after"]}
               for x in windows(tokens, 1)[q.TARGET]]
    by_support = []
    for kind in sorted({x["support"] for x in docs.values()}):
        links = [q.flags([w for w in r["words"] if q.exact(w)]) for r in docs.values() if r["support"] == kind]
        by_support.append({"support": kind, "records": len(links),
                           **{k: sum(r[k] for r in links) for k in links[0]},
                           "only_I": sum(r["I"] and not r["S"] for r in links),
                           "only_S": sum(r["S"] and not r["I"] for r in links),
                           "neither": sum(not r["I"] and not r["S"] for r in links)})
    result["types"] = len(set(r[0] for r in tokens))
    result["visible_only"] = {k: [r["id"] for r in score.read() if r["surface"] != "-" and
                                   r["choice"] != "-" and k in r["features"] and r["features"][k]]
                              for k in ("IS", "S", "RA_TE", "I", "opening")}
    # Explicitly count opportunities outside the pair on admitted documents.
    result["marked_signs"] = {
        x: [k for k, r in sorted(docs.items()) if any(not q.exact(w) and p in w for w in r["words"])]
        for x, p in (("IS", q.TARGET), ("TI_S", q.TIS), ("S", q.S))}
    return {"ranks.json": json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2) + "\n",
            "positions.tsv": score.tsv(positions), "anchors.tsv": score.tsv(anchors),
            "supports.tsv": score.tsv(by_support)}


def revised():
    f = fields()
    panel = score.read()
    base = score.primary(panel)
    combined = [dict(r, surface=f.get(r["id"], {}).get("surface", r["surface"])) for r in base]
    clay = [dict(r, surface=f[r["id"]]["surface"]) for r in panel if r["id"] in {"TYZb4", "ZAZb3", "ZAZb34"}]
    uncertain = [dict(r, surface="L") if r["id"] == "ZAZb34" else r for r in clay]
    out = {}
    for label, group in [("stone_field", combined), ("clay_extension", clay),
                         ("clay_exterior", uncertain), ("combined", combined + clay)]:
        trials = score.score(group, "surface")
        out[label] = {k: trials[k] for k in ("total", "called", "keyed", "both", "cross", "unkeyed_call")}
        out[label]["comparisons"] = {k: trials["comparisons"][k] for k in ("pair", "S", "length18", "break")}
    return {"field_scores.json": json.dumps(out, sort_keys=True, ensure_ascii=False, indent=2) + "\n"}


if __name__ == "__main__":
    for file, text in (rankings() | revised()).items():
        (q.HERE / file).write_text(text, encoding="utf-8")
