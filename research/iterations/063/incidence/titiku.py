"""Exact and interior TI-TI-KU controls, including standalone and final NI."""
from collections import Counter,defaultdict
import json
from aline import C,label,signs,HERE
from ritual import candidates,words

NI='𐘝'
TITIKU='𐘠𐘠𐙂'


def position(seq,n):
    after=seq[n+1] if n+1<len(seq) else None
    before=seq[n-1] if n else None
    cell=seq[n+1:]
    stop=next((i for i,t in enumerate(cell) if t[1]=='\n'),len(cell))
    rest=cell[:stop]
    follows=any(C['amount'](t[1]) for t in rest)
    return dict(initial=n==0,terminal=after is None,
                follows_divider=bool(before and before[1]==C['DOT']),
                followed_by_divider=bool(after and after[1]==C['DOT']),
                direct_amount=bool(after and C['amount'](after[1])),
                later_amount=follows,heading=not follows and n==0,
                immediate=after[1] if after else None)


def stats(rows):
    return dict(tokens=len(rows),carriers=len({C['carrier'](r['face']) for r in rows}),
                **{k:sum(r[k] for r in rows) for k in ('initial','terminal','follows_divider',
                  'followed_by_divider','direct_amount','later_amount','heading')})


def result(data):
    index=candidates()
    others={g for tab,clean,k,n,g,raw in words(data)
            if not tab and clean and g in index and index[g]-{C['carrier'](k)}}
    entries=[]
    extensions=[]
    ni=[]
    for key,d in data.items():
        seq=d['tokens']
        obj=C['carrier'](key)
        for n,t in enumerate(seq):
            if not label(t):
                continue
            w=t[1]
            if w in others:
                entries.append(dict(face=key,position=n,glyphs=w,reading=t[2],source=d['source'],
                               tablet=d['genre']=='Tablet',**position(seq,n)))
            if w[1:-1] in others:
                extensions.append(dict(face=key,position=n,glyphs=w,reading=t[2],source=d['source'],
                                  interior=signs(w[1:-1]),**position(seq,n)))
            if key.startswith('HT') and d['genre']=='Tablet' and w.endswith(NI):
                ni.append(dict(face=key,position=n,glyphs=w,reading=t[2],source=d['source'],
                          standalone=w==NI,**position(seq,n)))
    sets={}
    for label0,rows in [('bare',entries),('include_extended',entries+extensions),
                        ('other_bare',[r for r in entries if r['glyphs']!=TITIKU]),
                        ('tablet',[r for r in entries if r['tablet']]),
                        ('non_tablet',[r for r in entries if not r['tablet']]),
                        ('standalone_ni',[r for r in ni if r['standalone']]),
                        ('final_ni',[r for r in ni if not r['standalone']])]:
        sets[label0]=stats(rows)
    # Treat NI as separate on HT 96a.5 under Younger and on HT 99b
    # under the Montecchi overlay in C061. No other tokenization changed.
    split={('HT96a',29),('HT99b',0)}
    assert len([r for r in ni if (r['face'],r['position']) in split])==2
    separate=lambda r:r['standalone'] or (r['face'],r['position']) in split
    sets['ni_overlay_standalone']=stats([r if r['standalone'] else
        {**r,'initial':False,'follows_divider':False} for r in ni if separate(r)])
    sets['ni_overlay_final']=stats([r for r in ni if not separate(r)])
    sets['exclude_PA_TA_NE']=stats([r for r in entries if r['glyphs']!='𐘂𐘳𐘗'])
    return dict(types=sorted(map(signs,others)),classes=sets,entries=entries,
                extensions=extensions,NI=ni)


if __name__=='__main__':
    print(json.dumps(result(C['reader']()),ensure_ascii=False,indent=1))
