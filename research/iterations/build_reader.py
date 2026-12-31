"""Rebuild the C049 public reader and its downstream working inputs offline."""
from pathlib import Path
import hashlib
import json
import runpy
import sys

HERE = Path(__file__).resolve().parent
DIGEST = "10415d9b857c8852c66da0b8b5136c67b5f3979d6ca93ec41d8918e9f10f4d06"
TARGETS = ("049/reader", "050-054", "055/prior")


def build(dest):
    reader = runpy.run_path(str(HERE / "049/reader/read.py"))
    records = [reader["annotate"](k) for k in reader["d"]]
    content = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records).encode()
    if len(records) != 1721 or hashlib.sha256(content).hexdigest() != DIGEST:
        raise ValueError("Reader projection changed. Check metadata, C047 overlay and tokenization.")
    outputs = [dest / folder / "annotated.jsonl" for folder in TARGETS]
    for path in outputs:
        if path.exists() and path.read_bytes() != content:
            raise FileExistsError(f"Preserving different local file {path}")
    for path in outputs:
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    print("Reproduced 1,721 public reader records and checked SHA-256.")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: python3 -B build_reader.py [output_directory]")
    build(Path(sys.argv[1]) if len(sys.argv) == 2 else HERE)
