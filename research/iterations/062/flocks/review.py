"""Replay C062 KN secondary tests offline. Optional argument verifies raw DĀMOS extraction."""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parents[1]))
if not __debug__:
    sys.exit('Assertions must be enabled')
import check_056_060
import bridge
import challenge
import linkage
import mask
import roles
import transfer
import wool


def read(name):
    return json.loads((BASE/name).read_bytes())


def masks(source=None):
    digests={name:sha for name,sha in re.findall(r'^\| (.*?) \| ([0-9a-f]{64}) \|$',
                                                    (BASE/'FREEZE.md').read_text(),re.M)}
    assert len(digests)==9
    digests['TRANSFER.md']=digests.pop('Supplemental design')
    for name,sha in digests.items():
        if name!='positions.json':
            assert mask.checksum((BASE/name).read_bytes())==sha,name
    files={n:read(n+'.json') for n in ('key','development','test')}
    dl=read('dl.json')
    if source:
        full=mask.prepare(mask.selected(source))
        for name,content in full.items():
            raw=json.dumps(content,ensure_ascii=False,separators=(',',':'))+'\n'
            assert mask.checksum(raw.encode())==digests[name+'.json'],name
        assert transfer.compact(transfer.select(source))==dl
    header=files['key']
    assert len(header['documents'])==583
    assert len(dl['documents'])==80
    assert set(r['id'] for r in dl['documents']).isdisjoint(r['id'] for r in header['documents'].values())
    assert all(r['attribution'].startswith(mask.CREDIT) for r in [*files.values(),dl])
    assert read('roles.json')==dict(attribution=mask.CREDIT,rows=roles.roles(files))
    return files,dl


def check_bridge(rows,unmarked,scores):
    # Independent numerical check against wool.py, AUXILIARY.md and rate formula.
    cells={int(name.split()[-1]):r['raw'] for name,r in rows.items()}
    assert cells=={920:[60,8,0,7,0],945:[110,8,0,19,0],1065:[100,11,1,13,2],
                   1068:[114,26,0,2,0],1070:[100,7,0,18,0],1071:[50,6,0,6,1],
                   1072:[100,13,1,11,2],1074:[100,19,0,6,0],1076:[200,33,0,17,0]}
    assert list(unmarked)==['KN Dk(2) 1064'] and unmarked['KN Dk(2) 1064']['raw']==[100,7,1,17,2]
    assert {r['fold'] for r in [*rows.values(),*unmarked.values()]}=={'development'}
    for name,r in rows.items():
        n,a,u,b,v=r['raw']
        remainder=F(n,4)-F(3*(a+b)+u+v,3)
        assert remainder==F(scores['residuals'][name])
        assert remainder in (0,(F(1,6) if u+v else F(1,2)))
    assert scores['unweighted']==6 and scores['best_support']==4
    right,other,full=scores['forecasts']['sum']
    assert (len(right),other,full)==(6,0,12)
    assert all(not vals[0] for name,vals in scores['forecasts'].items() if name!='sum')


def check_dl(t):
    assert t['primary']['records']==59 and t['all']['records']==79
    weak=t['primary']['allow_intervening_break']
    assert weak==t['all']['allow_intervening_break']==t['no_exposure']['allow_intervening_break']
    strict=t['primary']['strict']
    assert strict['E=5W']['exact']==strict['E=R']['exact']==[946]
    assert weak['E=R']['exact']==weak['E=R']['tried']==[412,933,938,946,947,949,950,952]
    assert weak['E=5W']['exact']==[933,938,946,947,950,952]
    assert weak['E=5W']['tried']==[933,938,946,947,949,950,952]
    assert weak['E=4W']['exact']==weak['E=5W0']['exact']==[]
    assert all(r['exact']==r['within'] for name,r in weak.items() if 'W' in name)
    labels={(w,item):docs for w,item,kind,docs in t['primary']['labels'] if kind=='all'}
    assert len(labels['o','OVIS:f'])==7 and len(labels['o','LANA'])==10
    assert len(labels['o ki','OVIS:m'])==21
    assert {w for (w,item),docs in labels.items() if item=='LANA'}=={'o'}
    assert t['ledger'][948]['groups'][-2:]==[['OVIS:m','o',30,None],['OVIS:m','o ki',50,None]]
    assert t['ledger'][934]['groups'][-3:]==[['WE','',6,None],['OVIS:m','ki',6,None],['OVIS:m','o ki',24,None]]


def findings(files,dl):
    incident=challenge.run(files)
    assert incident['development']['narrow']['strict']==[['o','OVIS:m',34,'Dk','LANA',2]]
    assert incident['test']['wide']['strict']==incident['test']['narrow']['strict']==[]
    links=linkage.cross(files)
    clean=[r for r in links['pairs'] if not r['flagged']]
    matched=[r for r in clean if r['also']]
    tested=[r for r in matched if r['score']]
    assert (len(links['pairs']),len(clean),len(matched),len(tested))==(11,6,5,3)
    assert [sum(col) for col in zip(*(r['score'] for r in tested))]==[3,2,0]
    rows=bridge.reg(files)
    unmarked=bridge.reg(files,False)
    scores=bridge.audit(rows)
    check_bridge(rows,unmarked,scores)
    t=transfer.analyze(dl)
    check_dl(t)
    return dict(attribution=mask.CREDIT,incidence=incident,linkage=links,
                wool=dict(rows=rows,scores=scores,unmarked=unmarked),transfer=t)


def formal():
    with TemporaryDirectory() as scratch:
        temp=Path(scratch)
        fresh=temp/'wool'
        stored=BASE/'wool'
        wool.generate(fresh)
        def inventory(p):
            return {f.name:f.read_bytes() for f in (p/'queries').glob('*.smt2')}
        assert inventory(fresh)==inventory(stored)
        def statuses(p):
            table=json.loads((p/'results.json').read_bytes())
            assert set(table['cases'])=={Path(f).stem for f in inventory(p)}
            return {k:r['status'] for k,r in table['cases'].items()}
        assert statuses(fresh)==statuses(stored)
        totals=Counter()
        for path in sorted((stored/'queries').glob('*.smt2')):
            check_056_060.replay(path,temp/'replay.smt2',totals)
        assert totals==dict(sat=40,unsat=19,minimal_conflicts=19,deletion_witnesses=51),totals


if __name__=='__main__':
    assert len(sys.argv)<=2
    data=findings(*masks(Path(sys.argv[1]) if len(sys.argv)>1 else None))
    assert json.loads(json.dumps(data))==read('findings.json')
    formal()
    print('PASS KN secondary tests, 583+80 carriers, source replay' if len(sys.argv)>1 else
          'PASS KN secondary tests, 583+80 carriers, offline')
