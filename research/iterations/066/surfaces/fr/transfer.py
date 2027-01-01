"""Retrospective reuse of the fixed rules on the two exposed Linear A vessels."""
import csv
from pathlib import Path
import sys

from forecast import HERE, RULES, call
from grade import write

sys.path.insert(0, str(HERE.parent))
import selection as q  # noqa: E402


def exposures():
    ledger = {r["id"] for r in csv.DictReader((HERE.parent / "fields.tsv").open(), delimiter="\t")}
    corpus, _, excluded = q.source()
    assert not ledger.intersection(excluded)
    fields = {k: tuple(corpus[k]["words"]) for k in sorted(ledger)}
    assert len(fields) == 28
    counted = {k for k, words in fields.items() if any(any(0x10107 <= ord(c) <= 0x10133
               for c in w) for w in words)}
    assert counted == {"SYZa2", "ZAZb3", "PSZa2"}
    assert all(q.GAP in w for w in fields["PSZa2"] if any(0x10107 <= ord(c) <= 0x10133 for c in w))
    assert fields["SYZa2"] == (q.OPEN, q.DIV, "𐘱𐘲𐙁𐘹𐙋", "𐄇", "\n", "𐘉𐘅𐘾𐘅𐘤𐙖", "\n", "𐘇𐘱")
    assert fields["ZAZb3"][:3] == ("𐙍", "𐄒𐄈", "\n")
    return fields


def options(fields):
    sy = fields["SYZa2"]
    a, b, d = (sy[0], sy[2][:-1]), sy[5][:-1], sy[7]
    assert b == "𐘉𐘅𐘾𐘅𐘤" and d == "𐘇𐘱"
    # 122? and 302? separate, together, or included as a syllable.
    yield "SYZa2", "both_syllabic", False, ()  # no commodity target
    yield "SYZa2", "both_logograms_whole", False, ()  # two slots
    yield "SYZa2", "a_only_no_count", False, a
    yield "SYZa2", "a_only_digit", True, a
    yield "SYZa2", "a_after_d_no_count", False, (d, *a)
    yield "SYZa2", "a_after_d_digit", True, (d, *a)
    yield "SYZa2", "a_after_b_d_no_count", False, (b+"𐘈", d, *a)
    yield "SYZa2", "b_only_no_count", False, (b,)
    yield "SYZa2", "b_after_d_no_count", False, (d, b)
    # This branch reads AB27 after 69. No divider between them is reported.
    yield "SYZa2", "b_after_a_no_count", False, (a[0], a[1]+"𐘙", b)
    yield "SYZa2", "b_after_d_a_no_count", False, (d, a[0], a[1]+"𐘙", b)
    za = fields["ZAZb3"]
    upper = tuple(za[3:6])
    lower = tuple(w for w in za[7:] if w != q.DIV)
    assert len(upper) == len(lower) == 3
    yield "ZAZb3", "straight", False, ()  # commodity before any candidate
    yield "ZAZb3", "upper_reverse", True, upper[::-1]
    yield "ZAZb3", "whole_reverse", True, (upper+lower)[::-1]
    yield "ZAZb3", "upper_move_label", True, upper
    yield "ZAZb3", "whole_move_label", True, upper+lower
    yield "ZAZb3", "lower_first_then_label", True, lower


def trialsets(fields, target, phrase):
    # Strict transfer has no other unambiguous complete quantified frame.
    yield "quantified", set()
    # Deliberately relaxed. These are groups within selected ritual and vessel
    # texts. Their final positions are NOT known commodity adjacencies.
    for sub in ("formula", "other_site", "complete"):
        frames = set()
        for k, words in fields.items():
            if k == target or (sub == "other_site" and k[:2] == target[:2]):
                continue
            if sub == "complete" and any(q.GAP in w for w in words):
                continue
            fixed = tuple(w for w in words if q.exact(w) and len(w) >= 2)
            if len(set(fixed)) >= 2 and fixed != phrase:
                frames.add(fixed)
        yield sub, frames


def result():
    fields = exposures()
    rows = []
    for k, branch, structure, words in options(fields):
        for training, frames in trialsets(fields, k, words):
            if len(set(words)) >= 2:
                picks = call(words, frames)
                if training != "quantified":
                    # No known commodity contact. Keep the simpler recurrence
                    # and flexible form. Suppress the modifier experiment.
                    picks = (*picks[:3], "-", picks[4])
            else:
                picks = ("-",)*5
            indexed = [words.index(p)+1 if p != "-" else "-" for p in picks]
            rows.append([k, branch, int(structure), training, len(frames),
                         " ".join(words) or "-", *indexed])
    return write(["object", "branch", "assumed_single_count", "training", "n", "ordered_groups",
                  *RULES], rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(result(), end="")
