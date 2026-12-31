"""Replay the two-dimensional KH 22 edge screen with no graphics dependencies."""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
import statistics
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / "base/corpus/sigla_sequences_2026-09-07.json"
HANDS = ROOT / "iterations/049/reader/metadata.json"
DATA = HERE / "edge_measurements.json"
RESULT = HERE / "edges.tsv"


def number(key):
    return int(re.match(r"\d+", key)[0])


def grouping(key):
    return {"97": "87", "79": "79+89", "68": "68+71", "20": "20+48"}.get(
        key, key.rstrip("ab"))


def site(group):
    # The new suffixes are labelled separately. The historical assignment
    # for 79 is for the original member only.
    n = number(group)
    if n < 5:
        return "Aik71"
    if 5 <= n <= 72:
        return "Katre73"
    if 73 <= n <= 78:
        return "Katre74"
    if n == 79:
        return "Aik73+89"
    if 80 <= n <= 87:
        return "Katre75"
    return "later"


def records():
    data = json.loads(DATA.read_text())
    drawings = data["drawings"]
    meta = json.loads(HANDS.read_text())
    public = json.loads(SOURCE.read_text())["documents"]
    assert len(drawings) == 105
    assert {d["document_face"][3:] for d in public if re.match(r"^KH \d+", d["document_face"])} == set(drawings)
    reader_keys = set()
    for d in public:
        if not re.match(r"^KH \d+", d["document_face"]):
            continue
        key = d["document_face"][3:]
        obs = drawings[key]
        url = d["url"].rsplit("/", 1)[0] + "/" + quote(d["document_face"], safe="") + ".png"
        assert obs["url"] == url and re.fullmatch("[0-9a-f]{64}", obs["sha256"])
        dims = [round(float(x)*10, 2) for x in re.findall(r"([0-9.]+) cm", d["metadata_text"])]
        assert dims == obs["dims_mm"]
        assert len(obs["x_mm"]) == len(obs["stroke"]) == min(39, int(dims[1]))
        assert all(x is None or 0 <= x <= dims[0] for x in obs["x_mm"])
        assert obs["side"] == ("R" if key == "22" else "L")
        ident = {"97": "87", "93a": "93", "93b": "93", "68": "68+71"}.get(key, key)
        reader_keys.add("KH" + ident)
        hand = meta["KH" + ident][1].replace("KH Scribe ", "") or "?"
        if key == "19":
            assert hand == "1"
            hand = "1?"
        obs["hand"] = hand
    assert {k for k in meta if re.match(r"^KH\d+", k)} == reader_keys
    return drawings, data["same_piece_control"]


def compare(ref, cand, shift, *, angle=0, mirror=False):
    """Compare each observed sample after a common horizontal translation.

    y indices are half-mm bin centres i+0.5. Omit one bin at either end of
    an overlap. For sensitivity only, apply a linear horizontal shear.
    """
    def delta(i, x):
        return ref[i + shift] - (-x if mirror else x) - i * math.tan(math.radians(angle))

    pairs = [(i+shift, delta(i, x)) for i, x in enumerate(cand)
             if 0 < i < min(len(cand), len(ref)-shift)-1
             and x is not None and ref[i+shift] is not None]
    diffs = [d for _, d in pairs]
    if not diffs:
        return None
    offset = statistics.mean(diffs)
    residuals = [(i, d-offset) for i, d in pairs]
    top = [r for i,r in residuals if 2 <= i < 17]
    bottom = [r for i,r in residuals if 20 <= i < 34]
    def rms(values):
        return math.sqrt(sum(x*x for x in values) / len(values)) if values else None
    return dict(rms=rms([r for _,r in residuals]), first=rms(top), second=rms(bottom),
                n1=len(top), n2=len(bottom), n=len(diffs), offset=offset,
                drift=diffs[-1]-diffs[0], spread=max(diffs)-min(diffs),
                shift=shift, tilt=angle)


def best(ref, cand, shifts, *, minimum=8, angles=(0,), mirror=False):
    fits = [compare(ref, cand, shift, angle=angle, mirror=mirror)
            for shift in shifts for angle in angles]
    return min((r for r in fits if r and r["n1"] >= minimum),
               key=lambda r:(r["rms"], -r["n1"], r["shift"], abs(r["tilt"])), default=None)


def profile(key, obs, ref):
    group = grouping(key)
    field = site(group)
    hand = obs["hand"]
    width, height, thickness = obs["dims_mm"]
    w, h = obs["ink_box"]
    scale = w/h * height/width
    lengths = [len(m[0]) for m in re.finditer("s+", obs["stroke"])]
    left = "long" if max(lengths, default=0) >= 6 else "open"
    top = "long" if obs["top_mm"] >= 5 else "short"
    filters = []
    if group == "22":
        filters.append("target")
    if key == "79":
        filters.append("superseded")
    if field != "Katre73":
        filters.append("site")
    if hand not in ("1", "1?", "?"):
        filters.append("hand")
    if not 7 <= thickness <= 9:
        filters.append("thick")
    if left == "long":
        filters.append("left")
    if group == "22":
        left = "target"
    shifts = [0] if top == "long" else range(10)
    cand = obs["x_mm"]
    strict = best(ref, cand, shifts) if group != "22" else None
    relaxed = best(ref, cand, [0] if top == "long" else range(13), minimum=5) if group != "22" else None
    if not strict and group != "22":
        filters.append("short")
    base = dict(draw=key, group=group, field=field, hand=hand, width=width,
                height=height, thick=thickness, aspect=scale,
                scale_flag="!" if abs(scale-1) > 0.1 else "", top=top,
                top_mm=obs["top_mm"], left=left, flags=",".join(filters) or "primary")
    tilted, mirrored = None, None
    if strict:
        tilted = best(ref, cand, shifts, angles=(-10, -5, 0, 5, 10))
        mirrored = best(ref, cand, shifts, mirror=True)
        assert tilted["rms"] <= strict["rms"]
        assert relaxed["rms"] <= strict["rms"]
    for name in ("shift", "n", "n1", "n2", "rms", "offset", "spread", "drift", "first", "second"):
        base[name] = strict[name] if strict else None
    for name, model, field in (("mirror", mirrored, "rms"), ("tilt", tilted, "tilt"),
                               ("tilted_shift", tilted, "shift"), ("tilted", tilted, "rms"),
                               ("relaxed_shift", relaxed, "shift"), ("relaxed", relaxed, "rms")):
        base[name] = model[field] if model else None
    return base


def ranking(data):
    ref = data["22"]["x_mm"]
    rows = [profile(k, obs, ref) for k, obs in data.items()]
    # No repeat is a separate ancient witness. A superseded record can
    # never win a group. Broken tops are kept in a separate stratum.
    assert len([r for r in rows if r["flags"] == "primary"]) == len({
        r["group"] for r in rows if r["flags"] == "primary"})
    rows.sort(key=lambda r:(r["flags"] != "primary", r["top"] != "long",
                             r["rms"] if r["rms"] is not None else math.inf,
                             number(r["group"]), r["draw"]))
    return rows


def render(rows):
    text = io.StringIO()
    out = csv.DictWriter(text, list(rows[0]), delimiter="\t", lineterminator="\n")
    out.writeheader()
    for row in rows:
        out.writerow({k: round(v, 3) if isinstance(v, float) else ("-" if v is None else v) for k,v in row.items()})
    return text.getvalue()


if __name__ == "__main__":
    assert __debug__
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write the screen to a new file")
    args = parser.parse_args()
    data, control = records()
    rows = ranking(data)
    result = render(rows)
    if args.out:
        with args.out.open("x") as f:
            f.write(result)
    else:
        assert result == RESULT.read_text(), "geometry ranking changed"
    groups = {r["group"] for r in rows}
    primary = [r for r in rows if r["flags"] == "primary"]
    print(len(rows), "drawings,", len(groups), "object groups including reference,",
          len(primary), "primary contacts")
    for top in ("long", "short"):
        print(top, *(r["draw"] for r in primary if r["top"] == top))
    lower = control["lower_margin_shifts_mm"]
    seam = control["seam_minus_old_right_mm"]
    print("KH 79 shifts", len(lower), min(lower), statistics.median(lower), max(lower))
    print("KH 79 seam", len(seam), min(seam), statistics.median(seam), max(seam))
