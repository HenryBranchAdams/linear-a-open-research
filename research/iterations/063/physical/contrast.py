"""Rebuild the second challenge selection and private key.

DĀMOS (F. Aurora, University of Oslo), CC BY-NC-SA 4.0. See CHALLENGE_PLAN.md.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

from sample import INPUT_SHA, digest, select

PATTERN = re.compile(r'^(?:\.(\d+)\s+)?((?:[a-z]+(?:-[a-z]+)+(?:\s+(?:,\s*)?|$))+)')
OMIT = re.compile(r'su-ki-ri|a-ki-wa|ku-su-to-ro|su-we-ro|su-qo-ta|ra-su-ro|o-pi-su-ko|ko-ro-su-ka')


def clean(text):
    return ''.join(letter for letter in unicodedata.normalize("NFD", text)
                   if not unicodedata.combining(letter))


def rows(path, normalize):
    data = path.read_bytes()
    assert digest(data) == INPUT_SHA
    seen = {int(row[1]) for row in select(path)} | {4364}
    for doc in json.loads(data)['documents']:
        obj, site = int(doc['id']), doc['site']
        if obj in seen or site not in ('Pylos', 'Mycenae', 'Knossos'):
            continue
        if doc['support'] != 'tablet' or doc['lost'] or not doc['content']:
            continue
        series = doc['series']
        if site == 'Pylos' and series in ('A', 'M', 'N', 'T'):
            continue
        if site == 'Knossos' and (series in ('D', 'F', 'G', 'O')
                                 or doc['heading_short'].split()[-1] == '409'):
            continue
        if site == 'Mycenae' and series + doc['subseries'] == 'Ge':
            continue
        if OMIT.search(clean(doc['content']) if normalize else doc['content']):
            continue
        for j, raw in enumerate(doc['content'].splitlines()):
            line = raw.strip()
            if line.startswith(('v.', 'v ')):
                break
            match = PATTERN.match(line)
            if match:
                yield (obj, j, site, match[1] or '.', str(doc['scribe'] or '?'),
                       re.findall(r'[a-z]+', match[2]))


def pick(path, normalize=False):
    eligible = sorted(rows(path, normalize))
    used = {}
    for record in eligible:
        if 'su' in record[5] or 'ze' in record[5]:
            used.setdefault(record[0], record)
    targets = list(used.values())
    for obj, _, site, _, _, signs in targets:
        for want_a in (True, False):
            pool = [r for r in eligible if r[0] not in used and site == r[2]
                    and ('a' in r[5]) == want_a]
            if pool:
                winner = min(pool, key=lambda r: (abs(len(signs) - len(r[5])),
                                digest(f"{obj}:{r[0]}:{r[1]}".encode('ascii'))))
                used[winner[0]] = winner
    for n, obj in enumerate(sorted(used, key=lambda o: digest(f"test2:{o}".encode('ascii'))), 1):
        yield (f"Q{n:02d}", *used[obj])


def build(path):
    key = ['id\tdamos\tindex\tsite\tline\thand\tprefix']
    masked = ["id\tline\tlength"]
    for mark, obj, j, site, n, hand, signs in pick(path):
        key.append(f"{mark}\t{obj}\t{j}\t{site}\t{n}\t{hand}\t{'-'.join(signs)}")
        masked.append(f"{mark}\t{n}\t{len(signs)}")
    return tuple(("\n".join(x) + "\n").encode("utf-8") for x in (key, masked))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 -B contrast.py /path/to/damos-corpus.json /scratch/output_dir")
    source, output = map(Path, sys.argv[1:])
    key, masked = build(source)
    for name, data in [("contrast_key.tsv", key), ("contrast_masked.tsv", masked)]:
        (output / name).write_bytes(data)
        print(digest(data), name)
    print("Objects", len(list(pick(source))))
    print("IDs changed by stripping combining marks",
          len({r[1] for r in pick(source)} ^ {r[1] for r in pick(source, True)}))
