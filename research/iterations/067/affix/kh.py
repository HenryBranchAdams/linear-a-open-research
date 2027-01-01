"""Does one changed final sign preserve the written item across KH tablets?"""
from screen import D,G,sign,sep,frac,whole,m,carrier
from itertools import combinations
from collections import Counter
import json

U='𐘉𐘳𐘚'
A624='𐜙'
J='𐝆'


def events():
    for k,r in D.items():
        if r['support']!='Tablet' or not k.startswith('KH'):continue
        w=r['words']
        seq=[(j,x) for j,x in enumerate(w) if not sep(x)]
        for p,(j,x) in enumerate(seq):
            g=x.strip(G)
            if not sign(g) or len(g)<2: continue
            nx=seq[p+1][1] if p+1<len(seq) else ''
            y=nx.strip(G)
            neighbor=r['transliteratedWords'][seq[p+1][0]] if p+1<len(seq) else ''
            if nx.startswith(G) or x.endswith(G) or not y: state='gap'
            elif sign(y) and len(y)==1:state='singleton'
            elif sign(y):state='other'
            elif whole(y) or frac(y):state='direct'
            else:state='mark'
            yield dict(face=k,object=carrier(k),hand=m['fields'][k][1],index=j,word=g,
                       name=r['transliteratedWords'][j],cut=g!=x,state=state,
                       item=y if state=='singleton' else '',shown=neighbor,
                       next_cut=nx!=y,after=w[j+1:j+6] if U in g else [])


def run():
    rows=list(events())
    controls={}
    for minimum in (2,3,4):
        for intact in (False,True):
            sample=[r for r in rows if len(r['word'])>=minimum and (not intact or not r['cut'])
                    and r['state'] in ('direct','singleton','other') and r['object']!='KH7']
            items=[r for r in sample if r['state']=='singleton']
            hits=[r for r in items if r['item']==A624]
            marked=[r for r in items if r['shown'].strip('[]').startswith('CYP+')]
            controls[f'{minimum}_'+('intact' if intact else 'including_left_loss')]=dict(
              n=len(sample),singletons=len(items),marked=len(marked),hits=len(hits),
              objects=len({r['object'] for r in sample}),singles=len({r['object'] for r in items}),
              matching=sorted({r['object'] for r in hits}))
    comparisons=[]
    for a,b in combinations(rows,2):
        if a['object']==b['object'] or a['word']==b['word']:continue
        if len(a['word'])<3 or a['word'][:-1]!=b['word'][:-1]:continue
        comparisons.append([a['face'],a['name'],a['state'],a['item'],b['face'],b['name'],b['state'],b['item']])
    return dict(raw=rows,controls=controls,changes=comparisons)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
