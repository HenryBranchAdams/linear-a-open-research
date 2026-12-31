"""A incidence challenge. Keep written amounts and trailing marks separate."""
from collections import Counter,defaultdict
from pathlib import Path
import csv
import json
import runpy
import unicodedata as ud

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
C=runpy.run_path(str(ROOT/'061/corpus.py'))
SEEDS=('HT88','HT117a','HT94b')


def name(g):
    n=ud.name(g,'').split()
    return n[3] if len(n)>=4 and n[0:3]==['LINEAR','A','SIGN'] else g


def signs(g):
    return ' '.join(map(name,g))


def label(t):
    n,g,w,k,l=t
    return bool(g) and k!='qualified_or_gap' and all(0x10600<=ord(c)<0x10740 for c in g)


def categorical(rest):
    # The rows are the reader's economic cells, not lines physically ruled on clay.
    glyphs=''.join(t[1] for t in rest)
    amount=lambda c:0x10107<=ord(c)<=0x10133 or 0x10740<=ord(c)<=0x1075f
    if C['GAP'] in glyphs or any(t[3]=='qualified_or_gap' for t in rest):
        return 'damaged_amount' if any(map(amount,glyphs)) else 'damaged_other'
    if not rest:
        return 'end_cell'
    if len(rest)==1 and rest[0][3]=='integer':
        return 'one' if glyphs=='𐄇' else 'higher_integer'
    if all(map(amount,glyphs)):
        return ('fraction_sign' if any(0x10740<=ord(c)<=0x1075f for c in glyphs)
                else 'several_integers')
    if (label(rest[0]) and len(rest[0][1])==1 and len(rest)>1 and
            all(map(amount,''.join(t[1] for t in rest[1:])))):
        return 'single_sign_and_amount'
    return 'other'


def rows(data):
    out=[]
    for f,d in data.items():
        if d['genre']!='Tablet':
            continue
        seq=d['tokens']
        for i,t in enumerate(seq):
            if len(t[1])<2 or not label(t):
                continue
            nextrow=next((k for k in range(i+1,len(seq)) if seq[k][1]=='\n'),len(seq))
            rest=seq[i+1:nextrow]
            before=seq[i-1][1] if i else '\n'
            out.append(dict(id=f,object=C['carrier'](f),pos=i,signs=signs(t[1]),glyphs=t[1],
                            reading=t[2],initial=before=='\n',tail=[s[1] for s in rest],
                            role=categorical(rest),hand=d['hand_index'] or '',source=d['source']))
    with (ROOT/'055/names/shapes.tsv').open(encoding='utf8') as file:
        table={(r['id'],int(r['pos']),r['signs']) for r in csv.DictReader(file,delimiter='\t')
               if r['object']=='Tablet'}
    assert table=={(r['id'],r['pos'],r['signs']) for r in out if len(r['glyphs'])>=3}
    return out


def scopes(data):
    within={}
    for face in SEEDS:
        cells=data[face]['tokens']
        start=next(i for i,g,*_ in cells if g==C['KIR'])
        end=next(i for i,g,*_ in cells if i>start and g==C['KUR'])
        within[face]=range(start+1,end)
    return within


def baseline(observations,codes,targets,n):
    pool=[r for r in observations if r['id'].startswith('HT') and len(r['glyphs'])>=n
          and r['role'] in codes]
    index=defaultdict(set)
    for r in pool:
        index[r['glyphs']].add(r['object'])
    test=[r for r in observations if index.get(r['glyphs'],set())-{r['object']}]
    target=[r for r in test if r['glyphs'] in targets]
    def score(rows):
        return dict(groups=len({r['glyphs'] for r in rows}),
                    objects=len({r['object'] for r in rows}),tokens=len(rows),
                    distribution=dict(sorted(Counter(r['role'] for r in rows).items())))
    return dict(eligible=score(pool),follow=score(test),in_seed_groups=score(target),
                outside_seed_groups=score([r for r in test if r['glyphs'] not in targets]))


def score(observations,scope,n):
    seed=[r for r in observations if r['pos'] in scope.get(r['id'],()) and len(r['glyphs'])>=n]
    targets={r['glyphs'] for r in seed}
    entries=[r for r in observations if r['glyphs'] in targets]
    by_type={}
    for w in sorted(targets):
        refs=[r for r in seed if r['glyphs']==w]
        test=[r for r in entries if r['glyphs']==w and any(r['object']!=s['object'] for s in refs)]
        by_type[signs(w)]=dict(seeds=[r['id'] for r in refs],new=[[r['id'],r['pos'],r['role']] for r in test])
    return dict(entries=entries,types=by_type,
                one=baseline(observations,{'one'},targets,n),
                integer=baseline(observations,{'one','higher_integer'},targets,n))


def transfer(observations,scope):
    # Report the strong and weak readings separately. Count one comparison
    # per outside position, collapsing cases chosen by two different seeds.
    groups=[]
    for minimum in (3,2):
        src=[r for r in observations if r['pos'] in scope.get(r['id'],())
             and len(r['glyphs'])>=minimum and r['role']=='one']
        tests=[r for r in observations if any(q['glyphs']==r['glyphs'] and
               q['object']!=r['object'] for q in src)]
        external=[r for r in tests if r['id'] not in scope]
        lookup=[r for r in external if r['id']!='HT86b' and
                (r['id'],r['pos'])!=('HT122a',37)]
        def count(rows):
            return dict(types=len({r['glyphs'] for r in rows}),
                        carriers=len({r['object'] for r in rows}),n=len(rows),
                        observed=dict(sorted(Counter(r['role'] for r in rows).items())))
        groups.append(dict(minimum=minimum,seed=count(src),other=count(tests),
                           outside_all_three=count(external),
                           outside_without_HT86b_or_HT122a_PA=count(lookup)))
    return groups


def result():
    data=C['reader']()
    observations=rows(data)
    scope=scopes(data)
    sites={s:{r['glyphs'] for r in observations if r['id'].startswith(s) and len(r['glyphs'])>=3}
           for s in ('HT','ZA')}
    shared=sites['HT']&sites['ZA']
    path=shared|{r['glyphs'] for r in observations if r['reading'] in ('DA-I-PI-TA','DU-RE-ZA-SE')}
    return dict(transfer=transfer(observations,scope),site_types={k:len(v) for k,v in sites.items()},
                shared=sorted(map(signs,shared)),
                path=[r for r in observations if r['glyphs'] in path],
                main=score(observations,scope,3),including_two=score(observations,scope,2))


if __name__=='__main__':
    print(json.dumps(result(),ensure_ascii=False,indent=1))
