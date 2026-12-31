"""Shared exact independent check for the HT die and account follow-ups."""
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import sys
from kh import HERE, ITER

sys.path.insert(0,str(ITER/'056'))
from cases import Study
from engine import ev,read


def replay(name,regenerate):
    assert __debug__
    ref=HERE/name
    if sys.argv[1:]==['--regenerate']:
        regenerate(ref)
        return
    assert not sys.argv[1:]
    with TemporaryDirectory() as tmp:
        out=Path(tmp)/name
        regenerate(out)
        names=lambda p:{f.relative_to(p) for f in p.rglob('*') if f.is_file()}
        assert names(ref)==names(out)
        for path in names(out):
            if path.name!='results.json':
                assert (ref/path).read_bytes()==(out/path).read_bytes(),path
        a,b=[json.loads((p/'results.json').read_text()) for p in (ref,out)]
        assert a['variables']==b['variables'] and a['cases'].keys()==b['cases'].keys()
        assert {p.stem for p in (ref/'queries').glob('*.smt2')}==set(a['cases'])
        for key,gold in a['cases'].items():
            now=b['cases'][key]
            assert now['status']==gold['status'] and now.get('conflict')==gold.get('conflict')
            file=ref/'queries'/f'{key}.smt2'
            clauses=dict(re.findall(r'; ([^\n]+)\n\(assert (.*)\)',file.read_text()))
            assert clauses
            def valid(values,keys):
                assert set(values)==set(a['variables'].split())
                assignment={k:Fraction(v) for k,v in values.items()}
                assert all(ev(read(clauses[k]),assignment) is True for k in keys)
            if gold['status']=='sat':
                valid(gold['values'],clauses)
            else:
                conflict=set(gold['conflict'])
                assert conflict==set(gold['delete_one'])
                for omit,m in gold['delete_one'].items():
                    valid(m,conflict-{omit})
    print(name,'ledgers, cases, assignments and deletion witnesses verified.')


class Tests(Study):
    def check(self,key,obs,ok=True):
        self.test(key,obs,'sat' if ok else 'unsat',core=not ok)

    def pair(self,key,obs,h,yes=True,no=True):
        self.check(key+'_yes',obs|{'test':h},yes)
        self.check(key+'_no',obs|{'opposite':f'(not {h})'},no)
