"""Only the opaque structural derivative is required by the predictors."""
import csv
import json
from collections import Counter
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
RULES = ("first", "near", "repeat", "omit", "flex")
RUNS = ("base", "nohand", "clean", "broad", "reverse")


def classify(record):
    stream = record["stream"]
    layout = "".join(i["type"] for i in stream)
    pre, _, post = layout.partition("C")
    phrase = tuple(i["word"] for i in stream[:len(pre)] if i["type"] == "W")
    defects = []
    if record["damage"]:
        defects.append("fragment")
    if "X" in layout:
        defects.append("ambiguous")
    if layout.count("C") != 1:
        defects.append("multiple" if "C" in layout else "missing")
    if "W" in post:
        defects.append("later")
    if set(pre).intersection("UNX"):
        defects.append("prior")
    if "N" not in post:
        defects.append("no_count")
    if len(set(phrase)) < 2:
        defects.append("short")
    return phrase, tuple(defects)


def training(meta, classes, k, run):
    target = classes[k][0]
    hand = meta[k]["hand"]
    frames = set()
    for other, (phrase, defects) in classes.items():
        if phrase == target or not phrase:
            continue
        if defects and not (run == "broad" and not set(defects) - {"short", "ambiguous", "no_count"}):
            continue
        if run == "nohand" and (meta[other]["handq"] or hand == meta[other]["hand"]):
            continue
        if run == "clean" and meta[other]["marked"]:
            continue
        frames.add(phrase[::-1] if run == "reverse" else phrase)
    return frames


def best(words, count, minimum=1):
    if not words:
        return "-"
    high = max(count[x] for x in words)
    winners = {x for x in words if count[x] == high}
    return winners.pop() if high >= minimum and len(winners) == 1 else "-"


def call(phrase, frames):
    if not phrase:
        return ("-",)*len(RULES)
    count = Counter(w for f in frames for w in set(f))
    ends = Counter(f[-1] for f in frames)
    initial = {f[0] for f in frames if len(f) > 1}
    terminal = {f[-1] for f in frames if len(f) > 1}
    flex = initial & terminal & set(phrase)
    # A single frame that begins and ends with w does not demonstrate
    # positional mobility across distinct examples.
    flex = {w for w in flex if sum(w in (f[0], f[-1]) for f in frames if len(f) > 1) > 1}
    omit = best(phrase, ends, minimum=2)
    return (phrase[0], phrase[-1], best(phrase, count), best(set(phrase)-{omit}, count),
            next(iter(flex)) if len(flex) == 1 else "-")


def predict(meta):
    classes = {k: classify(r) for k, r in meta.items()}
    for k, (words, defects) in classes.items():
        r = meta[k]
        status = "+".join(defects) if defects else "primary"
        for run in RUNS:
            frames = training(meta, classes, k, run)
            test = not defects
            if run == "nohand" and r["handq"]:
                test = False
            if run == "clean" and r["marked"]:
                test = False
            if run == "broad" and defects == ("ambiguous",):
                test = True
            phrase = words[::-1] if run == "reverse" else words
            values = call(phrase, frames) if test else ("-",)*len(RULES)
            yield [k, status, r["hand"], int(r["handq"]), int(r["marked"]), run,
                   len(frames), int(test), len(words), *values]


def forecast(meta):
    f = StringIO()
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "status", "hand", "handq", "mark", "run", "train", "test", "n", *RULES])
    w.writerows(predict(meta))
    return f.getvalue()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print(forecast(json.loads((HERE / "opaque.json").read_text())), end="")
