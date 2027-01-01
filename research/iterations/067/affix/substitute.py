"""Terminal swaps, cross-site control and a second editorial layer."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json
from screen import tokens,distribution,SIG,SE
from endings import TARGET,scan

# This threshold was obtained in the C047 selected-site test.
CUT=Q(2,2835)


def correction(records):
    # Condition on site and length, with each word counted once per site.
    data=defaultdict(lambda:defaultdict(set))
    for r in records:
        w=r['word']
        if r['cut'] or len(w)<3: continue
        data[r['site']][len(w)].add(w)
    out={}
    four=Q(0)
    any_test=Q(0)
    for site,buckets in sorted(data.items()):
        site_four=Q(0)
        site_test=Q(0)
        wins=[]
        all_pairs={u[-2: -1]+v[-1:] for ws in buckets.values() for u in ws for v in ws}
        margins=[(len(ws),Counter(x[-2] for x in ws),Counter(x[-1] for x in ws),
                  Counter(x[-2:] for x in ws)) for ws in buckets.values()]
        for pair in sorted(all_pairs):
            hist=Counter({0:Q(1)})
            observed=0
            for n,bases,last,hits in margins:
                t,k=bases[pair[0]],last[pair[1]]
                if not k or not t: continue
                observed+=hits[pair]
                z=Counter()
                for i,p in hist.items():
                    for j,q in distribution(n,t,k).items():
                        z[i+j]+=p*q
                hist=z
            assert sum(hist.values())==1
            prob=Q(0)
            for j in sorted(hist,reverse=True):
                prob+=hist[j]
                if j>=4: site_four+=hist[j]
                if prob<=CUT: site_test+=hist[j]
                if j==observed and prob<=CUT:
                    wins.append([pair,observed,str(prob)])
        out[site]=dict(eligible=len(all_pairs),four=str(site_four),threshold=str(site_test),seen=wins)
        four+=site_four
        any_test+=site_test
    return dict(sites=out,four_bound=str(min(1,four)),tail_bound=str(min(1,any_test)))


def changes(records):
    rows=defaultdict(list)
    for r in records:
        w=r['word']
        if r['cut'] or len(w)<3: continue
        rows[w].append([r['face'],r['id'],r['state'],r['amount'],r['tail']])
    result=[]
    for a,b in combinations(sorted(rows),2):
        if a[:-1]!=b[:-1]: continue
        result.append(dict(length=len(a),same=a[:-1],changed=[a[-1],b[-1]],first=rows[a],second=rows[b]))
    return result


def sigla(allow_damage):
    result=[]
    for doc in json.loads(SIG.read_text())['documents']:
        if not doc['document_face'].startswith('ZA ') or not doc['metadata_text'].strip().startswith('Tablet'):
            continue
        for u in doc['sequences']:
            word=tuple(u['signs'])
            damage=any(c in u['form'] for c in '[]?') or any(c!='sure-reading' for c in u['reading_classes'])
            if len(word)<3 or (damage and not allow_damage):
                continue
            result.append(dict(site='Zakros',word=word,cut=False,id=u['form'],face=doc['document_face']))
    test=correction(result)
    freq=Counter(w[-2:] for w in {r['word'] for r in result})
    # Direct tail at ZA SE, also when the global selected threshold is missed.
    hist={0:Q(1)}
    cases=[]
    for n in sorted({len(r['word']) for r in result}):
        ws={r['word'] for r in result if len(r['word'])==n}
        t=sum(w[-2]=='ZA' for w in ws)
        k=sum(w[-1]=='SE' for w in ws)
        cases.append([n,len(ws),t,k])
        new=Counter()
        for a,p in hist.items():
            for j,q in distribution(len(ws),t,k).items(): new[a+j]+=p*q
        hist=new
    found=freq['ZA','SE']
    return dict(n_types=sum(freq.values()),hits=found,hist=cases,
                tail=str(sum(p for i,p in hist.items() if i>=found)),bounds=test,
                top=[['-'.join(k),v] for k,v in sorted(freq.items()) if v>=2],
                contexts=[[r['face'],r['id']] for r in result if r['word'][-2]=='ZA'])


def run():
    data=list(tokens())
    tablets=[r for r in data if r['support']=='Tablet']
    zakros=[r for r in tablets if r['site']=='Zakros']
    leave_out={}
    for obj in sorted({r['object'] for r in zakros if r['word'].endswith(TARGET)}):
        sample=[r for r in zakros if r['object']!=obj]
        hold=scan(sample,'Zakros')
        leave_out[obj]=hold['ranked'][TARGET]
    return dict(changes=changes(data),site_tablets=correction(tablets),site_all=correction(data),
                sigla=sigla(False),sigla_with_damage=sigla(True),without_object=leave_out)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
