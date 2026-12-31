"""Custodian supplement using Greek keys. This is not the masked analyst's test."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import sys
from mask import prepare, selected

AGES = ('pa','pe','o')
OVIS = ('OVIS:m','OVIS:f','OVIS','OVIS:x','OVIS:')
CENSUS = ('Da','Db','Dc','Dd','De','Df','Dg')


def plain(doc,key,wide):
    side = []
    for line in doc['lines']:
        if line['line'].startswith(('v.','lat.')):
            break
        for t in line['tokens']:
            if wide and t['t']=='gap' and t['v'] in ('[',']'):
                # Wide sensitivity accepts local edge damage, never inserted or erased.
                continue
            typ, val = t['t'], key.get(t['v'],t['v'])
            if t['flags'] and (not wide or set(t['flags'])&{'erased','restored','inserted'}):
                typ = 'excluded'
            side.append((typ,val))
        side.append(('line',''))
    return side


def test(files, fold, wide=False):
    symbols = files['key']['symbols']
    refs = files['key']['documents']
    seen = {reg:defaultdict(set) for reg in ('census','Dk','Ak')}
    doubled = {reg:defaultdict(set) for reg in seen}
    relaxed = {reg:defaultdict(set) for reg in seen}
    amounts = defaultdict(dict)
    wool = {}
    for doc in files[fold]['documents']:
        ref = refs[doc['id']]
        name = ref['heading']
        reg = 'census' if ref['group'] in CENSUS else ref['group']
        side = plain(doc,symbols,wide)
        def group(i,types):
            return i>=0 and [v[0] for v in side[i:i+len(types)]] == types
        def prev(i):
            while i>=0 and side[i][0] in ('divider','line'):
                i -= 1
            return i
        for i in range(len(side)-2):
            if not group(i,['word','item','number']):
                continue
            w,resource,num = [pair[1] for pair in side[i:i+3]]
            seen[reg][(w,resource)].add(name)
            if w in AGES and reg=='census' and resource in OVIS:
                amounts[w].setdefault(name,[]).append(num)
            p = prev(i-1)
            if not group(p-1,['item','number']) or side[p-1][1]!=resource:
                continue
            relaxed[reg][(w,resource)].add(name)
            if not group(p-2,['word']):
                doubled[reg][(w,resource)].add(name)
            s = prev(p-2)
            if (reg=='Dk' and w=='o' and resource=='LANA' and
                    group(s-1,['item','number']) and side[s-1][1] in OVIS and
                    not group(i+3,['unit']) and not group(i+3,['number'])):
                assert name not in wool
                wool[name] = [side[s][1],side[p][1],num]
    counts = {w:[len(d),sum(len(ns) for ns in d.values()),
                 sum(n%10==0 for ns in d.values() for n in ns)]
              for w,d in sorted(amounts.items())}
    candidates = {pair:ids for pair,ids in seen['census'].items() if len(ids)>=(3 if fold=='development' else 2)}
    def screen(groups):
        ans = []
        for (word,resource),src in sorted(candidates.items()):
            for reg in ('Dk','Ak'):
                for (other,target),dest in sorted(groups[reg].items()):
                    if other==word and target!=resource:
                        ans.append([word,resource,len(src),reg,target,len(dest)])
        return ans
    inventories = {reg:[[word,resource,len(ids)] for (word,resource),ids in sorted(groups.items())]
                   for reg,groups in doubled.items() if reg!='census'}
    pairings = Counter()
    for own,(n,a,b) in wool.items():
        pairings['tested']+=1
        pairings['sum']+=int(n==4*(a+b))
        pairings['present']+=int(n==4*a)
        pairings['status']+=int(n==4*b)
        pairings['difference']+=int(n==4*(a-b))
        pairings['opposite']+=int(n==4*(b-a))
        for other,(m,x,y) in wool.items():
            if own==other:
                continue
            pairings['other']+=1
            pairings['other_sum']+=int(n==4*(x+y))
            pairings['other_status']+=int(n==4*(a+y))
            pairings['other_present']+=int(n==4*(x+b))
    return dict(source_candidates=[[word,resource,len(ids)] for (word,resource),ids in sorted(candidates.items())],
                paired=inventories,strict=screen(doubled),relaxed=screen(relaxed),counts=counts,
                wool=wool, pairings=dict(pairings))


def run(files):
    return {fold:{'narrow':test(files,fold),'wide':test(files,fold,True)}
            for fold in ('development','test')}


if __name__=='__main__':
    print(json.dumps(run(prepare(selected(Path(sys.argv[1])))),indent=2,ensure_ascii=False))
