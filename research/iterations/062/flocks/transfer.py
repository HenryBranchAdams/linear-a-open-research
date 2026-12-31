"""Knossos Dl object-level transfer. See TRANSFER.md for preregistration and limits."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import sys

import mask

RES = {'OVIS:m','OVIS:f','OVIS:x','OVIS','LANA','WE'}
MOD = {'o','ki','pa','pe'}
REFERENCED = {47,792,928,7771}


def select(path):
    data=path.read_bytes()
    assert mask.checksum(data)==mask.PIN
    rows=[r for r in json.loads(data)['documents']
          if r['site']=='Knossos' and mask.group(r)=='Dl']
    assert len(rows)==80 and all(r['support']=='tablet' for r in rows)
    mask.split(rows)  # assert joins, recorded museum and TM IDs do not cross heads
    return rows


def compact(rows):
    # WE and isolated Q occur outside the blind registry. Keep Q unknown.
    old=mask.ITEMS
    mask.ITEMS=old|{'WE','Q'}
    docs=[]
    try:
        for r in rows:
            symbols={}
            main=[]
            for line in mask.tokens(r,symbols,[]):
                if line['line'].startswith(('v.', 'lat.')):
                    break
                seq=[]
                main.append([line['line'],seq])
                for token in line['tokens']:
                    kind,code,flags=token['t'],token['v'],token['flags']
                    val=symbols.get(code,code)
                    if val=='Q':
                        kind='mark'
                    if val==':m':
                        kind,val='item','OVIS:x'
                        flags=sorted(set(flags)|{'uncertain'})
                    if kind=='word':
                        # Retain immediate signs by identity, not transcription.
                        val=val if val in MOD else code
                    seq.append([kind,val,flags])
            docs.append(dict(id=r['id'],heading=r['heading_short'],hand=r['scribe'],
                             joins=r['joins'],main=main))
    finally:
        mask.ITEMS=old
    assert len({number(doc) for doc in docs})==80
    return dict(attribution=mask.CREDIT+' Dl front side only. Resource labels and four modifiers retained.',
                documents=docs)


def number(doc):
    return int(doc['heading'].split()[-1])


def primary(doc):
    return doc['heading'].startswith('KN Dl(1')


def triples(doc,full=False):
    """All direct word-item-integer triples. Also o ki item-integer as nested."""
    previous=set()
    for line,seq in doc['main']:
        def match(i,types):
            part=seq[i:i+len(types)]
            return (i>=0 and [row[0] for row in part]==types and all(not row[2] for row in part))
        for i in range(len(seq)):
            if not match(i,['item','number']):
                continue
            if (full and i+2<len(seq) and seq[i+2][0]=='unit'
                  and not match(i+2,['unit','number'])):
                continue
            item=seq[i][1]
            assert item in RES
            if match(i-1,['word']):
                word=seq[i-1][1]
                yield word,item,item in previous
                if word=='ki' and match(i-2,['word']) and seq[i-2][1]=='o' and item.startswith('OVIS'):
                    yield 'o ki',item,item in previous
            previous.add(item)


def equation(doc):
    """Do not repair any legible local amount using other fields."""
    seq=[]
    for line,parts in doc['main']:
        seq.extend(parts)
        seq.append(['line','',[]])
    indices=[i for i,(t,v,f) in enumerate(seq) if t=='item']
    assigned=set()
    cells=[]
    problems=set()
    if not indices:
        problems.add('no item')
    elif any(t in ('gap','trace') for t,v,f in seq[indices[0]:indices[-1]]):
        problems.add('intervening break')
    def get(i):
        return seq[i] if 0<=i<len(seq) else ['edge','',[]]
    def quant(i):
        kind,val,flags=get(i)
        if kind!='number':
            problems.add('missing amount')
            return None
        assigned.add(i)
        if flags:
            problems.add('flagged amount')
            return None
        return val
    for i in indices:
        item=seq[i][1]
        assert item in RES
        mod=[]
        j=i-1
        while get(j)[0]=='word' and get(j)[1] in MOD:
            mod.insert(0,seq[j][1])
            if seq[j][2]:
                problems.add('flagged modifier')
            j-=1
        if seq[i][2]:
            problems.add('flagged item')
        val=quant(i+1)
        u=None
        if get(i+2)[0]=='unit':
            assigned.add(i+2)
            if item!='LANA' or seq[i+2][1]!='M' or seq[i+2][2]:
                problems.add('unit problem')
            u=quant(i+3)
        cells.append([item,' '.join(mod),val,u])
    for i,(kind,val,flags) in enumerate(seq):
        if kind in ('number','unit') and i not in assigned:
            problems.add('unattached '+kind)
    def values():
        out=defaultdict(list)
        for item,qual,n,u in cells:
            if item=='OVIS:f' and qual in ('','o'):
                key='E'
            elif item=='OVIS:m' and qual in ('ki','o ki'):
                key='R'
            elif item=='LANA' and qual in ('','o'):
                key='W'
            else:
                continue  # never pool non-ki males, WE or unspecified sex into E or R
            q=n+F(u,3) if u is not None else F(n)
            out[key].append(q)
            if 'o' not in qual.split():
                out[key+'0'].append(q)
        # A sum over no legible groups is unknown, even in the plain-only rival.
        return {k:str(sum(v)) for k,v in sorted(out.items())}
    out=None
    if not problems-{'intervening break'}:
        out=values()
        if not ({'E','R'}<=out.keys() or {'E','W'}<=out.keys()):
            problems.add('no E-R or E-W pair')
    return dict(groups=cells,reasons=sorted(problems),sums=out)


def predictions(row):
    """A difference in heads for E-R, in wool units otherwise."""
    if not row['sums']:
        return {}
    totals={k:F(v) for k,v in row['sums'].items()}
    diff={}
    for e in ('E','E0'):
        if e not in totals:
            continue
        for r in ('R','R0'):
            if r in totals:
                diff[e+'='+r]=totals[e]-totals[r]
        for w in ('W','W0'):
            if w in totals:
                diff[e+'=5'+w]=totals[e]/5-totals[w]
    if 'W' in totals and 'E' in totals:
        diff['E=4W']=totals['E']/4-totals['W']
        if 'R' in totals:
            diff['R=5W']=totals['R']/5-totals['W']
            diff['E+R=10W']=(totals['E']+totals['R'])/10-totals['W']
    return diff


def analyze(files):
    ledger={}
    for doc in files['documents']:
        row=equation(doc)
        num=number(doc)
        ledger[num]=dict(layer='primary' if primary(doc) else 'other',**row,
                         differences={k:str(q) for k,q in predictions(row).items()})
    def eligible(doc,group):
        if group=='no_exposure':
            return number(doc) not in REFERENCED
        if group=='primary':
            return primary(doc)
        if group=='other':
            return not primary(doc) and number(doc)!=47
        return number(doc)!=47
    def stats(group):
        dest=defaultdict(set)
        count=0
        for doc in files['documents']:
            if not eligible(doc,group):
                continue
            count+=1
            for full in (False,True):
                suffix='_clean_M' if full else ''
                for w,item,recur in triples(doc,full):
                    dest[(w,item,'all'+suffix)].add(number(doc))
                    if recur:
                        dest[(w,item,'recurrent'+suffix)].add(number(doc))
        counts={}
        for tier in ('strict','allow_intervening_break'):
            checks=defaultdict(dict)
            for doc in files['documents']:
                if not eligible(doc,group):
                    continue
                n=number(doc)
                row=ledger[n]
                if row['reasons'] and (tier=='strict' or row['reasons']!=['intervening break']):
                    continue
                for k,v in row['differences'].items():
                    checks[k][n]=F(v)
            counts[tier]={k:dict(tried=sorted(s),exact=sorted(n for n,v in s.items() if not v),
                                 within=sorted(n for n,v in s.items()
                                               if 'W' in k and abs(v)<=F(1,6)))
                          for k,s in sorted(checks.items())}
        return dict(records=count,labels=[[*k,sorted(d)] for k,d in sorted(dest.items())],**counts)
    return dict(ledger=ledger,**{k:stats(k) for k in ('all','primary','other','no_exposure')})


if __name__=='__main__':
    files=compact(select(Path(sys.argv[1])))
    if len(sys.argv)>2:
        mask.write(Path(sys.argv[2]),files)
    print(json.dumps(analyze(files),ensure_ascii=False,indent=2))
