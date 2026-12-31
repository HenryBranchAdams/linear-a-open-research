"""Independent exact joins and Z3 checks for the six-type incidence pattern."""
from collections import defaultdict
import csv, hashlib, itertools, json, re, shutil, sys, tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'055'
sys.path.insert(0,str(OLD/'formal'))
from engine import query,version

if not __debug__: sys.exit("Run with Python assertions enabled.")
def load(path): return json.loads(path.read_bytes())
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def show(w): return '-'.join(w)
def index():
    with (OLD/'names/shapes.tsv').open(encoding='utf-8') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    data=load(OLD/'verify/index.json')['data']
    D={site:{tuple(k.upper().split('-')) for k in data[site] if k.count('-')>=2} for site in ('KN','PY')}
    A=defaultdict(set)
    for r in rows:A[tuple(r['signs'].split())].add(r['id'])
    D['A']=set(A)
    return D,A,data

# Variables x,y,a,b,c,d,e,z in order. Four types xybe, abcd, bde, zby.
def quartets(lex):
    triples={w for w in lex if len(w)==3}
    quads={w for w in lex if len(w)==4}
    for x,y,b,e in sorted(quads):
        for a,B,c,d in sorted(quads):
            if B!=b or (b,d,e) not in triples:continue
            for z,U,V in sorted(triples):
                key=(x,y,a,b,c,d,e,z)
                if (U,V)==(b,y) and len(set(key))==8: yield key

def forms(key):
    x,y,a,b,c,d,e,z=key
    return [(x,y,b,e),(a,b,c,d),(b,d,e),(z,b,y)]

def extensions(lex,key,last=5,link=1,middle=2,fresh=4):
    # fghd, gai. The letters f,g,h,i are new in the strict model.
    long=[w for w in lex if len(w)==4 and w[3]==key[last] and len(set(key+w))>=7+fresh]
    short=[w for w in lex if len(w)==3 and w[1]==key[middle]]
    pairs=[(s,k) for s in long for k in short if s[link]==k[0] and len(set(key+s+k))>=8+fresh]
    return sorted(long),sorted(pairs)

def panel(lex,key):
    return {(last,link,middle):len(extensions(lex,key,last,link,middle)[1])
            for last,middle in itertools.permutations(range(8),2) for link in range(3)}

def closed(out,label,variables,clauses):
    """Recheck finite witnesses and close the domain by blocking the entire projection."""
    assignments=[]
    clauses=clauses.copy()
    while True:
        r=query(' '.join(variables),clauses,out/f'{label}_{len(assignments)}.smt2')
        if r['status']=='unsat':return sorted(assignments)
        vals=tuple(int(r['values'][x]) for x in variables)
        assert vals not in assignments
        assignments.append(vals)
        clauses['exclude assignment '+str(len(assignments))]='(not '+eq(variables,vals)+')'

def eq(names,vals):
    return '(and '+' '.join(f'(= {v} {n})' for v,n in zip(names,vals))+')'

def solve(out,label,lex,keys):
    # Encode independently the two extension slots over a union of admissible
    # word lists. The solver must attach both words to the same quartet.
    alphabet=sorted({c for w in lex for c in w})
    idx={g:i+1 for i,g in enumerate(alphabet)}
    names='xyabcdezfghi'
    def domain(pattern,opts):
        opts=sorted(set(opts))
        if not opts:return '(= 0 1)'
        return '(or '+' '.join(eq(pattern,[idx[x] for x in w])for w in opts)+')'
    # Restrict by length, repeats and a single link to at least one core each.
    # Do not pretest the g link, cross-word distinctness or joint membership.
    clauses={
        'four-type candidates':domain(names[:8],keys),
        'short form':domain('fghd',[w for w in lex if len(w)==4 and len(set(w))==4 and any(w[-1]==k[5] for k in keys)]),
        'linker':domain('gai',[w for w in lex if len(w)==3 and len(set(w))==3 and any(w[1]==k[2]for k in keys)]),
        'all signs different':'(and '+' '.join(f'(not (= {i} {j}))'for i,j in itertools.combinations(names,2))+')'
    }
    assignments=closed(out,label,names,clauses)
    return sorted(tuple(alphabet[i-1]for i in row)for row in assignments)

def inspect(out):
    D,A,data=index()
    results={}
    old=load(OLD/'formal/topology.json')
    aq,=quartets(D['A'])
    controls=panel(D['A'],aq)
    solutions={}
    for site,lex in D.items():
        qs=list(quartets(lex))
        prior={tuple(item['triad']+[e]) for item in old['A_all' if site=='A' else site]for e in item['extensions']}
        assert prior=={tuple(map(show,forms(q))) for q in qs}
        cases=[]
        exact=[]
        for q in qs:
            long,hits=extensions(lex,q)
            exact.extend(q+s[:3]+(k[-1],) for s,k in hits)
            weak=extensions(lex,q,fresh=3)[1]
            family=panel(lex,q)
            assert family[5,1,2]==len(hits)
            cases.append({'quartet':list(map(show,forms(q))),'four_sign_extensions':len(long),
                          'template_count':len(family),
                          'templates_matching':sum(bool(v) for v in family.values()),
                          'also_matching_A':sum(bool(v) and bool(controls[h]) for h,v in family.items()),
                          'pairings_with_A':sum(v*controls[h] for h,v in family.items()),
                          'pairs':[[show(s),show(k)] for s,k in hits],
                          'at_most_one_merger':[[show(s),show(k)]for s,k in weak]})
        assert solve(out,site,lex,qs)==sorted(exact)
        solutions[site]=exact
        results[site]=dict(types=len(lex),cases=cases,
                           exact_assignments=len(exact))
    results['B_support']={w:data['KN'][w] for w in ('ki-da-ro','su-ki-ri-ta','a-ki-wa-ta')}
    nodule,jar=[next(w for w,ids in A.items()if face in ids) for face in ('PHWa32','HTZb158b')]
    assert A[nodule]=={'PHWa32'} and A[jar]=={'HTZb158b'}
    assert nodule[2]==jar[2]=='AB053'
    assert sum('PHWa32' in ids or 'HTZb158b' in ids for ids in A.values())==2
    # Count complete pairings only when the incidence choices coincide.
    for site in ('KN','PY'):
        cases=results[site]['cases']
        results[site]['controls_matched_with_A']=sum(c['also_matching_A'] for c in cases)
        results[site]['all_template_pairings_with_A']=sum(c['pairings_with_A'] for c in cases)
    def common(answers):
        maps=[set(zip(b,a)) for b in solutions['KN'] for a in answers]
        return dict(sorted(set.intersection(*maps)))
    results['fixed_over_all_maps']=common(solutions['A'])
    results['fixed_with_PH_extension']=common([z for z in solutions['A'] if z[8:11]==nodule[:3]])
    no_ph=D['A']-{nodule}
    mask={nodule[:2]+(s,)+nodule[3:] for w in no_ph for s in w}
    alt=nodule[:2]+('AB060',)+nodule[3:]
    runs={}
    for label,lex in [('RI',D['A']),('RA',no_ph|{alt}),('no_PH',no_ph),('no_jar',D['A']-{jar}),('mask',no_ph|mask)]:
        q,=quartets(lex)
        assert q==aq
        pairs=extensions(lex,q)[1]
        matched6=[w for w in lex if len(w)==6 and w[-2:]==(q[3],q[6])]
        strict=[s for s,k in pairs for w in matched6 if w[:3]==s[:3] and len(set(q+s+k+w))==13]
        loose=[s for s,k in pairs for w in matched6 if w[:2]==s[:2] and w[3] not in q+s+k]
        assert all(s in mask or s in no_ph for s,k in pairs)
        if label=='mask':
            # Ensure simultaneous variants cannot introduce extra matches by
            # supplying separate roles in one fit. Only s can be a variant.
            assert all(w in no_ph for w in forms(q))
            assert all(k in no_ph for _,k in pairs)
            assert all(w in no_ph for w in matched6)
            assert len(loose)==len(set(loose))
            assert {'AB053','AB060'} <= {s[2] for s in loose}
            assert strict==[nodule]
            results['permitted_third_signs']=sorted(s[2] for s in loose)
        runs[label]=dict(whole_pairs=len(pairs),six_sign_candidates=list(map(show,sorted(matched6))),
                         with_three_link=list(map(show,strict)),with_two_link=len(loose))
    results['sensitivity']=runs
    results['mask_alphabet']=len(mask)
    # A single disputed sign. Values are sign numbers, with no metric.
    for label,shared in [('three',True),('two',False)]:
        premises={'two candidate readings':'(or (= r 53) (= r 60))','jar third':'(= h 53)'}
        if shared:premises['same sign at position three']='(= r h)'
        rows=closed(out,label,'rh',premises)
        assert rows==[(n,53)for n in (53,60) if not shared or n==53]
        results[label+'_sign_link']=rows
    # Forcing RA and an invariant third sign gives one minimal conflict.
    core={'RA at PH Wa 32':'(= r 60)','jar third':'(= h 53)','same third':'(= r h)'}
    assert query('r h',core,out/'conflict.smt2')['status']=='unsat'
    deletion={}
    for i,name in enumerate(core):
        witness=query('r h',{k:v for k,v in core.items() if k!=name},out/f'drop_{i}.smt2')
        assert witness['status']=='sat'
        deletion[name]=witness['values']
    assert list(deletion.values())==[{'r':'53','h':'53'},{'r':'60','h':'60'},{'r':'60','h':'53'}]
    results['deletions']=deletion
    # How often is the third sign shared among other two-sign prefix pairs?
    def objects(w):
        return {re.sub(r'(?<=\d)[ab]$','',v) for v in A[w]}
    rest=no_ph-{jar}
    pairs=[(s,w)for s in rest if len(s)==4 for w in rest if len(w)>=5 and w[:2]==s[:2] and objects(s).isdisjoint(objects(w))]
    results['other_pairs']={}
    for tag,rows in [('any',pairs),('six',[(s,w)for s,w in pairs if len(w)==6])]:
        results['other_pairs'][tag]=dict(total=len(rows),first_three=sum(s[:3]==w[:3]for s,w in rows),
             first_four=sum(s==w[:4] for s,w in rows),prefixes=len({s[:2]for s,w in rows}))
    assert (len(solutions['A']), len(solutions['KN']), len(solutions['PY'])) == (2, 2, 0)
    assert len(results['fixed_over_all_maps'])==8
    assert len(results['fixed_with_PH_extension'])==10
    results['inputs']={p:digest(OLD/p) for p in ('names/shapes.tsv','verify/index.json','formal/topology.json')}
    return results

if __name__=='__main__':
    if sys.argv[1:] not in ([], ['--save']):
        sys.exit("Run study.py [--save]")
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)
        res=json.loads(json.dumps(inspect(out)))
        if sys.argv[1:]==['--save']:
            (HERE/'queries').mkdir(exist_ok=True)
            for p in out.glob('*.smt2'):shutil.copyfile(p,HERE/'queries'/p.name)
            (HERE/'results.json').write_text(json.dumps(res,indent=2)+'\n')
        else:
            assert res==load(HERE/'results.json')
            # Re-evaluate saved queries separately to tolerate different witness order.
            for p in (HERE/'queries').glob('*.smt2'):
                src=p.read_text()
                var=' '.join(re.findall(r'^\(declare-const (\w+) Real\)$',src,re.M))
                clauses=dict(re.findall(r'^; (.+)\n\(assert (.+)\)$',src,re.M))
                expect='sat' if '(get-value ' in src else 'unsat'
                replayed=out/'replay.txt'
                assert query(var,clauses,replayed)['status']==expect,p
                assert replayed.read_text()==src,p
            assert {p.name for p in out.glob('*.smt2')}=={p.name for p in (HERE/'queries').glob('*.smt2')}
        print('C058',version,len(list(out.glob('*.smt2'))),'queries, Z3 and exact joins agree')
