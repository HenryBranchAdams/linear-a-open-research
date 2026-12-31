"""Small finite language comparison for the IO Za contrast. No external modules."""
from pathlib import Path
import itertools as it, csv, json

root = Path(__file__).resolve().parent
with (root/'forms.csv').open(encoding='utf8') as f:
    forms = {row['code']:tuple(row['group'].split('-')) for row in csv.DictReader(f)}
def string(x): return '-'.join(x)

def common(setid):
    candidates = []
    # Nonempty written span with at least one sign on each side, anchored on A301.
    for code in setid:
        w = forms[code]
        candidates.append({w[i:j] for i in range(1,len(w)-1) for j in range(i+1,len(w))
                           if '*301' in w[i:j]})
    return sorted(string(s) for s in set.intersection(*candidates))

def pairs(edges):
    return list(it.combinations(sorted(edges),2))

def graph(seq):
    # For each context, remove I-*301 and retain the complete left and right flank.
    edges = set()
    for key in seq:
        w=forms[key]
        p=w.index('*301')
        assert w[p-1]=='I'
        edges.add((w[:p-1],w[p+1:]))
    left, right = map(set,zip(*edges))
    cycles = [(l,m,r,s) for l,m in pairs(left) for r,s in pairs(right)
              if {(l,r),(l,s),(m,r),(m,s)}<=edges]
    holes=[]
    for l,m in pairs(left):
        for r,s in pairs(right):
            missing={(l,r),(l,s),(m,r),(m,s)}-edges
            if len(missing)==1: holes.extend(missing)
    return dict(left=len(left),right=len(right),edges=len(edges),
                squares=len(cycles),three_corner_trials=len(holes))

def free(cuts,seq,reverse=False):
    """Unrestricted recombination of three position-specific lists."""
    pieces = [set() for _ in range(3)]
    for key in seq:
        w=forms[key]
        i,j=cuts
        chunks=(w[:i],w[i:j],w[j:])
        assert all(chunks)
        if reverse: chunks=tuple(x[::-1] for x in chunks[::-1])
        for a,b in zip(pieces,chunks):a.add(b)
    language={x+y+z for x,y,z in it.product(*pieces)}
    if reverse: language={w[::-1] for w in language}
    return language,pieces

def score(cuts,seq):
    language,pieces=free(cuts,seq)
    observed={forms[key] for key in seq}
    held_out=[key for key in seq if forms[key] in free(cuts,seq.replace(key,''))[0]]
    assert observed<=language and free(cuts,seq,True)[0]==language
    return dict(cuts=list(cuts),inventory=[len(x) for x in pieces],
                lexicon_signs=sum(len(z) for x in pieces for z in x),
                forms=len(language),extra=len(language-observed),recovered=held_out)

def all_scores(seq):
    short=min(len(forms[k]) for k in seq)
    return [score(cuts,seq) for cuts in it.combinations(range(1,short),2)]

def clusters(seq):
    classes={}
    short=min(len(forms[k]) for k in seq)
    for cuts in it.combinations(range(1,short),2):
        lang=frozenset(free(cuts,seq)[0])
        classes.setdefault(lang,[]).append(cuts)
    return list(classes.values())

def gap_choice(seq, left, right):
    out={}
    for cuts in [(2,4),(3,4),(2,3),(1,4)]:
        lang,_=free(cuts,seq)
        slots=sorted(string(w[len(left):-len(right)]) for w in lang
                     if len(w)==len(left)+len(right)+2 and w[:len(left)]==left and w[-len(right):]==right)
        out[str(cuts)] = slots
    return out

seqs=['WEDJTU','WEDJTUR','WETUR','WTUR','WEDJTURV']
out={}
for seq in seqs:
    sols=all_scores(seq)
    item=dict(common_anchored=common(seq.replace('R','')),models=sols,equivalence=clusters(seq))
    if 'V' not in seq: item['flanks']=graph(seq.replace('R',''))
    out[seq]=item
    print(seq, item['common_anchored'],item.get('flanks',''), 'equivalence',item['equivalence'])
    for row in sols: print(row)
print('New contrasts, 2-sign centre inside U-TI-NU')
for left in [('TA','NA'),('A','TA'),('JA','TA')]:
    print(string(left),gap_choice('WEDJTUR',left,('U','TI','NU')))
print('Hold out each form including the competitor')
for key in 'WEDJTUR':
    w=forms[key]
    print(key,gap_choice('WEDJTUR'.replace(key,''),w[:2],w[4:]))
# Separate diagnostic: can the two models produce a complete vs crossed variant in the same frame?
seq='WEDJTUR'
whole=free((2,4),seq)[0]
split=free((3,4),seq)[0]
print('intersection, whole alone, split alone',len(whole&split),len(whole-split),len(split-whole))
with (root/'forecasts.csv').open('w',newline='',encoding='utf8') as f:
    doc=csv.writer(f,lineterminator='\n')
    doc.writerow(['form','attested_in_selection','pair_as_middle','split_pair'])
    for w in sorted(whole|split):
        doc.writerow([string(w),int(w in [forms[k] for k in seq]),int(w in whole),int(w in split)])
(root/'models.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
# Include right-aligned and one-boundary-from-each-end alternatives.
def align(w,how,i,j):
    if how=='L':return i,j
    if how=='R':return len(w)-j,len(w)-i
    return i,len(w)-j
def candidates(seq):
    small=min(len(forms[k]) for k in seq)
    for i,j in it.combinations(range(1,small),2):
        yield ('L',i,j)
        yield ('R',i,j)
        yield ('B',i,small-j)
def mixed(seq,cuts):
    entries = [set() for _ in range(3)]
    for k in seq:
        w=forms[k]
        i,j=align(w,*cuts)
        assert 0<i<j<len(w)
        for col,z in zip(entries,(w[:i],w[i:j],w[j:])):col.add(z)
    language={x+y+z for x,y,z in it.product(*entries)}
    size=sum(len(w) for col in entries for w in col)
    return language,size
print('Alternative alignments')
with (root/'aligned.csv').open('w',newline='',encoding='utf8') as f:
    doc=csv.writer(f,lineterminator='\n')
    doc.writerow(['set','alignment','i','j','lexicon_signs','forms','recovered','exact_new_centre'])
    for seq in seqs:
        rows=[]
        for cuts in candidates(seq):
            lang,size=mixed(seq,cuts)
            recovered=[];unique=[]
            for k in seq:
                train=seq.replace(k,'')
                x=mixed(train,cuts)[0]
                if forms[k] not in x:continue
                recovered.append(k)
                unseen=x-{forms[b] for b in train}
                t=forms[k]
                if len([u for u in unseen if len(u)==len(t) and u[:2]==t[:2] and u[4:]==t[4:]])==1:unique.append(k)
            doc.writerow([seq,*cuts,size,len(lang),''.join(recovered),''.join(unique)])
            rows.append((size,len(lang),cuts,''.join(recovered),''.join(unique)))
        print(seq,'minimum signs',sorted(rows)[:3],'fewest outputs',min(rows,key=lambda z:z[1]),'most recovered',max(rows,key=lambda z:len(z[3])))
print("Nested choice before checking held-out string")
with (root/'nested.csv').open('w',newline='',encoding='utf8') as f:
    doc=csv.writer(f,lineterminator='\n')
    doc.writerow(['set','omitted','min_signs','minimizers','in_any','in_all','proposed_new_centres'])
    for seq in seqs:
        for k in seq:
            train=seq.replace(k,'')
            # fixed candidates for shortest length five, even if omitted item is the only length five
            scored={cuts:mixed(train,cuts) for cuts in candidates('T')}
            best=min(cost for lang,cost in scored.values())
            minimizers=[cuts for cuts,(lg,cost) in scored.items() if cost==best]
            possible=[scored[cuts][0] for cuts in minimizers]
            hit=[forms[k] in l for l in possible]
            t=forms[k]
            new=set.union(*possible)-{forms[j] for j in train}
            opts=sorted(string(u[2:4]) for u in new if len(u)==len(t) and u[:2]==t[:2] and u[4:]==t[4:])
            row=[seq,k,best,' '.join('%s%d%d'%x for x in minimizers),int(any(hit)),int(all(hit)),' '.join(opts)]
            doc.writerow(row)
            if any(hit) or seq=='WEDJTUR':print(*row)
# Optional literal whole-label check of additional generated strings.
import sys
if len(sys.argv)>1:
    idx=Path(sys.argv[1])
    extras={string(w) for w in (whole|split)-{forms[k] for k in 'WEDJTUR'}}
    raw=[json.loads(line) for line in idx.read_text(encoding='utf8').splitlines()]
    hits=[(r['id'],token[2]) for r in raw for token in r['tokens'] if token[2] in extras]
    print('Optional prior-index check',len(raw),'records',len(extras),'extra spellings, whole-label matches',hits)
