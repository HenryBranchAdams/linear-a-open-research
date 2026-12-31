"""Mask Theban vocabulary, then compare fixed carrier, hand and animal classes."""
from collections import Counter
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
with (HERE/'wu_carriers.csv').open() as f:
    ALL = list(csv.DictReader(f))
TH = {int(r['object'].split()[-1]):r for r in ALL if r['object'].startswith('TH Wu')}
DEP = {i:r for i,r in TH.items() if r['deposit']=='Odos Oidipodos'}
assert set(DEP)==set(range(44,100)) and set(TH)-set(DEP)=={429,430,431}
for r in TH.values():
    r['role'] = {'o-pa':'O','qe-te-o':'Q','qe-te-a2':'Q'}.get(r['term'],'')
    r['present'] = '+' if r['term'] else '-'
    r['typed'] = r['role'] or r['term']
    r['hand'] = '' if '?' in r['scribe'] else r['scribe']
    r['tentative'] = r['scribe'].rstrip('?')
    r['known_sex'] = '' if r['sex']=='x' else r['sex']
    r['pair'] = r['product']+r['sex'] if r['known_sex'] and r['product'] else ''
    r['ancillary'] = ('a-ko-ra' if r['context']=='a-ko-ra' else
                      'te-qa-de' if r['context']=='te-qa-de' else
                      '*171 30' if '*171 30' in r['context'] else '')
FEATURES = ('seal','hand','tentative','product','known_sex','pair','ancillary')


def loo(data,key,f,block=None):
    trials = []
    for i,r in data.items():
        ys = [x[key] for j,x in data.items() if j!=i and r[f] and x[f]==r[f] and
              (not block or (r[block] and x[block] and x[block]!=r[block]))]
        counts = Counter(ys).most_common()
        strict = counts[0][0] if len(counts)==1 else ''
        modal = counts[0][0] if counts and (len(counts)==1 or counts[0][1]>counts[1][1]) else ''
        trials.append((i,r[key],strict,modal,len(counts)))
    return trials


def summary(data,key):
    def score(trials):
        ans = {}
        for z,n in enumerate(('strict','mode'),2):
            hit = sum(t[z]==t[1] for t in trials)
            fail = [t[0] for t in trials if t[z] and t[z]!=t[1]]
            ans[n] = [hit,len(fail),len(trials)-hit-len(fail)]
            ans[n+'_errors'] = fail
        ans['mixed'] = sum(t[-1]>1 for t in trials)
        return ans
    out = {f:score(loo(data,key,f)) for f in FEATURES}
    for f,g in (('seal','hand'),('seal','product'),('hand','seal')):
        out[f+'_different_'+g] = score(loo(data,key,f,g))
    return {'N':len(data),'frequency':dict(Counter(r[key] for r in data.values())),'scores':out}


def randomize(data):
    """Count assignments tying or beating the number correct in strict LOO."""
    ids = list(data)
    os = tuple(i for i in ids if data[i]['role']=='O')
    def control(idx,c):
        return Counter((data[i]['product'] if c=='product' else data[i]['hand'] or '?') for i in idx)
    target = {c:control(os,c) for c in ('product','hand')}
    def groups(feature):
        groups = {}
        for i in ids:
            v = data[i][feature]
            if v:
                groups.setdefault(v,set()).add(i)
        return [g for g in groups.values() if len(g)>1]
    stamp,hand = groups('seal'),groups('hand')
    def score(groups,a):
        return sum(len(g) for g in groups if g<=a or not g&a)
    obs = score(stamp,set(os))
    assert obs==sum(t[2]==t[1] for t in loo(data,'role','seal'))
    counts = {k:[0,0,0] for k in ['all','product','hand','product+hand']}
    for x in combinations(ids,len(os)):
        a = set(x)
        s,h = score(stamp,a),score(hand,a)
        product = control(x,'product')==target['product']
        scribes = control(x,'hand')==target['hand']
        for key,valid in zip(counts,(True,product,scribes,product and scribes)):
            if valid:
                counts[key][0] += 1
                counts[key][1] += int(s>=obs)
                counts[key][2] += int(s>=obs and h>=score(hand,set(os)))
    return counts


def run():
    assert len(ALL)==129
    sites = {}
    for r in ALL:
        site = r['object'].split()[0]
        scope = site if 'nodule, sealed' in r['support'] else 'other_support'
        c = sites.setdefault(scope,[0,0,0])
        c[0] += 1
        if r['term']:
            c[1] += 1
            c[2] += int(r['term_dot']=='0')
    assert sum(c[0] for k,c in sites.items() if k!='other_support')==116
    assert sites['other_support']==[13,0,0]
    assert sum(c[1] for c in sites.values())==29
    marked = {i:r for i,r in DEP.items() if r['typed']}
    contrast = {i:r for i,r in DEP.items() if r['role']}
    complete = {i:r for i,r in DEP.items() if not r['breaks'] and r['dot']=='0'}
    good = {i:r for i,r in contrast.items() if r['term_dot']=='0'}
    no53 = {i:r for i,r in DEP.items() if i!=53}
    assert len(marked)==16 and set(contrast)-set(good)=={53}
    assert {i for i,r in DEP.items() if r['term']=='po-ro-e-ko-to'}=={67,92}
    assert {i for i,r in DEP.items() if r['term']=='qe-te-a2'}=={51,65,96}
    assert all((r['context']=='te-qa-de')==(r['term']=='qe-te-a2') for r in DEP.values())
    assert DEP[89]['term']=='a-pu-do-ke' and DEP[89]['seal']==DEP[51]['seal']=='D'
    assert {i for i,r in DEP.items() if r['seal']=='C'}=={46,56,58,76,88}
    result = {'sites':sites,
              'binary':summary(contrast,'role'),'binary_clear':summary(good,'role'),
              'four_types':summary(marked,'typed'),'any':summary(DEP,'present'),
              'any_no53':summary(no53,'present'),'any_intact':summary(complete,'present'),
              'any_59':summary(TH,'present'),
              'assignments':randomize(contrast),'assignments_clear':randomize(good)}
    assert result['assignments']['all'][0]==1716
    path = HERE/'wu_scores.json'
    if '--write' in sys.argv:
        path.write_text(json.dumps(result,indent=1,ensure_ascii=False)+'\n')
    assert json.loads(path.read_text())==result
    return result


if __name__=='__main__':
    result = run()
    print('Wu, all O/Q',result['binary']['scores']['seal']['strict'],
          'correct, errors and abstentions. Randomizations',result['assignments'])
