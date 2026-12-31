"""C063 locality review. Optional positional argument is the pinned DĀMOS v2 file."""
from collections import Counter
from pathlib import Path
import json
import sys
import tempfile
from evidence import ROOT,BASE,select
import formal
import incidence
import totals
import aline
import morph
import ritual
import remaining
import titiku
sys.path.insert(0,str(ROOT))
from check_056_060 import replay,version


def read(name):
    return json.loads((BASE/name).read_bytes())


def verify():
    data=read('occurrences.json')
    assert len(data['records'])==sum(data['registers'].values())==1258
    if sys.argv[1:]:
        assert len(sys.argv)==2 and select(Path(sys.argv[1]))==data
    additional=read('additional.json')
    assert len(additional['records'])==sum(additional['registers'].values())==93
    if sys.argv[1:]:
        assert remaining.select(Path(sys.argv[1]))==additional
    checks=[('results.json',incidence.result),('totals.json',totals.result),
            ('paired.json',morph.result)]
    assert read('removal.json')==remaining.main(data['records'],additional['records'])
    assert read('linear_a.json')==aline.result()
    tablets=aline.C['reader']()
    assert read('embeddings.json')==ritual.scan(tablets)
    assert read('titiku.json')==titiku.result(tablets)
    for name,run in checks:
        assert read(name)==run(data['records']),name
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        formal.generate(work)
        old=BASE/'smt'
        stats=Counter()
        def queries(p):
            return {q.relative_to(p):q.read_bytes() for q in p.rglob('*.smt2')}
        saved=queries(old)
        assert queries(work)==saved
        for rel in sorted(saved):
            replay(old/rel,work/'replay.smt2',stats)
        assert stats==dict(sat=38,unsat=33,minimal_conflicts=16,deletion_witnesses=41),stats
        print('C063 incidence PASS',version,dict(stats))


if __name__=='__main__':
    verify()
