"""Tests independent of the sound chart for A except explicit ending hypotheses."""
from collections import Counter,defaultdict
from itertools import product
import csv
import json
from pathlib import Path
import sys

from evidence import BASE,ROOT,FOCI,CENSUS,FIRST,MORE,DMG,PAIRS,CREDIT,mask


def left_right(rec):
    result=[None,None]
    if rec['first']:
        i,j,left,right,extra=rec['first']
        for k,x in enumerate((left,right)):
            if x is not None:
                row,=([ii,xx,w] for ii,l,xx,w,f,*rest in rec['words'] if ii==i and xx==x and not f)
                result[k]=row
    return result


def roles(rows):
    # Use the independently sourced C062 roles, with identical ordinal positions.
    reference=json.loads((Path(mask.__file__).parent/'roles.json').read_bytes())['rows']
    gold={(s['doc'],s['lineIndex'],s['x']):s for s in reference if s['layer']=='direct'}
    assert len(gold)==71
    actual={k:'unmatched' for k in gold}
    totals={}
    for series,groups in [('census',CENSUS),('Dl',['Dl']),('Dk',['Dk']),('Ak',['Ak']),
                          ('Dv and D-',DMG),('other livestock',MORE)]:
        stats=Counter()
        left,right=defaultdict(list),defaultdict(list)
        for rec in rows:
            if rec['reg'] not in groups:
                continue
            stats['total']+=1
            if rec['first']:
                stats['slash']+=1
            picks=left_right(rec)
            if all(picks):
                stats['both']+=1
            for j,slot in enumerate(('left','right')):
                value=picks[j]
                if not value:
                    continue
                stats[slot]+=1
                i,x,w=value
                (left if j==0 else right)[w].append(rec['head'])
                k=(mask.label('D',rec['id']),i,x)
                if k in gold:
                    assert mask.label('W',w)==gold[k]['code']
                    actual[k]=slot
        totals[series]=dict(counts=dict(stats),left_types=len(left),right_types=len(right),
                            both_sides=sorted(set(left)&set(right)),
                            repeated_left=sum(len(a)>=2 for a in left.values()),
                            repeated_right=sum(len(a)>=2 for a in right.values()))
    obs=Counter((gold[k]['role'],slot) for k,slot in actual.items())
    matrix={role:{pos:obs[role,pos] for pos in ('left','right','unmatched')}
            for role in ('handler','place','collector')}
    return {'series':totals,'reference':matrix}


def profiles(rows,groups):
    labels=defaultdict(list)
    for r in rows:
        if r['reg'] not in groups:
            continue
        for i,line,x,w,flags,initial,slash,vir,distance in r['words']:
            if flags:
                continue
            labels[w].append([r['head'],line or '@'+str(i+1),x,initial,slash,vir,distance])
    return labels


def contacts(labels):
    # Exact base plus one sign on an independently written object.
    pairs=[]
    for ext in sorted(labels):
        if ext.count('-')<2:
            continue
        base,tail=ext.rsplit('-',1)
        if base not in labels:
            continue
        ids=sorted({w[0] for w in labels[base]})
        extra=sorted({w[0] for w in labels[ext]})
        if any(x!=y for x,y in product(ids,extra)):
            pairs.append([base,tail,ids,extra])
    return pairs


def suffix(rows,groups,context):
    hits=profiles(rows,groups)
    refs=profiles(rows,context)
    table={}
    for token in ('pi','jo'):
        clear={w:p for w,p in sorted(hits.items()) if w.count('-')>=2 and w.endswith('-'+token)}
        damaged=sorted([r['head'],line or '@'+str(i+1),w,flags] for r in rows if r['reg'] in groups
                       for i,line,x,w,flags,*_ in r['words'] if flags and w.endswith('-'+token))
        shorter={w:sorted({q[0] for q in refs.get(w.rsplit('-',1)[0],[])
                          if any(t[0]!=q[0] for t in p)}) for w,p in clear.items()}
        stats={'types':len(clear),'tokens':sum(map(len,clear.values())),
               'carriers':len({q[0] for p in clear.values() for q in p}),
               'line_initial':sum(q[3] for p in clear.values() for q in p),
               'pre_slash':sum(q[4]=='L' for p in clear.values() for q in p),
               'post_slash':sum(q[4]=='R' for p in clear.values() for q in p),
               'number_later_same_line':sum(q[6] is not None for p in clear.values() for q in p)}
        table[token]=dict(stats=stats,clear=clear,damaged=damaged,
                          independent_base={w:x for w,x in shorter.items() if x})
    return table


def endings(types,ta):
    bases=sorted(t for t in types if len(t)>=3 and t[-1]==ta)
    pairs=[]
    for base in bases:
        stem=base[:-1]
        for long in sorted(types):
            if long==base or long[:len(stem)]!=stem or not 1<=len(long)-len(stem)<=3:
                continue
            if any(a!=b for a,b in product(types[base],types[long])):
                pairs.append([list(base),list(long[len(stem):]),sorted(types[base]),sorted(types[long])])
    return dict(bases=len(bases),carriers=len({h for b in bases for h in types[b]}),pairs=pairs)


def a_endings(remove):
    types=defaultdict(set)
    with (ROOT/'055/names/shapes.tsv').open(encoding='utf8') as f:
        for row in csv.DictReader(f,delimiter='\t'):
            obj=row['id']
            if obj[-1] in 'ab' and obj[-2].isdigit():
                obj=obj[:-1]
            if remove and obj in ('PHWa32','HTZb158'):
                continue
            types[tuple(row['signs'].split())].add(obj)
    return endings(types,'AB059')


def b_endings(rows,groups):
    labels=profiles(rows,groups)
    return endings({tuple(w.split('-')):{p[0] for p in slots} for w,slots in labels.items()},'ta')


def anchors(rows):
    out=[]
    for r in rows:
        for i,line,x,w,flags,initial,slash,vir,distance in r['words']:
            if (w.startswith(('a-ki-wa','su-ki-ri','su-ki-ra')) or
                    w.endswith(('-ki-wa-ta','-ki-ri-ta')) or w=='ki-u-ro'):
                out.append([r['head'],line or '@'+str(i+1),x,w,flags,slash,vir])
    return out


def result(rows):
    all_kn=FIRST+MORE+('Bk','Ak')+DMG
    joins={name:contacts(profiles(rows,groups)) for name,groups in
           [('first',FIRST), ('with_Bk',FIRST+('Bk',)),('all_KN',all_kn),('PY',PAIRS)]}
    sx={g:suffix(rows,regs,context) for g,regs,context in [
        ('first',FIRST,FIRST),('with_Bk',FIRST+('Bk',),FIRST+('Bk',)),('extra',MORE,all_kn),
        ('Cn',('Cn',),PAIRS),('Ta',('Ta',),PAIRS)]}
    return dict(attribution=CREDIT,labels=roles(rows),focus=anchors(rows),extensions=joins,
                suffix=sx,alternations={'A':a_endings(False),'A_independent':a_endings(True),
                                        'KN':b_endings(rows,all_kn),
                                        'KN_first':b_endings(rows,FIRST)})


if __name__=='__main__':
    rows=json.loads((BASE/'occurrences.json').read_bytes())['records']
    print(json.dumps(result(rows),ensure_ascii=False,separators=(',',':')))
