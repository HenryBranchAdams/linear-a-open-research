"""Check KH Wc mark/count recurrence on tablets. See TRANSFER_PLAN and REVIEW."""
from collections import Counter, defaultdict
import json
import random
import re
import sys
import unicodedata as ud

from kh import R, HERE, csvtext
from kh_score import unmask

# A malformed, visibly interrupted or fractional continuation does not certify
# a whole amount. Newlines are reader segmentation, not physical coordinates.
def span(t):
    return '𐝫' in t[1] or t[3]=='qualified_or_gap'


def physical(k):
    if k=='KH79':
        return 'KH79+89'
    return re.sub(r'(?<=\d)[ab]$','',k)


def candidate(tokens,j):
    if j+1>=len(tokens) or tokens[j+1][1]=='\n':
        return 0,'end'
    z = tokens[j+1]
    if z[3]!='integer':
        return 0,z[3]
    n = sum(int(ud.numeric(c)) for c in z[1])
    if z[2].startswith('[['):
        return n,'cancelled'
    assert n==int(z[2])
    if span(tokens[j]):
        return n,'mark_gap'
    if j+2<len(tokens):
        nxt = tokens[j+2]
        if nxt[3] in ('fraction_group','integer') or (span(nxt) and
            any(0x10740<=ord(c)<=0x1075f for c in nxt[1])):
            return n,'continuation'
    if n<1:
        return n,'zero'
    return n,'indexed'


def census(targets):
    names = set(targets)
    ledger,sites = [],{}
    for k,r in R.items():
        if r['genre']!='Tablet':
            continue
        area = 'KH' if r['site']=='Khania' else 'external'
        s = sites.setdefault(area,dict(faces=[],objects=set(),strict=[],intact=[],loose=[]))
        s['faces'].append(k)
        s['objects'].add(physical(k))
        ts = [t for t in r['tokens'] if t[1]!='𐄁']
        for j,t in enumerate(ts):
            if t[3] in ('delimiter','integer','fraction_group') or not t[1].replace('𐝫',''):
                continue
            n,reason = candidate(ts,j)
            if reason=='indexed':
                s['strict'].append((t[2],n))
                if not r['lacuna_proxy']:
                    s['intact'].append((t[2],n))
            if t[2] in names:
                # The loose census records the opportunity only, ignoring
                # ordering and use of that number elsewhere in the document.
                numbers = sorted({int(x[2]) for x in ts if x[3]=='integer' and x[2].isdecimal()})
                s['loose'].extend((t[2],q) for q in numbers)
                ledger.append([area,k,t[0],t[2],int(span(t)),n or '',reason,
                               int(r['lacuna_proxy']),' '.join(map(str,numbers))])
    assert len(sites['KH']['faces'])==104 and len(sites['KH']['objects'])==101
    return ledger,sites


def demand(data):
    eligible = []
    marks = defaultdict(list)
    markseal = defaultdict(list)
    out = []
    for k,r in data.items():
        if not r['ok']:
            exclusion = 'no complete face'
        elif not r['number']:
            exclusion = 'no exact impressions'
        else:
            exclusion = ''
            n = int(r['number'])
            eligible.append((r['seq'],n))
            marks[r['seq']].append(n)
            if r['seal']:
                markseal[r['seq'],r['seal']].append(n)
        out.append([k,r['seq'],r['number'],r['seal'],exclusion])
    return out,{'individual':eligible,
                'mark':[(m,sum(q)) for m,q in marks.items()],
                'mark_single_cms':[(m,sum(q)) for (m,c),q in markseal.items()]}


def matching(demands,slots):
    # The bipartite graph is a union of complete components, one for
    # each equal mark and integer. Take the smaller multiplicity in each.
    return sum((Counter(demands)&Counter(slots)).values())


def permutations(requests,slots):
    n=10000
    rng = random.Random(622031)
    a,b = zip(*requests)
    available = Counter(slots)
    def count(q):
        x = Counter(zip(a,q))
        return sum(min(x[k],available[k]) for k in x.keys() & available.keys())
    hist = Counter(count(rng.sample(b,len(b))) for _ in range(n))
    return {str(i):hist[i] for i in sorted(hist)}


def run():
    d,_ = unmask()
    out,groups = demand(d)
    all_signs = sorted(set(r['seq'] for r in d.values() if r['ok']))
    ledger,sites = census(all_signs)
    result = {}
    for name,x in sites.items():
        a = dict(faces=len(x['faces']),objects=len(x['objects']),slots=len(x['strict']),
                 slots_on_faces_without_reader_gap=len(x['intact']))
        for model,y in groups.items():
            strict = matching(y,x['strict'])
            intact = matching(y,x['intact'])
            loose = sum(pair in x['loose'] for pair in y)
            a[model] = dict(N=len(y),indexed=strict,intact=intact,
                            loose_opportunities=loose,unassigned=len(y)-strict)
        a['shuffled_individual_index'] = permutations(groups['individual'],x['strict'])
        a['shuffled_individual_intact'] = permutations(groups['individual'],x['intact'])
        result[name] = a
    assert result['KH']['individual']['N']==65
    assert {r[1] for r in ledger if r[0]=='KH'}=={'KH12','KH87'}
    assert all(result['KH'][k]['indexed']==0 for k in groups)
    ledger_fields = ('region','face','index','mark','mark_gap','next_integer','status',
                     'face_gap','integers_on_face')
    for name,text in [('cross_slots.csv',csvtext(ledger_fields,ledger)),
                      ('cross_demands.csv',csvtext(('roundel','mark','number','seal','exclusion'),out)),
                      ('cross_scores.json',json.dumps(result,indent=1)+'\n')]:
        p = HERE/name
        if '--write' in sys.argv:
            p.write_text(text)
        assert p.read_text()==text
    return result


if __name__=='__main__':
    print(run())
