"""Score unchanged masked forecasts, full-corpus diagnostics and post-hoc sets."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import csv
import json
import sys

from kh import HERE, METHODS, call, csvtext, predictions, rows

LOCK = '084340febf9dae9048ea6a89b73e01ba11c0bc3a6b5ebba9cac43929fc424188'
FINE = {
    2036:'d',2037:'d',2038:'d',2039:'d',2040:'b',2041:'c',2042:'a',2043:'a',
    2044:'a',2045:'d',2095:'d',2111:'d',
    2008:'b',2009:'b',2011:'b',2012:'b',2013:'b',2014:'b',2015:'b',
    2016:'b',2017:'b',2018:'b',2019:'a',2022:'b',2023:'b',2024:'b',2079:'b',
}


def unmask():
    path = HERE/'kh_predictions.csv'
    assert path.read_text()==predictions() and sha256(path.read_bytes()).hexdigest()==LOCK
    with path.open() as f:
        forecast = {int(r['object']):r for r in csv.DictReader(f)}
    d = rows(held=True)
    for k,row in d.items():
        s = row['seq']
        assert ((s in ('*164','*411-VS'))==(k in FINE))
        row['fine'] = s+FINE.get(k,'')
    assert set(forecast)=={k for k,r in d.items() if r['subset']=='target'}
    return d,forecast


def score(calls):
    # Pairs of target and forecast. The denominator includes all eligible objects.
    called = [(actual,y) for actual,y in calls if y]
    correct = sum(a==y for a,y in called)
    return [len(calls),len(called),correct,len(called)-correct,len(calls)-len(called)]


def masked(data,forecast):
    keys = [k for k in data if k in forecast and data[k]['ok']]
    assert len(keys)==19
    methods = list(next(iter(forecast.values())).keys())[5:]
    def evaluate(seq,ids):
        return {m:score([(seq(k),forecast[k][m]) for k in ids]) for m in methods}
    eq = lambda k: data[k]['seq']
    primary = evaluate(eq,keys)
    assert primary==evaluate(lambda k:eq(k).split()[0],keys)
    first = evaluate(lambda k:eq(k).split()[0],[k for k in forecast if eq(k)])
    split = {}
    for m in ('seal_mode','seal_alias_mode','hand_strict'):
        split[m] = {}
        for j in ['site_mode','number_mode','hand_strict','near_strict']:
            differing = [k for k in keys if forecast[k][m] and forecast[k][j]
                         and forecast[k][m]!=forecast[k][j]]
            split[m][j] = [differing,sum(forecast[k][m]==eq(k) for k in differing),
                           sum(forecast[k][j]==eq(k) for k in differing)]
    # Collapse repetitions on pre-outcome fields only. Unknown exact counts or
    # unknown seals cannot establish duplicate contexts, so keep them separate.
    grouped = {}
    for k in keys:
        r = data[k]
        group = (r['seal_alias'],r['hand'],r['number']) if r['number'] and r['seal_alias'] else k
        grouped.setdefault(group,k)
    without60 = [k for k in keys if data[k]['hand']!='60']
    return {'principal':primary,'incl_partial_first':first,'first_by_context':evaluate(eq,list(grouped.values())),
            'without_hand_60':evaluate(eq,without60),'different_calls':split}


def loo(data,mode):
    key = 'fine' if mode=='fine' else 'seq'
    pool = [r for r in data.values() if r['ok'] and
            (mode!='unexposed' or r['subset']!='exposed') and
            (mode!='different_hand' or r['hand']) and
            (mode!='omit_uncertain_codes' or r['k'] not in (2063,2066,2070,2095,2102,2124))]
    bymethod = {m:[[],[]] for m in METHODS}
    for r in pool:
        train = [a for a in pool if a!=r and
                 (mode!='different_hand' or a['hand']!=r['hand']) and
                 (mode!='block_neighbors' or abs(a['k']-r['k'])>1)]
        if mode=='dedup':
            uniq = {}
            for a in train:
                group = (a['seal_alias'],a['hand'],a['number'],a['seq']) if a['number'] and a['seal_alias'] else a['k']
                uniq.setdefault(group,a)
            train = list(uniq.values())
        for m in METHODS:
            for group,y in zip(bymethod[m],call(r,train,m,key)):
                group.append((r[key],y))
    return {m:[score(p),score(q)] for m,(p,q) in bymethod.items()}


def set_recovery(data,grouped):
    """Post-hoc only. Condition on eligible targets and their observed labels.

    All distinct choices of positions for each stamp. Count coverage by the
    early repertoire. Include repeated copies as separate physical objects.
    """
    m = 'seal_alias' if grouped else 'seal'
    sets = {}
    for r in data.values():
        if r['ok'] and r['subset']=='train' and r[m]:
            sets.setdefault(r[m],set()).add(r['seq'])
    targets = [r for r in data.values() if r['ok'] and r['subset']=='target' and r[m] in sets]
    observed = sum(r['seq'] in sets[r[m]] for r in targets)
    valid = Counter(r[m] for r in targets)
    ordered = sorted(valid,key=valid.get)
    def ways(ids,remaining,n=0):
        seal = remaining[0]
        for selected in combinations(ids,valid[seal]):
            total = n + sum(targets[i]['seq'] in sets[seal] for i in selected)
            if len(remaining)==1:
                yield total
            else:
                yield from ways(tuple(i for i in ids if i not in selected),remaining[1:],total)
    counts = Counter(ways(tuple(range(len(targets))),ordered))
    return {'scope':dict(valid),'correct':observed,
            'all_allocations':sum(counts.values()),
            'at_least_as_many':sum(c for n,c in counts.items() if n>=observed),
            'histogram':{str(i):counts[i] for i in sorted(counts)}}


def run():
    d, f = unmask()
    tally = masked(d,f)
    assert tally['principal']['seal_mode']==[19,5,2,3,14]
    assert tally['principal']['hand_strict']==[19,3,3,0,16]
    assert tally['principal']['seal_strict']==[19,0,0,0,19]
    tally['loo'] = {mode:loo(d,mode) for mode in
                    ['all','unexposed','fine','different_hand','block_neighbors','dedup','omit_uncertain_codes']}
    tally['posthoc'] = {'single':set_recovery(d,False),'alias':set_recovery(d,True)}
    keys = ('k','subset','seq','ok','fine','hand','seal','seal_alias','number')
    answers = csvtext(keys,[[r[k] for k in keys] for r in d.values()])
    for name,result in [('kh_answers.csv',answers),('kh_scores.json',json.dumps(tally,indent=1)+'\n')]:
        if '--write' in sys.argv:
            (HERE/name).write_text(result)
        assert (HERE/name).read_text()==result
    return tally


if __name__=='__main__':
    t = run()
    print('KH Wc forecasts replayed. Single-number plurality',t['principal']['seal_mode'],
          'N,called,correct,wrong,abstentions')
