"""A separate stratum of Knossos livestock evidence. Conditional removal controls."""
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import json
import re
import sys
import math
from evidence import BASE,CREDIT,EXTRA,mask,derive,save,CENSUS,DMG
from incidence import left_right
import totals

REGS=('Dh','Dm','Do','Dp','Dq')


def select(path):
    blob=path.read_bytes()
    assert mask.checksum(blob)==mask.PIN
    rows=[r for r in json.loads(blob)['documents'] if
          r['site']=='Knossos' and mask.group(r) in REGS]
    assert len(rows)==len({r['id'] for r in rows})==93
    active=mask.ITEMS
    try:
        mask.ITEMS=active|EXTRA
        data=[]
        for r in rows:
            item=derive(r)
            indices=[]
            syms={}
            source_lines=mask.tokens(r,syms,[])
            for i,line,kind,modifier,n,flags in item['animals']:
                # Locate the matching OVIS by its index among OVIS on this line.
                rec=source_lines[i]['tokens']
                positions=[j for j,t in enumerate(rec) if t['t']=='item'
                           and str(syms.get(t['v'],t['v'])).startswith('OVIS')]
                ordinal=sum(u[0]==i for u in item['animals'][:len(indices)])
                pos=positions[ordinal]
                assert syms.get(rec[pos]['v'],rec[pos]['v'])==kind
                indices.append(pos)
            item['animal_positions']=indices
            data.append(item)
    finally:
        mask.ITEMS=active
    return dict(attribution=CREDIT,registers=dict(sorted(Counter(r['reg'] for r in data).items())),
                records=data)


def no_dupes(rows):
    parts={}
    for r in rows:
        if not r['head'].startswith('KN '):
            continue
        for key in [r['head'].split()[-1]]+re.findall(r'[0-9]{3,}',r['joins'] or ''):
            assert key not in parts,(key,r['head'],parts.get(key))
            parts[key]=r['head']


def survival(records,cap,column):
    # Unknown contributions carry no observed lower-bound evidence. They
    # remain records in the randomization and are never interpreted as zero.
    weights=[r['clear'][column] if r['clear'] is not None else 0 for r in records]
    retained=sum(not r['extra'] for r in records)
    distribution=Counter({(0,0):1})
    for z in weights:
        included=Counter({(k+1,total+z):copies for (k,total),copies in distribution.items()
                          if k<retained})
        distribution.update(included)
    good=sum(c for (k,t),c in distribution.items() if k==retained and t<=cap)
    all_sets=sum(c for (k,t),c in distribution.items() if k==retained)
    assert all_sets==math.comb(len(records),retained)
    if all_sets<50000:
        from itertools import combinations
        assert good==sum(sum(s)<=cap for s in combinations(weights,retained))
    kept=sum(z for z,r in zip(weights,records) if not r['extra'])
    return dict(raw=sum(weights),kept=kept,n=len(weights),retained=retained,
                consistent=good,sets=all_sets,tail=str(Fraction(good,all_sets)))


def null(rows):
    groups=totals.result(rows)['names']
    data={}
    names=('gross','no_o','plain_males')
    for word,g in groups.items():
        _,_,n,reasons=g['summary']
        if reasons or n is None or not g['all']['subtotal']:
            continue
        data[word]={mode:survival(g['records'],n,j) for j,mode in enumerate(names)}
    assert len(data)==7
    tails={mode:str(math.prod(Fraction(d[mode]['tail']) for d in data.values())) for mode in names}
    return dict(groups=data,joint_no_overshoot=tails)


def main(rows,extra):
    no_dupes(rows+extra)
    top=defaultdict(list)
    plain=defaultdict(list)
    place=totals.headings(rows)
    extra_tags=set()
    for rec in rows:
        if rec['reg'] not in CENSUS+DMG or not rec['first']:
            continue
        upperline=rec['first'][0]
        before,after=left_right(rec)
        entry=totals.summary(rec)
        if after:
            plain[after[2]].append(entry)
        for u in {w for i,l,x,w,f,*_ in rec['words'] if not f and i<upperline}:
            top[u].append(entry)
            if after and after[2] in place:
                extra_tags.add(u)
    def amounts(records):
        known=[r['clear'][0] for r in records if r['clear']]
        screened=[r['clear'][0] for r in records if r['clear'] and not r['extra']]
        return [len(records),sum(known) if known else None,sum(screened) if screened else None]
    register=defaultdict(Counter)
    targets=[]
    for rec in extra:
        series=register[rec['reg']]
        series['objects']+=1
        if rec['first']:
            series['slash']+=1
            series['upper_word']+=int(rec['first'][4])
            for side,v in zip(['left','right'],left_right(rec)):
                if v:
                    series[side]+=1
                    if v[2] in place:
                        series['Dn_'+side]+=1
        for i,l,x,w,f,*_ in rec['words']:
            if f or w not in set(place)|set(top):
                continue
            kind='Dn' if w in place else 'excluded_upper' if w in extra_tags else 'other_upper'
            tags=[r[4] for r,pos in zip(rec['animals'],rec['animal_positions'])
                  if r[0]==i and not r[5] and pos>x]
            if w in ('o','pe','ki','pa'):
                kind='category'
            targets.append(dict(head=rec['head'],line=l,word=w,key=kind,counts=tags,
                                by_right=amounts(plain[w]),by_upper=amounts(top[w])))
    alt='*56-ko-we'
    archive=place[alt+'-i'][0]
    stricter=[]
    for r in rows:
        if r['first']:
            i=r['first'][0]
            is_upper=any(not flags and l<i and '-' in w for l,_,_,w,flags,*_ in r['words'])
            r={**r,'first':r['first'][:-1]+[is_upper]}
        stricter.append(r)
    return dict(attribution=CREDIT,removal=null(rows),upper_multisign=null(stricter),remaining=dict(sorted(register.items())),
                intersections=targets,extension=dict(heading=archive,base=alt,
                 base_records=plain[alt],tests=[survival(plain[alt],archive[2],j) for j in range(3)]))


if __name__=='__main__':
    if len(sys.argv)==3:
        save(Path(sys.argv[2]),select(Path(sys.argv[1])))
    else:
        old=json.loads((BASE/'occurrences.json').read_bytes())['records']
        new=json.loads((BASE/'additional.json').read_bytes())['records']
        print(json.dumps(main(old,new),ensure_ascii=False,indent=1))
