"""Attach independent census and wool documents solely on words under LINKS.md."""
import json
from pathlib import Path
import sys
from mask import prepare, selected

BANNED = {'pa','pe','o','ki','ne'}
OVIS = {'OVIS','OVIS:m','OVIS:f','OVIS:','OVIS:x'}


def front(doc,symbols):
    for line in doc['lines']:
        if line['line'].startswith(('v.', 'lat.')):
            break
        for t in line['tokens']:
            yield t['t'],symbols.get(t['v'],t['v']),t['flags']
        yield 'line','',[]


def snap(doc, refs, symbols):
    rid=doc['id']
    ref=refs[rid]
    terms=list(front(doc,symbols))
    def get(i):
        if i<0 or i>=len(terms):
            return 'end','',[]
        return terms[i]
    livestock=[]
    anchor=next_word=None
    for i,(kind,value,flags) in enumerate(terms):
        if kind=='divider' and value=='/':
            j=i-1
            if get(j)[:2]==('divider',','):
                j-=1
            if get(j)[0]=='word':
                anchor=(get(j)[1],get(j)[2])
            if get(i+1)[0]=='word' and not get(i+1)[2]:
                next_word=get(i+1)[1]
            break
    words={value for kind,value,flags in terms if kind=='word' and not flags and value not in BANNED}
    for i,(kind,value,flags) in enumerate(terms):
        if kind!='item' or value not in OVIS:
            continue
        if 'erased' in flags:
            continue
        preceding=get(i-1)
        modifier=preceding[1] if preceding[0]=='word' and preceding[1] in BANNED else ''
        following=get(i+1)
        ok=(not flags and following[0]=='number' and not following[2]
            and not (modifier and preceding[2]))
        livestock.append([value,modifier,following[1] if ok else None])
    def amount(pred):
        return sum(n for sign,mod,n in livestock if pred(sign,mod))
    metrics = None
    if livestock and all(n is not None for sign,mod,n in livestock):
        metrics=[amount(lambda s,m:True), amount(lambda s,m:m!='o'),
                 amount(lambda s,m:s=='OVIS:m' and not m)]
    return dict(head=ref['heading'],id=ref['id'],anchor=anchor,words=words,next=next_word,
                counts=metrics,groups=livestock,group=ref['group'])


def cross(files):
    refs=files['key']['documents']
    snapshots=[snap(doc,refs,files['key']['symbols']) for fold in ('development','test')
               for doc in files[fold]['documents'] if refs[doc['id']]['group']!='Ak']
    # A foreground test needs an explicit clear number for the Dk record.
    pool=[s for s in snapshots if s['group']=='Dk' and s['counts']]
    rows=[]
    for a in snapshots:
        if a['group']=='Dk' or not a['anchor']:
            continue
        for b in snapshots:
            if b['group']!='Dk' or not b['anchor'] or a['anchor'][0]!=b['anchor'][0]:
                continue
            anchor=a['anchor'][0]
            common=sorted(a['words'].intersection(b['words'])-{anchor})
            score=control=None
            if a['counts'] and b['counts']:
                score=[int(n==b['counts'][0]) for n in a['counts']]
                control=[sum(n==c['counts'][0] for c in pool if c!=b) for n in a['counts']]
            rows.append(dict(a=a['head'],b=b['head'],ids=[a['id'],b['id']],
                             anchor=anchor, flagged=bool(a['anchor'][1] or b['anchor'][1]),
                             also=common, after=[a['next'],b['next']],
                             numbers=[a['groups'],b['groups']],pred=a['counts'],
                             observed=b['counts'][0] if b['counts'] else None,score=score,other=control))
    return dict(comparison_object_count=len(pool),pairs=sorted(rows,key=lambda r:(r['a'],r['b'])))


if __name__=='__main__':
    print(json.dumps(cross(prepare(selected(Path(sys.argv[1])))),ensure_ascii=False,indent=2))
