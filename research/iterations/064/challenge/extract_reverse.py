"""Optional right-edge complement to extract_edges.py. Read current EDGES.md."""
import argparse
import hashlib
import json
from pathlib import Path

from extract_edges import estimate, mask_for


def extract(private):
    frozen = json.loads(Path(__file__).with_name("edge_measurements.json").read_text())
    additional = {}
    for key, r in frozen["drawings"].items():
        png = private / ("kh" + key + ".png")
        assert hashlib.sha256(png.read_bytes()).hexdigest() == r["sha256"]
        alt = estimate(mask_for(png), r["dims_mm"], key != "22")
        assert alt["ink_box"] == r["ink_box"] and alt["top_mm"] == r["top_mm"]
        additional[key] = {k:alt[k] for k in ("side", "x_mm", "stroke")}
    return dict(source=frozen["source"], complement=additional)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private_drawing_directory", type=Path)
    parser.add_argument("new_measurements_file", type=Path)
    args = parser.parse_args()
    data = extract(args.private_drawing_directory)
    with args.new_measurements_file.open("x") as f:
        f.write(json.dumps(data, sort_keys=True, separators=(",", ":")) + "\n")
