"""Masked-only diagnostics. Standard library. Run from any directory with Python >=3.9.
The named variants were selected by inspection. They are exploratory, even when
their prediction weights are estimated without the target object.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from math import log2, comb
from random import Random
import json, csv, os
D=Path(__file__).resolve().parent
TEXT=json.loads((D.parent/'strict.json').read_text())
SCHEMA=json.loads((D/'masked_contrasts.json').read_text())['contrasts']
TRIALS=int(os.environ.get('MASKED_TRIALS','1999'))
SEED=17041
CODES='PYZAB'
def average(v):
    x=list(v)
    return sum(x)/len(x) if x else None
def dump(name,obj):
    (D/name).write_text(json.dumps(obj,indent=1,sort_keys=True)+'\n')
def tsv(name,rows):
    with (D/name).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
        out.writeheader()
        out.writerows(rows)
def matches(text,strip='/'):
    return ' '.join(x for x in text.split() if x not in strip)
def labels(strip='/'):
    out={i:{} for i in TEXT}
    for code,n in zip(CODES,[4,5,0,1,2]):
        for bit,(pat,ids) in enumerate(SCHEMA[n]['groups'].items()):
            found=[i for i,t in TEXT.items() if ' '+pat+' ' in ' '+matches(t,strip)+' ']
            if strip=='/':assert ids==found
            for i in found:
                assert code not in out[i]
                out[i][code]=bit
    return out
def mode(counter):
    if not counter:return set()
    m=max(counter.values())
    return {k for k,v in counter.items() if v==m}
def credit(target,best):
    return 1/len(best) if target in best else 0.
def fisher(c):
    # Fisher's exact two-sided p by tables no more probable than the observed table.
    n=sum(c.values()); r=c[0,0]+c[0,1]; s=c[0,0]+c[1,0]
    def weight(i):return comb(r,i)*comb(n-r,s-i)
    return sum(weight(j) for j in range(max(0,r+s-n),min(r,s)+1) if weight(j)<=weight(c[0,0]))/comb(n,s)
def association(m):
    out=[]
    for a,b in combinations(CODES,2):
        pairs={i:(x[a],x[b]) for i,x in m.items() if a in x and b in x}
        c=Counter(pairs.values())
        reverse=[]
        for source,dest in [(0,1),(1,0)]:
            points=[]
            for i,row in pairs.items():
                choices=Counter(other[dest] for j,other in pairs.items() if j!=i and other[source]==row[source])
                points.append(credit(row[dest],mode(choices)) if choices else None)
            reverse.append([sum(v or 0 for v in points),sum(v is not None for v in points),len(points)])
        out.append(dict(contrast=a+b,rows=list(pairs),n=len(pairs),counts00_01_10_11=[c[x] for x in product([0,1],repeat=2)],fisher_two_sided=fisher(c),leave_out_score_covered_n=reverse))
    return out
def joint(m,details=False):
    # Remove one row at a time. Hide each possible pair of labels conditional on
    # motif presence and the already-observed labels. Equal weight per row.
    rows=[];scores=[]
    nonempty={i:f for i,f in m.items() if f}
    for i,f in nonempty.items():
        if len(f)<3:continue
        donors=[t for j,t in nonempty.items() if j!=i]
        terms=[]
        for a,b in combinations(f,2):
            cues={k:v for k,v in f.items() if k not in (a,b)}
            truth=(f[a],f[b])
            matched={t:Counter() for t in (a,b)}
            marginal={t:Counter() for t in (a,b)}
            complete=defaultdict(Counter)
            for g in donors:
                n=sum(g.get(c)==v for c,v in cues.items())
                cost=sum(c in g and g[c]!=v for c,v in cues.items())
                for t in (a,b):
                    if t in g:
                        marginal[t][g[t]]+=1
                        if n:matched[t][g[t]]+=n
                if a in g and b in g:
                    complete[n-cost][g[a],g[b]]+=1
            candidates=complete[max(complete)] if complete else Counter()
            def probability(count,x,num):
                return (count[x]+1/num)/(sum(count.values())+1)
            results=[]
            for model in (matched,marginal):
                p=hit=1.
                for t in (a,b):
                    counts=model[t] or marginal[t]
                    p*=probability(counts,f[t],2)
                    hit*=credit(f[t],mode(counts))
                results.extend([-log2(p),hit])
            results.extend([-log2(probability(candidates,truth,4)),credit(truth,mode(candidates))])
            terms.append(results+[int(truth not in set().union(*(set(t) for t in complete.values())))])
            if details:
                rows.append(dict(id=i,hidden=a+b,cues=' '.join(k+str(v) for k,v in cues.items()),observed=''.join(map(str,truth)),composed_bits=results[0],composed_hit=results[1],independent_bits=results[2],independent_hit=results[3],copy_bits=results[4],copy_hit=results[5],pair_unseen=terms[-1][-1],both_targets_have_matching_cues=int(all(matched.values()))))
        scores.append([average(col) for col in zip(*terms)])
    if details:tsv('variant_trials.tsv',rows)
    vals=dict(zip(['composed_bits','composed_hit','independent_bits','independent_hit','copy_bits','copy_hit','pair_unseen'],[average(col) for col in zip(*scores)]))
    vals['n_rows']=len(scores)
    vals['n_masks']=sum(comb(len(f),2) for f in m.values() if len(f)>=3)
    vals['gain_vs_independent']=vals['independent_bits']-vals['composed_bits']
    vals['gain_vs_copy']=vals['copy_bits']-vals['composed_bits']
    return vals
def variant_null(m,ref,scheme):
    # Exact support masks and column margins. Additional conditioning by number
    # of motifs in each object or by the exact visible motif subset.
    rng=Random(SEED)
    strata=defaultdict(list)
    for i,f in m.items():
        key={'all':'*','richness':len(f),'coverage':tuple(f)}[scheme]
        for c in f:strata[c,key].append(i)
    movable=[(c,ix,[m[i][c] for i in ix]) for (c,k),ix in strata.items() if len(set(m[i][c] for i in ix))>1]
    arr=defaultdict(list)
    for _ in range(TRIALS):
        t={i:f.copy() for i,f in m.items()}
        for c,ix,v in movable:
            rng.shuffle(v)
            for i,x in zip(ix,v):t[i][c]=x
        val=joint(t)
        for key in ('gain_vs_independent','gain_vs_copy','composed_hit'):arr[key].append(val[key])
    def p(k,v):return (1+sum(x>=ref[k]-1e-12 for x in v))/(1+TRIALS)
    return {'movable_strata':len(movable),'results':{k:dict(mean=average(v),p_high=p(k,v)) for k,v in arr.items()}}
def runs(strip):
    out=[]
    for i,s in TEXT.items():
        run=[]
        for x in matches(s,strip).split()+['?']:
            if x.isdigit():run.append(x)
            else:
                if run:out.append((i,tuple(run)))
                run=[]
    return out
def permute(rs,k,rng,backward=False):
    # Shuffle suffixes among runs at the same distance from their end, after
    # identical k-symbol contexts. This preserves all (k+1)-gram counts and
    # the length of each individual uninterrupted run. Reverse for prefix null.
    vals=[v[::-1] if backward else v for i,v in rs]
    for d in range(max(map(len,vals))-k,0,-1):
        groups=defaultdict(list)
        for n,v in enumerate(vals):
            if len(v)>=d+k:groups[v[-d-k:-d]].append(n)
        for ix in groups.values():
            if len(ix)<2:continue
            pieces=[vals[n][-d:] for n in ix]
            rng.shuffle(pieces)
            for n,p in zip(ix,pieces):vals[n]=vals[n][:-d]+p
    return [(i,v[::-1] if backward else v) for (i,_),v in zip(rs,vals)]
def grams(rs,n):
    return [(i,x[j:j+n]) for i,x in rs for j in range(len(x)-n+1)]
def summarize(trials):
    out={'windows':len(trials),'rows':len(set(t['id'] for t in trials))}
    for model in ['bridge','copy','adjacent']:
        groups=defaultdict(list)
        for t in trials:groups[t['id']].append(t[model])
        out[model+'_credit']=sum(t[model] for t in trials)
        out[model+'_object_mean']=average(average(g) for g in groups.values())
    return out
def test(rs,save=None):
    # 5-sign frames. The row is excluded as both a source of trigrams and of
    # complete copies. Eligibility uses only the three publicly visible signs.
    train=defaultdict(lambda:defaultdict(Counter))
    edges=defaultdict(lambda:defaultdict(Counter))
    wholes=defaultdict(Counter)
    for i,(a,b,c) in grams(rs,3):train[a,c][b][i]+=1
    for i,(a,b) in grams(rs,2):edges[a][b][i]+=1
    for i,w in grams(rs,5):wholes[w][i]+=1
    def heldout(cnt,i):return sum(cnt.values())-cnt[i]
    def bridge(i,a,c):
        return {b:heldout(cnt,i) for b,cnt in train[a,c].items() if heldout(cnt,i)>0}
    def adjacent(i,a,c):
        # unsmoothed maximum-likelihood first-order chain conditional on a,c.
        p={}
        for b,n in edges[a].items():
            left=heldout(n,i)
            if not left or c not in edges[b]:continue
            right=heldout(edges[b][c],i)
            if right:p[b]=left*right/sum(heldout(y,i) for y in edges[b].values())
        return p
    trials=[];total=0
    for i,w in grams(rs,5):
        total+=1
        a,b,c,d,e=w
        lhs,rhs=bridge(i,a,c),bridge(i,c,e)
        if not lhs or not rhs:continue
        copy=Counter(); dist=4
        for (x,y,z,h,f),n in wholes.items():
            cost=(x!=a)+(z!=c)+(f!=e)
            if cost<=dist and heldout(n,i):
                if cost<dist:copy=Counter();dist=cost
                copy[y,h]+=heldout(n,i)
        t=dict(id=i,window=' '.join(w),visible=f'{a} _ {c} _ {e}',copy_distance=dist,
            bridge=credit(b,mode(lhs))*credit(d,mode(rhs)),
            copy=credit((b,d),mode(copy)),
            adjacent=credit(b,mode(adjacent(i,a,c)))*credit(d,mode(adjacent(i,c,e))),
            composed_pairs=' '.join(x+'+'+y for x,y in sorted(product(mode(lhs),mode(rhs)))),
            copy_pairs=' '.join(x+'+'+y for x,y in sorted(mode(copy))),
            fully_new=int(heldout(wholes[w],i)==0))
        trials.append(t)
    novel=[t for t in trials if t['copy_distance']>0]
    if save:tsv(save,trials)
    return dict(total_windows=total,eligible=summarize(trials),novel=summarize(novel),familiar=summarize([t for t in trials if not t['copy_distance']]))
def sign_null(rs,ref,k,backward):
    rng=Random(SEED)
    sim=[];unchanged=0
    for j in range(TRIALS):
        sample=permute(rs,k,rng,backward)
        if j<3:
            assert [(i,len(v)) for i,v in rs]==[(i,len(v)) for i,v in sample]
            for n in range(1,k+2):assert Counter(w for i,w in grams(rs,n))==Counter(w for i,w in grams(sample,n))
        if sample==rs:unchanged+=1
        sim.append(test(sample)['novel'])
    def metrics(x):
        # Aggregate gap per object over a fixed denominator of 53, treating
        # objects without an applicable opportunity as zero contribution.
        return dict(windows=x['windows'],rows=x['rows'],hits=x['bridge_credit'],
            gain_copy=x['rows']*((x['bridge_object_mean'] or 0)-(x['copy_object_mean'] or 0))/len(TEXT),
            gain_adjacent=x['rows']*((x['bridge_object_mean'] or 0)-(x['adjacent_object_mean'] or 0))/len(TEXT))
    raw=metrics(ref['novel'])
    samples=[metrics(s) for s in sim]
    return dict(unchanged=unchanged,statistics={name:dict(observed=v,null_mean=average(s[name] for s in samples),p_high=(1+sum(s[name]>=v-1e-12 for s in samples))/(1+TRIALS)) for name,v in raw.items()})
if __name__=='__main__':
    m=labels();data=joint(m,True)
    variants={'selection':'post hoc','counts':association(m),'joint':data,
        'leave_two_out_without_M036':joint({i:f for i,f in m.items() if i!='M036'}),
        'leave_two_out_without_M050':joint({i:f for i,f in m.items() if i!='M050'}),
        'split_at_lines':joint(labels('')),'join_across_bars':joint(labels('/|')),
        'null':{s:variant_null(m,data,s) for s in ('all','richness','coverage')}}
    dump('variant_results.json',dict(seed=SEED,replicates=TRIALS,**variants))
    res={name:test(runs(strip),name+'_windows.tsv') for strip,name in [('/','default'),('','split_lines'),('/|','join_bars')]}
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=4) as pool:
        jobs={f'{k+1}gram_'+('prefix' if rev else 'suffix'):pool.submit(sign_null,runs('/'),res['default'],k,rev) for k,rev in product([1,2],[False,True])}
        ctrls={k:f.result() for k,f in jobs.items()}
    dump('window_results.json',dict(seed=SEED,replicates=TRIALS,controls=ctrls,**res))
