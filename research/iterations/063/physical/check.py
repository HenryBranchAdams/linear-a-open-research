"""Offline checks of position keys and the edge comparison. Supply DĀMOS to repeat selection."""
import sys
from pathlib import Path

import edges
import photos
import pylos


def main():
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit('Use python3 -B check.py [path/to/damos-corpus.json] with assertions on')
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else None
    pylos.check(path)
    photos.check(path)
    edges.check()
    for field in ('object', 'damos', 'liber'):
        assert {r[field] for r in pylos.read_tsv('identification.tsv')}.isdisjoint(
            {r[field] for r in pylos.read_tsv('q_identification.tsv')})


if __name__ == '__main__':
    main()
