"""Exposed comparison lists, including unresolved and hypothetical variants."""
from contexts import D,sequence,proper,obj,short
from panels import whole
import json

# (written total candidates, row values in reader order, offsets of eligible labels)
# Offsets index the pinned 'words' arrays. No initial heading inherited
# as a quantified name. Singletons and cancelled amounts are not labels.
SETS={
 'HT25b':([52],[28,24],[9]),
 'HT27a':([335,355],[90,50,51,20,43,21,5,42],[16,22,24,26,28]),
 'HT85a':([66],[12,12,6,24,5,3,4],[7,10,13,16,19,22,25]),
 'HT89':([87],[23,22,24,13,5],[10,16]),
 'HT94a':([110],[62,20,7,18,4],[]),
 'HT100':([97],[58,None,12,2,5,16],[]),
 'HT119':([160],[34,68,13,10,7,7,10,2,8],[6,9,12,18,21,24]),
 'HT122b':([65],[None,7,2,2,2,2],[6,9,12,18]),
 'HT127b':([292],[156,72,24,15,11],[ ]),
 'HT85b':([11],[1]*11,[3,6,12,21,24,27,30,33]),
 'HT88':([6],[1]*6,[15,18,21,24,27,30]),
 'HT117a':([10],[1]*10,list(range(7,37,3)))
}

def compare(k,totals,offsets,rows):
    names={D[k]['words'][i] for i in offsets}
    out=[]
    for r in rows:
        if obj(k)==r['object'] or r['word'] not in names or r['cut']:continue
        if not r.get('chain') or len(r['chain'])!=1 or len(r['chain'][0])!=1:continue
        if 'n' not in r:continue
        out.append([short(r),r['chain'][0],r['cut_value'],
            [t for t in totals if r['n'] in (t,t//2)]])
    return out

def run():
    rows=[r for k in D if D[k]['support']=='Tablet' for r in sequence(k)]
    out={}
    for k,(totals,v,labels) in SETS.items():
        variants={}
        if None in v:
            if k=="HT100":variants["six_omit_KI"]=whole([58,6,12,5,16])
            for t in totals:
                x=t-sum(a for a in v if a)
                if x>0:variants[f'fill_{x}']=whole([x if a is None else a for a in v])
        else:
            variants['visible']=whole(v)
            if k=='HT127b':variants['cancelled']=whole(v+[14])
            if k=='HT94a':
                for extra in [2,10,12]:
                    variants[f'older_{extra}']=whole([62,20+extra,7,18,4])
            if k in {'HT94a','HT119'}:
                delta=totals[0]-sum(v)
                for i in range(len(v)):
                    variants[f'alter_{i}']=whole(v[:i]+[v[i]+delta]+v[i+1:])
        out[k]=dict(totals=totals,rows=v,tests=variants,
            outward=compare(k,totals,labels,rows))
    return out

if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
