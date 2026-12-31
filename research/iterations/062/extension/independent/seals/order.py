"""C062. Relative order on Khania roundels. See ORDER.md for evidence grades."""
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import json
import re
import sys

from kh import HERE, ITER, MEMBERS
from kh_score import unmask
sys.path.insert(0,str(ITER/'056'))
from cases import Study
from engine import ev,read


def records(file):
    with (HERE/file).open() as f:
        return list(csv.DictReader(f))


def audit():
    d,_ = unmask()
    rows = records('finger_events.csv')
    e = {int(t['wc']):t for t in rows}
    assert len(rows)==len(e)==41
    assert {n for n in e if n not in d}=={2075,2080}
    assert set(MEMBERS)&set(e)=={2044,2059}
    assert not set(e)&{2096,2091,2092}
    for n,t in e.items():
        if n in d:
            t['face'] = d[n]['fine']
            t['cms'] = d[n]['seal_alias']
            if d[n]['hand']:
                assert t['scribe']==d[n]['hand']
        else:
            t['face']=t['cms']=''
        t['seal_face'] = t['seal']+'/'+t['face'] if t['seal'] and t['face'] else ''
        t['full'] = t['seal_face']+'/'+t['scribe'] if t['seal_face'] and t['scribe'] else ''
    assert e[2017]['full']==e[2018]['full']=='21/*411-VSb/54'
    assert e[2035]['seal_face']==e[2002]['seal_face']=='13/O'
    assert e[2035]['contact']=='Bel' and e[2002]['contact']=='On'
    assert e[2059]['seal']==e[2055]['seal']=='28' and e[2059]['contact']=='Bel'
    assert {n for n,t in e.items() if t['hole_mm']}=={
        2056,2075,2046,2110,2101,2019,2044,2007,2080,2010,2024}
    assert {n for n,t in e.items() if t['hole_mm'] and t['face']=='O'}=={2110,2101}
    def evaluate(omit=False,qualified=False):
        loose = {'2017','2012','2056','2057','2010'}
        usable = [t for t in rows if t['contact'] in ('On','Bel') or
                  (qualified and t['wc'] in loose)]
        if omit:
            usable = [t for t in usable if t['wc']!='2101']
        orders = Counter(t['contact'].rstrip('?') for t in usable)
        crossing = {}
        for key in ('seal','face','scribe','seal_face','full'):
            def sides(value):
                return {c:[int(t['wc']) for t in usable if t[key]==value and
                           t['contact'].rstrip('?')==c] for c in ('On','Bel')}
            crossing[key] = {k:sides(k) for k in sorted({t[key] for t in usable})
                             if k and all(sides(k).values())}
        return dict(objects=dict(orders),crossing=crossing)
    summary = {'secure':evaluate(),'omit_2101':evaluate(True),'loose':evaluate(False,True)}
    aggregate = records('finger_aggregate.csv')
    cols = ('total','on','on_question','below','below_question')
    sites = {s:[sum(int(r[c]) for r in aggregate if r['site']==s) for c in cols]
             for s in sorted({r['site'] for r in aggregate})}
    warnings = [r['site']+r['h90'] for r in aggregate
                if int(r['total'])<sum(int(r[c]) for c in cols[1:])]
    assert warnings==['KH11']
    summary['aggregate_columns'] = sites
    summary['aggregate_exceeds_object_count'] = warnings
    # Check independent catalogue numbers. Keep lower bounds from Younger.
    idx = json.loads((ITER.parent/'base/corpus/sigla_sequences_2026-09-07.json').read_text())
    seen = set()
    sig = {}
    for entry in idx['documents']:
        if not entry['document_face'].startswith('KH Wc'):
            continue
        n = int(entry['document_face'][6:10])
        seen.add(n)
        raw = entry['metadata_text']
        if 'CMS' not in raw:
            continue
        ref = raw.split('CMS')[-1].split('(Search')[0].strip()
        digits = re.findall(r'\d{3}',ref)
        got = [x for x in re.findall(r'\d{3}',d[n]['seal_alias'])]
        if digits!=got:
            sig[n] = [digits,got]
        if n==2035:
            assert entry['sequences'][0]['form']=='O'
        count = int(re.search(r'Seal impressions:\s+(\d+)',raw)[1])
        if d[n]['number']:
            assert count==int(d[n]['number'])
    assert len(seen)==87
    summary['sigla_vs_mirror'] = {str(n):v for n,v in sig.items()}
    return summary


# Representation relative to incising the face, not a clock. A contact,
# earliest impression and last impression are before (-1) or after (+1).
# An imprint directly identified as a stamping grip lies within that range.
# At least two impressions per focal object make the mixed case possible.
def brute(tie,one_batch,keep_below,keep_on):
    batches = [(-1,-1),(1,1)] + ([] if one_batch else [(-1,1)])
    out = set()
    for x,y in product(batches,repeat=2):
        for b,o in product((-1,1),repeat=2):
            if keep_below and b!=-1 or keep_on and o!=1:
                continue
            if tie and not (x[0]<=b<=x[1] and y[0]<=o<=y[1]):
                continue
            out.add((*x,*y))
    return sorted(out)


def run(directory):
    observations = audit()
    s = Study(directory,'B O E L F M D')
    (directory/'inventory.json').write_text(json.dumps(observations,indent=1)+'\n')
    def verify(name,base,sat):
        s.test(name,base,'sat' if sat else 'unsat',core=not sat)
    def parity(name,base,claim,good,bad):
        verify(name+'_yes',base|{'claim':claim},good)
        verify(name+'_no',base|{'contrary':f'(not {claim})'},bad)
    def bit(k):
        return f'(or (= {k} (- 1)) (= {k} 1))'
    def projected(xs):
        return '(and '+' '.join(f'(= {k} {n if n==1 else "(- 1)"})'
                               for k,n in zip('ELFM',xs))+')'
    # Main pair Wc 2035 / 2002. Both O with the KH13 lion seal.
    # Same logical tests apply to Wc 2017 / 2018 if n42 prevails over T5.
    domain = {f'phase_{k}':bit(k) for k in 'BOELFM'} | {
        'first_last_2035':'(<= E L)', 'first_last_2002':'(<= F M)',
        'flow_direction':bit('D')}
    observed = {'p126_2035_below':'(= B (- 1))','T6_2002_over':'(= O 1)'}
    grip = {'contact_2035_from_stamping':'(and (<= E B) (<= B L))',
            'contact_2002_from_stamping':'(and (<= F O) (<= O M))'}
    single = {'single_batch_2035':'(= E L)','single_batch_2002':'(= F M)'}
    for tie,one_batch in product((False,True),repeat=2):
        name = ('grip' if tie else 'free')+('_single' if one_batch else '_mixed')
        base = domain|observed|(grip if tie else {})|(single if one_batch else {})
        verify(name+'_base',base,True)
        cases = brute(tie,one_batch,True,True)
        for k,xs in enumerate(cases):
            verify(name+f'_projection{k}',base|{'assignment':projected(xs)},True)
        blocked = {f'block_{j}':f'(not {projected(xs)})' for j,xs in enumerate(cases)}
        verify(name+'_exhausted',base|blocked,False)
        questions = {
            'all_before':('(and (= L (- 1)) (= M (- 1)))',lambda a,b,c,d:b==d==-1),
            'all_after':('(and (= E 1) (= F 1))',lambda a,b,c,d:a==c==1),
            'same_procedure':('(and (= E F) (= L M))',lambda a,b,c,d:(a,b)==(c,d)),
            'opposed_batches':('(and (= L (- 1)) (= F 1))',lambda a,b,c,d:b==-1 and c==1)}
        for suffix,(expr,pred) in questions.items():
            flags = [pred(*x) for x in cases]
            parity(name+'_'+suffix,base,expr,any(flags),not all(flags))
        parity(name+'_inward',base,'(= D 1)',True,True)
        for x in grip:
            if tie:
                sub = {k:v for k,v in base.items() if k!=x}
                before = x.startswith('contact_2002')
                claim = questions['all_before' if before else 'all_after'][0]
                parity(name+'_release_'+x,sub,claim,True,True)
    s.save()


def check():
    ref = HERE/'order'
    with TemporaryDirectory() as tmp:
        out = Path(tmp)/'order'
        run(out)
        assert (out/'inventory.json').read_bytes()==(ref/'inventory.json').read_bytes()
        a,b = [json.loads((p/'results.json').read_text()) for p in (ref,out)]
        assert a['variables']==b['variables'] and a['cases'].keys()==b['cases'].keys()
        assert {p.stem for p in (ref/'queries').glob('*.smt2')}==set(a['cases'])
        for key,gold in a['cases'].items():
            now = b['cases'][key]
            assert now['status']==gold['status'] and now.get('conflict')==gold.get('conflict')
            file = 'queries/'+key+'.smt2'
            assert (ref/file).read_bytes()==(out/file).read_bytes()
            clauses = dict(re.findall(r'; ([^\n]+)\n\(assert (.*)\)',(ref/file).read_text()))
            def validate(values,keys):
                assert set(values)==set(a['variables'].split())
                valuation = {k:Fraction(v) for k,v in values.items()}
                assert all(ev(read(clauses[k]),valuation) is True for k in keys)
            if gold['status']=='sat':
                validate(gold['values'],clauses)
            else:
                conflict = set(gold['conflict'])
                assert conflict==set(gold['delete_one'])
                for omitted,m in gold['delete_one'].items():
                    validate(m,conflict-{omitted})
    print('Grip phases and exact projected assignments verified.')


if __name__=='__main__':
    if sys.argv[1:]==['--regenerate']:
        run(HERE/'order')
    else:
        assert __debug__ and not sys.argv[1:]
        check()
