"""Select and anonymize the C063 Linear B comparison. Standard library only.

Source texts and scribes from DĀMOS (F. Aurora, University of Oslo), CC BY-NC-SA 4.0.
See COMPARISON_PLAN.md for the pre-registered retrieval and classification rules.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

INPUT_SHA = "eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2"
PREFIX = re.compile(r'^\.(\d+)\s+((?:[a-z]+(?:-[a-z]+)+(?:\s+(?:,\s*)?|$))+)')
HEADER = "id\tdamos\tline\thand\tprefix"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def eligible(path):
    data = path.read_bytes()
    assert digest(data) == INPUT_SHA
    for doc in json.loads(data)["documents"]:
        if doc['site'] != 'Pylos' or doc['series'] == 'M' or doc['id'] == '4364':
            continue
        if doc['support'] != 'tablet' or doc['lost'] or not doc['content']:
            continue
        for line in doc['content'].splitlines():
            m = PREFIX.match(line.strip())
            if m:
                yield (int(doc['id']), int(m[1]), str(doc['scribe'] or '?'),
                       re.findall(r'[a-z]+', m[2]))


def select(path):
    rows = sorted(eligible(path))
    assert (len(rows), sum("su" in r[3] for r in rows),
            sum("a" in r[3] for r in rows)) == (995, 10, 222)
    used = {}
    for pool in ("su", "a", "other"):
        count = 0
        for record in rows:
            obj, _, _, prefix = record
            if obj in used:
                continue
            if pool == 'su':
                if "su" not in prefix:
                    continue
            elif not 3 <= len(prefix) <= 8 or ("a" in prefix) != (pool == "a"):
                continue
            used[obj] = record
            count += 1
            if pool != 'su' and count >= 10:
                break
    for number, obj in enumerate(sorted(used, key=lambda n: digest(str(n).encode("ascii"))), 1):
        yield (f"P{number:02d}", *used[obj])


def build(path):
    key = [HEADER]
    masked = ["id\tline\tlength"]
    for mark, obj, n, hand, signs in select(path):
        key.append(f"{mark}\t{obj}\t{n}\t{hand}\t{'-'.join(signs)}")
        masked.append(f"{mark}\t{n}\t{len(signs)}")
    return tuple(("\n".join(x) + "\n").encode("utf-8") for x in (key, masked))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 -B sample.py /path/to/damos-corpus.json /scratch/output_dir")
    output = Path(sys.argv[2])
    key, masked = build(Path(sys.argv[1]))
    for name, data in [("key.tsv", key), ("masked.tsv", masked)]:
        (output / name).write_bytes(data)
        print(digest(data), name)
