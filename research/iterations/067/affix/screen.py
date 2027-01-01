"""Incidence and transfer checks for terminal AB 09 (SE), without phonetic matching."""
from pathlib import Path
from collections import Counter, defaultdict
from math import comb
from fractions import Fraction as Q
import json
import runpy
import sys
HERE=Path(__file__).resolve().parent
IT=HERE.parents[1]
sys.path.insert(0,str(IT/'062/linked'))
from census import carrier
m=runpy.run_path(str(IT/'049/reader/read.py'))
D={k:r for k,r in m['d'].items() if k!='KH105'}
SIG=IT.parent/'base/corpus/sigla_sequences_2026-09-07.json'
SE='𐘈'
A='𐘇'
DU='𐘬'
G='𐝫'
sign=m['sign']
sep=m['sep']
frac=m['frac']
whole=m['whole']
def tokens():
    for key,rec in D.items():
        names=rec['transliteratedWords']
        seq=[(j,x) for j,x in enumerate(rec['words']) if not sep(x)]
        for i,(j,x) in enumerate(seq):
            raw=x.strip(G)
            if not sign(raw) or (len(raw)<2 and raw!=SE):
                continue
            site,hand,ref=m['fields'][key][:3]
            r=dict(face=key,object=carrier(key),support=rec['support'],site=site,hand=hand,
                   offset=j,word=raw,id=names[j],cut=raw!=x,terminal=raw.endswith(SE),
                   loose=raw==SE,before=seq[i-1][1] if i else None)
            chain=[]
            count=None
            tail=''
            state='edge'
            for p in range(i+1,len(seq)):
                k,y=seq[p]
                z=y.strip(G)
                if y!=z:
                    state='broken'
                    break
                if sign(z):
                    chain.append(z)
                    continue
                if whole(z) or frac(z):
                    count=m['num'](z) if whole(z) else 0
                    if not whole(z): tail=z
                    end=p
                    while end+1<len(seq) and frac(seq[end+1][1]):
                        end+=1
                        tail+=seq[end][1]
                    if G in tail:
                        state='broken'
                        break
                    state='direct' if not chain else ('single' if len(chain)==1 and len(chain[0])==1 else 'chain')
                    break
                state='rule' if y=='—' else 'unknown'
                break
            test=None if state in {'broken','unknown','edge'} else state in {'direct','single'}
            narrow=None if test is None else state=='direct' and count in (1,2) and not tail
            r.update(chain=chain,amount=count,tail=tail,state=state,broad=test,narrow=narrow)
            yield r


def sigla():
    out=[]
    for d in json.loads(SIG.read_text())['documents']:
        k=d['document_face'].replace(' ','')
        if k=='KH105':
            continue
        for u in d['sequences']:
            if SE not in u['form'] and 'SE' not in u['signs']:
                continue
            signs=u['signs']
            out.append(dict(face=k,form=u['form'],signs=signs,
                        offset=u['sequence_index_zero_based'],
                        terminal=signs[-1]=='SE',
                        sure=all(c=='sure-reading' for c in u['reading_classes']) and
                             not any(c in u['form'] for c in '[]?')))
    return out


def overview(table):
    seen=defaultdict(list)
    for row in table:
        if len(row['word'])>=2 and not row['cut']:
            seen[row['word']].append(row)
    records={}
    for sig in {x[-1] for x in seen}:
        group=[r for w in seen if w[-1]==sig for r in seen[w]]
        records[sig]=dict(n=len(group),objects=len({r['object'] for r in group}),
                          types=len({r['word'] for r in group}),summary=Counter(r['state'] for r in group))
    pairs=[]
    for name in sorted(seen):
        if len(name)<3:
            continue
        for label,base,affix in (('end',name[:-1],name[-1]),('start',name[1:],name[0]),
                                 ('infix',name[0]+name[2:],name[1])):
            if base not in seen:
                continue
            joined=dict(base=base,long=name,short=seen[base][0]['id'],extended=seen[name][0]['id'],
                        axis=label,sign=affix)
            def rows(z):
                return [[r['face'],r['offset'],r['state'],r['amount'],r['tail']] for r in seen[z]]
            joined.update(base_slots=rows(base),long_slots=rows(name))
            pairs.append(joined)
    return dict(signs={s:records[s] for s in sorted(records)},alternants=pairs)


def distribution(n,t,k):
    # Conditional on a FIXED global shorter-form dictionary.
    return {j:Q(comb(t,j)*comb(n-t,k-j),comb(n,k))
            for j in range(max(0,k-n+t),min(t,k)+1)}


def terminal_control(table):
    words={r['word'] for r in table if not r['cut'] and len(r['word'])>=2}
    strata=defaultdict(set)
    for r in table:
        if not r['cut'] and len(r['word'])>=3:
            strata[(r['site'],len(r['word']))].add(r['word'])
    result={}
    for letter in sorted({w[-1] for w in words if len(w)>=3}):
        hist=Counter({0:Q(1)})
        found=0
        expected=Q(0)
        cases=[]
        for (site,length),v in sorted(strata.items()):
            n=len(v)
            k=sum(w[-1]==letter for w in v)
            if not k:
                continue
            t=sum(w[:-1] in words for w in v)
            a=sum(w[-1]==letter and w[:-1] in words for w in v)
            cases.append([site,length,n,t,k,a])
            found+=a
            expected+=Q(k*t,n)
            next_hist=Counter()
            for here,p in distribution(n,t,k).items():
                for old,q in hist.items():
                    next_hist[old+here]+=p*q
            hist=next_hist
        assert sum(hist.values())==1 and sum(i*p for i,p in hist.items())==expected
        result[letter]=dict(observed=found,expected=str(expected),tail=str(sum(p for i,p in hist.items() if i>=found)),
                            strata=cases)
    return result


def matches(rows):
    clean=[r for r in rows if not r['cut'] and len(r['word'])>=2]
    eligible=[r for r in clean if r['broad'] is not None]
    trials=[]
    for r in eligible:
        if not r['terminal']: continue
        ref=[s for s in eligible if s['face']==r['face'] and s['offset']!=r['offset']]
        comp={rule:[s for s in ref if keep(s)] for rule,keep in [
             ('same_length',lambda s:len(s['word'])==len(r['word'])),
             ('longer',lambda s:len(s['word'])>=3),('any',lambda s:True)]}
        near=min(ref,key=lambda s:(abs(r['offset']-s['offset']),s['offset']),default=None)
        trials.append(dict(face=r['face'],word=r['word'],id=r['id'],offset=r['offset'],
                           broad=r['broad'],narrow=r['narrow'],
                           closest=(None if near is None else [near['id'],near['state']]),
                           compared={k:[len(v),sum(u['broad'] for u in v),sum(u['narrow'] for u in v)]
                                     for k,v in comp.items()}))
    return trials


def study():
    data=list(tokens())
    tablets=[r for r in data if r['support']=='Tablet']
    bases={r['word'][:-1] for r in data if r['terminal'] and len(r['word'])>=3}
    ledger=[r for r in data if SE in r['word'] or r['word'] in bases]
    return dict(ledger=ledger,sigla=sigla(),matches=matches(tablets),
                all=overview(data),tablets=overview(tablets),
                controls=dict(all=terminal_control(data),tablets=terminal_control(tablets)))


if __name__=='__main__':
    print(json.dumps(study(),ensure_ascii=False,separators=(',',':')))
