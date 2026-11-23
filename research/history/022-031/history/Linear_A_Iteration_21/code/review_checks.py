#!/usr/bin/env python3
"""Independent scan audit; no source readings or numeral values are invented.

Run after run_analysis.py. This verifies output reproducibility, arithmetical
invariants, and exclusions that prevent truncated quantities from passing as
complete. It does not test decipherment or the source editor's readings.
"""
import hashlib
import importlib.util
import json
import re
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("iteration21_analysis", ROOT / "code/run_analysis.py")
analysis = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analysis)


def is_tail_risk(token):
    """Retained source fraction signs/damage are not a zero-valued tail."""
    return any(0x10740 <= ord(z) <= 0x1076B for z in token)


def scan_results(corpus):
    pairs, hits = [], []
    lexical_pairs, lexical_hits = [], []
    rows_by_document = {}
    for doc in sorted(corpus):
        if corpus[doc].get("support") != "Tablet":
            continue
        rows = analysis.rows_for(doc, corpus[doc])
        rows_by_document[doc] = rows
        p, h = analysis.ordered_matches(rows)
        pairs.extend(p)
        hits.extend(h)
        p, h = analysis.ordered_matches(rows, True)
        lexical_pairs.extend(p)
        lexical_hits.extend(h)
    return rows_by_document, pairs, hits, lexical_pairs, lexical_hits


def main():
    corpus_path = ROOT / "data/discovery_snapshot.json"
    corpus = json.loads(corpus_path.read_text())
    saved = json.loads((ROOT / "results/results.json").read_text())
    checks = []

    def check(name, condition):
        checks.append({"check": name, "passed": bool(condition)})

    check("corpus hash equals recorded hash", saved["corpus_sha256"] == hashlib.sha256(corpus_path.read_bytes()).hexdigest())
    rows, pairs, hits, lexical_pairs, lexical_hits = scan_results(corpus)
    check("tablet record count", len(rows) == saved["scope"]["tablet_records"])
    check("numeric row count", sum(map(len, rows.values())) == saved["scope"]["numeric_rows"])
    check("all repeated pairs reproduce", pairs == saved["all_label_repeated_pairs"])
    check("lexical pairs reproduce", lexical_pairs == saved["lexical_repeated_pairs"])
    check("lexical candidate arithmetic reproduces", lexical_hits == saved["lexical_difference_hits"])
    complete = [h for h in hits if h.get("complete_editorial_quantities", True)]
    partial = [h for h in hits if not h.get("complete_editorial_quantities", True)]
    check("complete all-label candidates reproduce", complete == saved["all_label_difference_hits"])
    check("partial quantity candidates reproduce", partial == saved.get("partial_quantity_coincidences", []))
    check("target candidates require complete editorial quantities", saved["target_term_hits"] == [h for h in complete if h["TERM"] in analysis.TERMS])
    check("all reported arithmetic identities use exact rationals", all(Fraction(h["A"]) == Fraction(h["B"]) + Fraction(h["C"]) for h in hits))
    check("all candidate triples retain reading order", all(h["first_index"] < h["second_index"] < h["third_index"] for h in hits))
    check("no source-clean lexical difference candidate", not any(not h["flags"] for h in lexical_hits))

    # These are observed tails in the supplied corpus, not theoretical inputs.
    tail_risks = []
    for doc, document_rows in rows.items():
        tokens = corpus[doc]["transliteratedWords"]
        for row in document_rows:
            j = row["token_index"] + 1
            while j < len(tokens) and tokens[j] in {"\\n", "\n", "𐄁"}:
                j += 1
            while j < len(tokens) and analysis.quantity_token(tokens[j]) is not None:
                j += 1
            if j < len(tokens) and is_tail_risk(tokens[j]):
                tail_risks.append({"document": doc, "label": row["label"], "parsed_amount": row["quantity"], "tail": tokens[j], "complete_editorial_quantity": row.get("complete_editorial_quantity", True), "flags": row["flags"]})
    check("unparsed fraction/damage tails are incomplete", all(not r["complete_editorial_quantity"] for r in tail_risks))

    # The exact suffix .3 cannot be silently treated as zero; erased numeral
    # policy is a separate editorial decision, not a new integer summand.
    hta = rows["HT123+124a"]
    check("HT123+124a first KI-RO amount with .3 is incomplete", not next(r for r in hta if r["label"] == "KI-RO")["complete_editorial_quantity"])
    check("HT123+124a star308 truncated coincidence stays outside complete candidates", not any(h["document"] == "HT123+124a" and h["label"] == "*308" for h in complete))

    h104 = rows["HT104"]
    first_three = [r for r in h104 if r["label"] != "KU-RO"]
    total = next(r for r in h104 if r["label"] == "KU-RO")
    check("HT104 normalized quantities independently close", sum(Fraction(r["quantity"]) for r in first_three) == Fraction(total["quantity"]) == 95)
    check("HT103 normalized all-row sum is 27, not heading 40", sum(Fraction(r["quantity"]) for r in rows["HT103"] if r["label"] != "NI") == 27)
    for doc in ["HT88", "HT94b", "HT117a"]:
        tokens = corpus[doc]["transliteratedWords"]
        start = tokens.index("KI-RO")
        end = tokens.index("KU-RO", start)
        entries = [r for r in rows[doc] if start < r["token_index"] < end]
        subtotal = next(r for r in rows[doc] if r["token_index"] == end)
        check(doc + " KI-RO-delimited unit list closes independently", all(Fraction(r["quantity"]) == 1 for r in entries) and sum(Fraction(r["quantity"]) for r in entries) == Fraction(subtotal["quantity"]))

    # Optional broader label discovery: initial unknown syllabic signs can be
    # retained as ordinals. Ligatures/commodity abbreviations are still excluded.
    expanded_pairs, expanded_hits = [], []
    for doc, doc_rows in rows.items():
        expanded = [dict(r, lexical_label=bool(re.fullmatch(r"(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?)(?:-(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?))+", r["label"]))) for r in doc_rows]
        p, h = analysis.ordered_matches(expanded, True)
        expanded_pairs.extend(p)
        expanded_hits.extend(h)
    baseline_pair_ids = {(p["document"], p["label"], p["first_index"], p["second_index"]) for p in lexical_pairs}
    additional_pairs = [p for p in expanded_pairs if (p["document"], p["label"], p["first_index"], p["second_index"]) not in baseline_pair_ids]
    output = {
        "iteration": 21,
        "passed": all(c["passed"] for c in checks),
        "checks": checks,
        "summary": {
            "lexical_repeated_pairs": len(lexical_pairs),
            "lexical_difference_candidates": len(lexical_hits),
            "source_clean_lexical_candidates": sum(not h["flags"] for h in lexical_hits),
            "complete_all_label_candidates": len(complete),
            "partial_quantity_coincidences": len(partial),
            "tail_risk_rows": len(tail_risks),
        },
        "unparsed_fraction_or_damage_tails": tail_risks,
        "expanded_initial_ordinal_label_pairs": additional_pairs,
        "expanded_initial_ordinal_difference_candidates": expanded_hits,
        "interpretive_limit": "Passing checks do not establish a common referent, units, action, participant roles, or a translation. Source-clean means no detected token flag, not an edition audit.",
    }
    (ROOT / "results/review_checks.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"passed": output["passed"], "checks": checks, "summary": output["summary"]}, ensure_ascii=False, indent=2))
    return 0 if output["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
