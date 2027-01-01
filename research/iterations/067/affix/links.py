"""Every exact HT/ZA match, its single-sign extensions, and the HT 99b scope."""
from collections import defaultdict,Counter
from screen import D,carrier,sep,sign,whole,m,frac,G,SE,SIG
from census import extract
import json
NI='𐘝'
PJR='𐘂𐘱𐘙'


def accounts():
    out=defaultdict(list)
    forms=defaultdict(list)
    for key,rec in D.items():
        # Also retain unnumbered PA-JA-RE and possible longer forms for audit.
        for j,x in enumerate(rec['words']):
            if PJR in x or PJR[:2] in x:
                forms[rec['transliteratedWords'][j]].append([key,j,x])
        if rec['support']!='Tablet' or not key.startswith(('HT','ZA')): continue
        for r in extract(key):
            if 'amount' not in r or r['kind']=='broken' or len(r['group'])<2: continue
            item=r['item']
            if item and len(item)!=1: continue
            u={k:r[k] for k in ['face','position','group','name','item','amount','amount_cut']}
            u.update(operator=r['kind']=='operator',object=carrier(key))
            out[key[:2]].append(u)
    sig=[]
    for r in json.loads(SIG.read_text())['documents']:
        if r['document_face'].replace(' ','')=='KH105': continue
        for t in r['sequences']:
            if 'PA-JA' in t['form']:
                sig.append([r['document_face'],t['form']])
    return out,dict(C047=dict(forms),SigLA=sig)


def compare(records,extended):
    htz=defaultdict(list)
    targets=[]
    for r in records['HT']:
        if not extended and r['item']: continue
        htz[r['group']].append(r)
    matches=[]
    for z in records['ZA']:
        if not extended and z['item']: continue
        targets.append(z)
        for tag,base in [('same',z['group']),('longer',z['group'][:-1])]:
            if base not in htz: continue
            src=htz[base]
            total=sum(r['amount'][0] for r in src)
            all_rows=src+[z]
            # No decimalization of unknown fraction groups.
            whole_only=all(not r['amount'][1] for r in all_rows)
            certain=all(not r['amount_cut'] for r in all_rows)
            items=sorted({r['item'] or '-' for r in all_rows})
            test='unknown'
            if whole_only and certain: test='equal' if total==z['amount'][0] else 'unequal'
            elif all(not r['amount_cut'] and not r['amount'][1] for r in [z]):
                floor=sum(r['amount'][0] for r in src if not r['amount_cut'])
                if floor>z['amount'][0] or floor==z['amount'][0] and any(
                        r['amount'][1] and not r['amount_cut'] for r in src):
                    test='too_large_if_positive'
            matches.append(dict(axis=tag,source=src,target=z,
                      objects=len({r['object'] for r in src}),whole_sum=total,
                      target_whole=z['amount'][0],items=items,test=test))
    return matches,htz,targets


def controls(src,targets,clean=False):
    # Do not thin longer source lists down to one attractive pair.
    groups=[]
    for x,rs in src.items():
        if len(rs)!=2 or len({r['object'] for r in rs})!=2: continue
        if any(r['amount'][1] or r['operator'] or (clean and r['amount_cut']) for r in rs): continue
        groups.append([rs[0]['name'],sum(r['amount'][0] for r in rs),[r['face'] for r in rs]])
    hits=[]
    pop=[]
    for r in targets:
        if r['amount'][1] or r['operator'] or (clean and r['amount_cut']): continue
        pop.append([r['face'],r['position'],r['name'],r['amount'][0],r['amount_cut']])
        for name,total,keys in groups:
            if total==r['amount'][0]: hits.append([name,*pop[-1]])
    return dict(source_pairs=groups,targets=pop,hits=hits,tests=len(groups)*len(pop),
                target_objects=len({carrier(r[0]) for r in pop}),
                at_20=sum(t[0]=='ZA20' for t in pop),hits_20=sum(h[1]=='ZA20' for h in hits))


def openings():
    out=[]
    for key,rec in D.items():
        if not key.startswith('HT') or rec['support']!='Tablet': continue
        items=[(j,x) for j,x in enumerate(rec['words']) if not sep(x)]
        for n in [1,2]:
            if len(items)<=n: continue
            prefix=[x for i,x in items[:n]]
            if not all(sign(x) for x in prefix) or not any(NI in x for x in prefix): continue
            if not whole(items[n][1].strip(G)): continue
            # Include loose NI inside unrelated syllabic strings as a control.
            h=m['num'](items[n][1].strip(G))
            rows=[]
            p=n+1
            while p+1<len(items):
                i,x=items[p]
                z=items[p+1][1].strip(G)
                if len(x)<2 or not sign(x) or not (whole(z) or frac(z)): break
                rows.append([rec['transliteratedWords'][i],z,whole(z),G in items[p+1][1]])
                p+=2
                while p<len(items) and frac(items[p][1]):
                    rows[-1][1]+=items[p][1]
                    rows[-1][2]=False
                    p+=1
            out.append(dict(face=key,head=prefix,q=h,gap=G in items[n][1],direct=rows,left=len(items)-p))
    return out


def run():
    data,forms=accounts()
    strict,ht,za=compare(data,False)
    flexible,_,_=compare(data,True)
    return dict(direct=strict,one_item=flexible,raw=controls(ht,za),
                no_cut=controls(ht,za,True),forms=forms,opening=openings())


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
