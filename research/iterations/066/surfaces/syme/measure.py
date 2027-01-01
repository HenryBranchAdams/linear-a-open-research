"""Optional measurement of printed facsimiles, without storing any plates."""
import csv
import hashlib
from io import StringIO
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
DIGEST = "fbddb2d2edf7ac11f94c72b7b0031132b394b5e04d63b6cf00488ff36e1bcb90"
# Centres in the embedded page rasters, origin at the upper left.
POSITIONS = (
    (0, "drawing", "internal", 567, 185),
    (0, "drawing", "terminal", 1024, 184),
    (1, "normalized", "internal", 604, 317),
    (1, "normalized", "terminal", 983, 302),
    (1, "tabular", "internal", 444, 963),
    (1, "tabular", "terminal", 1030, 971),
    (1, "tabular", "below_plant", 994, 1005),
)


def extract(source):
    assert hashlib.sha256(source.read_bytes()).hexdigest() == DIGEST
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(["pdfimages", "-f", "117", "-l", "118", str(source), str(Path(temp) / "page")],
                       check=True)
        pages = []
        for path in sorted(Path(temp).glob("page-*.ppm")):
            header, size, peak, data = path.read_bytes().split(b"\n", 3)
            assert (header, size, peak) == (b"P6", b"1224 1624", b"255")
            assert len(data) == 1224 * 1624 * 3
            pages.append(data[::3])
    assert len(pages) == 2
    f = StringIO()
    table = csv.writer(f, delimiter="\t", lineterminator="\n")
    table.writerow(["page", "layer", "mark", "threshold", "x", "y", "width", "height", "pixels"])
    for p, layer, mark, cx, cy in POSITIONS:
        for threshold in (80, 128, 176):
            pixels = {(x, y) for x in range(cx-14, cx+15) for y in range(cy-19, cy+20)
                      if pages[p][y*1224+x] < threshold}
            seed = min(pixels, key=lambda xy: ((xy[0]-cx)**2+(xy[1]-cy)**2, xy))
            component = {seed}
            stack = [seed]
            while stack:
                x, y = stack.pop()
                for a in (x-1, x, x+1):
                    for b in (y-1, y, y+1):
                        if (a, b) in pixels and (a, b) not in component:
                            component.add((a, b))
                            stack.append((a, b))
            xx, yy = zip(*component)
            assert min(xx) > cx-14 and max(xx) < cx+14 and min(yy) > cy-19 and max(yy) < cy+19
            table.writerow([64+p, layer, mark, threshold, min(xx), min(yy), max(xx)-min(xx)+1,
                            max(yy)-min(yy)+1, len(component)])
    return f.getvalue()


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("python3 -B measure.py path/to/GORILA-Vol5.pdf")
    print(extract(Path(sys.argv[1])), end="")
