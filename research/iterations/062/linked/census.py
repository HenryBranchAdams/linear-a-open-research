"""C062 signed census. No transliterated label comparisons or unmarked restoration."""
import itertools as it
import json
import runpy
from collections import defaultdict, Counter
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
m = runpy.run_path(str(HERE.parents[1] / '049/reader/read.py'))
D = {k:v for k,v in m['d'].items() if k != 'KH105' and v['support']=='Tablet'}
site = {k:m['fields'][k][0] for k in D}
OPS = {x for e in D.values() for x,z in zip(e['words'],e['transliteratedWords'])
       if z in {'KU-RO','KI-RO','PO-TO-KU-RO','KI'} and m['sign'](x)}
F = {'':0,'𐝆':Q(1,2),'𐝃':Q(1,4),'𐝕':Q(3,4)}
GAP = '𐝫'


def carrier(k):
    if k == 'KH79': return 'KH79+89'
    if k.startswith('HTW231'): return 'HTW231'
    if k.startswith('HT154j'): return 'HT154j'
    if k.startswith('HT154'): return k
    if k[:-1]+'a' in D and k[-1] in 'abcd': return k[:-1]
    if k == 'MA1c': return 'MA1'
    if k.startswith('GO2'): return 'GO2'
    return k


def extract(k):
    w = D[k]['words']
    s = D[k]['transliteratedWords']
    seq = [j for j,x in enumerate(w) if not m['sep'](x)]
    for p,i in enumerate(seq):
        x = w[i].strip(GAP)
        if not m['sign'](x) or (len(x)<2 and x not in OPS):
            continue
        row = dict(face=k,position=i,group=x,name=s[i],kind='operator' if x in OPS
                   else ('broken' if x!=w[i] else 'intact'),start=p,
                   next=w[seq[p+1]] if p+1<len(seq) else None)
        q = p+1
        item = None
        if q<len(seq) and m['sign'](w[seq[q]]):
            item = w[seq[q]]
            q += 1
        if q<len(seq):
            raw = w[seq[q]]
            n = raw.strip(GAP)
            if m['whole'](n) or m['frac'](n):
                whole = m['num'](n) if m['whole'](n) else 0
                tail = '' if whole else n
                cut = GAP in raw
                while q+1<len(seq) and m['frac'](w[seq[q+1]]):
                    q += 1
                    tail += w[seq[q]].strip(GAP)
                    cut |= GAP in w[seq[q]]
                value = str(whole + F[tail]) if tail in F else None
                row.update(item=item,amount=[whole,tail],value=value,end=q,
                           amount_cut=cut,follow=w[seq[q+1]] if q+1<len(seq) else None)
        yield row


def alignment(a,b):
    matches = [(i,j) for i,r in enumerate(a) for j,s in enumerate(b) if r['group']==s['group']]
    ok = []
    # Each position can be used once. Include repeated spellings as separate assignments.
    for n in range(min(len(a),len(b)),0,-1):
        for z in it.combinations(matches,n):
            if all(i<u and j<v for (i,j),(u,v) in zip(z,z[1:])):
                ok.append([[a[i],b[j]] for i,j in z])
        if ok:
            return ok
    return []


def score(group):
    rows = [[a['position'],b['position']] for a,b in group]
    eq = [a['amount']==b['amount'] for a,b in group]
    ab = [(a['value'],b['value']) for a,b in group]
    valid = all(x and y for x,y in ab)
    rates = [str(Q(x)/Q(y)) for x,y in ab] if valid else []
    return dict(positions=rows,names=[a['name'] for a,b in group],equal=eq,
                ratio=rates,constant=bool(rates and len(set(rates))==1),
                varying=valid and len({x for x,y in ab})>1 and len({y for x,y in ab})>1,
                extrapolated=sum(a['amount_cut'] or b['amount_cut'] for a,b in group))


def compare(a,b):
    keys = sorted({r['group'] for r in a}&{r['group'] for r in b})
    if not keys:
        return None
    exact = sorted({(r['group'],r['item']) for r in a if r['item']} &
                   {(r['group'],r['item']) for r in b if r['item']})
    if len(keys)==1 and not exact:
        return None
    x = [r for r in a if r['group'] in keys]
    y = [r for r in b if r['group'] in keys]
    assignments = [list(it.product([r for r in x if r['group']==k],
                                   [r for r in y if r['group']==k])) for k in keys]
    scores = []
    for pairs in it.product(*assignments):
        t = score(pairs)
        shuffled = [score(list(zip((a for a,b in pairs),perm))) for perm in
                    it.permutations(b for a,b in pairs)]
        t.update(perm_n=len(shuffled),perm_const=sum(h['constant'] for h in shuffled),
                 perm_exact=sum(all(h['equal']) for h in shuffled))
        scores.append(t)
    return dict(keys=keys,exact=exact,full=scores,lcs=[score(z) for z in alignment(x,y)])


def direct(k,all_rows):
    direct = [x for x in all_rows if x['kind']=='intact' and 'amount' in x
              and not x['amount_cut'] and not x['item'] and x['follow']!='≈']
    blocks = []
    for r in direct:
        if not blocks or blocks[-1][-1]['end']+1!=r['start']:
            blocks.append([])
        blocks[-1].append(r)
    for block in blocks:
        if len({x['group'] for x in block})<4:
            continue
        eq = [block[0]['amount']==x['amount'] for x in block[1:]]
        yield dict(face=k,positions=[x['position'] for x in block],
                   initial=block[0]['amount'],hits=sum(eq),n=len(eq),all=all(eq),
                   gap_face=any(map(m['gap'],D[k]['words'])))


def run():
    rows = {k:list(extract(k)) for k in D}
    eligible = {k:[r for r in rr if r['kind']=='intact' and 'amount' in r] for k,rr in rows.items()}
    by_site = defaultdict(list)
    for k in D:
        by_site[site[k]].append(k)
    faces = {}
    objs = {}
    triples = []
    for f in by_site.values():
        carriers = defaultdict(list)
        for k in f:
            carriers[carrier(k)].extend(eligible[k])
        for a,b in it.combinations(f,2):
            comp = compare(eligible[a],eligible[b])
            if comp:
                faces[a+'|'+b] = dict(dependent=carrier(a)==carrier(b),
                                     erased='HT86b' in (a,b),**comp)
        by_obj = {k:{r['group'] for r in v} for k,v in carriers.items() if len(v)>=2}
        for a,b in it.combinations(carriers,2):
            keys = sorted({r['group'] for r in carriers[a]}&{r['group'] for r in carriers[b]})
            if len(keys)>=2:
                objs[a+'|'+b] = keys
        for a,b,c in it.combinations(by_obj,3):
            keys = sorted(by_obj[a]&by_obj[b]&by_obj[c])
            if len(keys)>=2:
                triples.append([[a,b,c],keys])
    targets = set().union(*objs.values())
    repeated = Counter((site[r['face']],r['group']) for v in rows.values() for r in v)
    repeats = [r for k,v in rows.items() for r in v if r['kind']=='operator' or
               r['group'] in targets or repeated[site[k],r['group']]>1]
    runs = [b for k,v in rows.items() for b in direct(k,v)]
    return dict(n_faces=len(D),n_carriers=len(set(map(carrier,D))),
                n_face_pairs=sum(len(f)*(len(f)-1)//2 for f in by_site.values()),
                runs=runs,faces=faces,carriers=objs,triples=triples,
                rows=repeats,meta={k:[site[k],m['fields'][k][1],carrier(k)] for k in D if rows[k]})


if __name__=='__main__':
    out = run()
    print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
