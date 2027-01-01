"""Retrospective leverage and stricter holdouts on the locked Fr predictions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from grade import HERE, RULES, data, write
from forecast import call, classify


def sensitivity():
    meta = json.loads((HERE / "opaque.json").read_text())
    docs = [r for r in data() if r["run"] == "base"]
    by_words = {classify(r)[0]: r for r in meta.values() if not classify(r)[1]}
    assert len(docs) == len(by_words) == 11
    for r in docs:
        r["word_mark"] = any(item["mark"] for item in by_words[r["ids"]]["stream"]
                             if item["type"] == "W")
        r["handq"] = by_words[r["ids"]]["handq"]
    cases = []
    for run in ("base", "hide_head", "word_clean", "hand_label", "hand_word_clean", "drop_minor"):
        for key in docs:
            if not key["core"]:
                continue
            target = key["ids"]
            slot, = key["core"]
            name = target[slot - 1]
            def admissible(r):
                if "word_clean" in run:
                    return not r["word_mark"]
                if run == "drop_minor":
                    return not r["handq"] and not r["word_mark"]
                return True
            if not admissible(key):
                continue
            frames = set()
            for r in docs:
                if r["ids"] == target or not admissible(r):
                    continue
                if run == "hide_head" and name in r["ids"]:
                    continue
                if run.startswith("hand") and r["hand"] == key["hand"]:
                    continue
                frames.add(r["ids"])
            for rule, pick in zip(RULES, call(target, frames), strict=True):
                pos = target.index(pick) + 1 if pick != "-" else 0
                if run == "base":
                    assert pos == key[rule]
                cases.append([run, key["fr"], len(frames), key["words"][slot - 1], rule,
                              key["words"][pos - 1] if pos else "-", int(pos == slot)])
    groups = defaultdict(list)
    for run, fr, n, head, rule, pred, hit in cases:
        groups[run, rule].append((fr, head, pred, hit))
    result = []
    for (run, rule), grouped in groups.items():
        counts = Counter(head for _, head, _, _ in grouped)
        correct = sum(hit for _, _, _, hit in grouped)
        abstain = sum(pred == "-" for _, _, pred, _ in grouped)
        weighted = sum(F(hit, counts[head]) for _, head, _, hit in grouped)
        called = sum(F(pred != "-", counts[head]) for _, head, pred, _ in grouped)
        result.append([run, rule, len(grouped), correct, len(grouped)-correct-abstain, abstain,
                       len(counts), str(weighted), str(called)])
    return {
        "sensitivity.tsv": write(["branch", "rule", "records", "hit", "miss", "skip", "heads",
                                  "head_hit", "head_called"], result),
        "leverage.tsv": write(["branch", "fr", "training", "key", "rule", "prediction", "hit"], cases),
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for name, content in sensitivity().items():
        (HERE / name).write_text(content)
