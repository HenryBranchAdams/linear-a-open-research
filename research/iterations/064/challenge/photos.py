"""Verify the exploratory KH 22 photographic projection test from numerical data."""
import argparse
import csv
import io
import json
import math
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "photo_measurements.json"
RESULT = HERE / "photo_scores.tsv"


def rms(values):
    return math.sqrt(statistics.mean(x*x for x in values))


def line_residual(values):
    """Remove mean and overall slope, using indices equally spaced in mm."""
    slope, intercept = statistics.linear_regression(range(len(values)), values)
    return [x-intercept-i*slope for i,x in enumerate(values)]


def assessment(ref, candidate):
    n = min(len(ref), len(candidate)) - 2
    x = ref[1:n+1]
    y = candidate[1:n+1]
    differences = [a-b for a,b in zip(x, y)]
    offset = statistics.mean(differences)
    safe = max(differences)
    excess = [safe-d for d in differences]
    first = differences[1:16]
    second = differences[19:33]
    s1, s2 = statistics.mean(first), statistics.mean(second)
    centered = [d-offset for d in differences]
    # The translation minimizing squared error has a common residual sum
    # of zero. The nonintersecting projection sees the minimum gap zero.
    assert math.isclose(sum(centered), 0, abs_tol=1e-9)
    assert min(excess) == 0
    assert math.isclose(rms(centered), statistics.pstdev(differences))
    assert math.isclose(rms(excess)**2, rms(centered)**2 + (safe-offset)**2)
    return dict(n=n, shift=offset, rms=rms(centered), noncross=safe,
                mean_gap=statistics.mean(excess), widest_gap=max(excess),
                first=s1, second=s2, delta=s1-s2, predict2=rms([d-s1 for d in second]),
                predict1=rms([d-s2 for d in first]), drift=differences[-1]-differences[0],
                detrended_r=statistics.correlation(line_residual(x), line_residual(y)),
                detrended_rms=rms(line_residual(differences)))


def check():
    data = json.loads(DATA.read_text())
    assert set(data["input"]) == {"22", "41", "54"}
    for entry in data["input"].values():
        assert round((entry["foreground"]+entry["background"])/2) == entry["threshold"]
    series = data["series"]
    rows = []
    for key, pair in sorted(series.items()):
        mode, diff = key.split("/")
        for anchor in ("41", "54"):
            candidate = (series["axes/0"] if mode == "rotate" else pair)[anchor]
            rows.append(dict(candidate=anchor, mode=mode, perturbation=int(diff),
                             **assessment(pair["22"], candidate)))
    assert len(rows) == 52
    main = [r for r in rows if r["mode"] == "axes" and r["perturbation"] == 0]
    assert [round(r["rms"], 2) for r in main] == [.42, 1.44]
    print("Photos", len(rows), "fits. Baseline candidates, samples, RMS, shift, noncross, band difference")
    for r in main:
        print(r["candidate"], r["n"], *(round(r[k], 3) for k in ("rms", "shift", "noncross", "delta")))
    return rows


def render(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({k: round(v, 3) if isinstance(v, float) else v for k,v in row.items()})
    return stream.getvalue()


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write a new ledger")
    args = parser.parse_args()
    text = render(check())
    if args.out:
        with args.out.open("x") as f:
            f.write(text)
    else:
        assert RESULT.read_text() == text
