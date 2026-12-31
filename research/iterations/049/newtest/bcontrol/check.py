"""Run with Python 3.9+ and the pinned DĀMOS snapshot as sole argument.
Derived data report events, row labels and exclusion context, not full texts.
"""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path
source=Path(sys.argv[1]).read_bytes()
digest=hashlib.sha256(source).hexdigest()
assert digest=='eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2'
data=json.loads(source)
sites={'Knossos':'KN','Pylos':'PY'}
docs=[d for d in data['documents'] if d['site'] in sites and d['support']=='tablet']
targets=['NI','VIN','GRA','HORD']
pairs=['NI VIN','VIN NI','GRA NI','NI GRA','HORD NI','NI HORD']
# Observed NI continuations include uppercase bare names, and numeric logograms.
sign=re.compile(r'(?:[A-Z]{2,}|\*[0-9]{3})(?::[mf])?(?:[+±][A-Z]+)?$')
def norm(t):
    return t.replace('̣','').strip('⟦⟧[]')
def number(t):return re.fullmatch('[0-9]+',t)
def consume(ts,i):
    """One amount, stopping before another sign, word or gap. Do not accept
    an integer prefix if another damaged numeral or metrological unit follows."""
    s=i
    if i<len(ts) and number(ts[i]): i+=1
    while i+1<len(ts) and ts[i] in ['S','T','V','Z'] and number(ts[i+1]):i+=2
    if i==s: return None
    if i<len(ts):
        tail=norm(ts[i])
        if tail in ['S','T','V','Z'] or number(tail): return None
        if ts[i].startswith('⟦') and tail: return None
    return i
def edges(first,second=None):
    """Adjacent pair positions and amounts. If second is set require a line boundary at the join."""
    for i,a in enumerate(first):
        if not sign.fullmatch(a): continue
        j=consume(first,i+1)
        if j is None: continue
        if second is not None and j!=len(first): continue
        nxt,k=(first,j) if second is None else (second,0)
        if k>=len(nxt) or not sign.fullmatch(nxt[k]):continue
        b=nxt[k]
        if 'NI' not in (a,b):continue
        m=consume(nxt,k+1)
        if m is None:continue
        yield [a,b,' '.join(first[i+1:j]),' '.join(nxt[k+1:m])]
def breakdown(s,records,ev):
    count=lambda mode:{p:sum(' '.join(x[2:4])==p and mode(x) for x in ev) for p in pairs}
    return {'tablets':len(records),'empty_content':sum(not d['content'].strip() for d in records),
        'bare_tokens':{t:sum(d['content'].split().count(t) for d in records) for t in targets},
        'joint_records_bare':{t:sum({'NI',t}<=set(d['content'].split()) for d in records) for t in targets},
        'joint_records_with_marks':{t:sum({'NI',t}<=set(map(norm,d['content'].split())) for d in records) for t in targets},
        'same_row':count(lambda x:'/' not in x[1]),
        'same_row_integers_only':count(lambda x:'/' not in x[1] and x[4].isdigit() and x[5].isdigit()),
        'line_break_only':count(lambda x:'/' in x[1]),
        'same_row_after_NI':dict(Counter(x[3] for x in ev if '/' not in x[1] and x[2]=='NI'))}
def extra(ts):
    # Additional diagnostics. First, require the following sign only.
    # Second, measure distance through intact signs and amounts on the same row.
    for i,a in enumerate(ts):
        if a not in {'NI','VIN'}:continue
        j=consume(ts,i+1)
        if j is None or j==len(ts):continue
        hop=1
        while j<len(ts) and sign.fullmatch(ts[j]):
            b=ts[j]
            k=consume(ts,j+1)
            if (hop==1 and a=='NI') or {a,b}=={'NI','VIN'}:
                yield [a,b,hop,k is not None]
            if not k:break
            hop+=1
            j=k
inventory={}
other={s:[] for s in sites.values()}
events={s:[] for s in sites.values()}
for d in docs:
    full=d['content'].split()
    if 'NI' not in set(map(norm,full)): continue
    loc=sites[d['site']]
    order=[]; rows=[]
    for n,line in enumerate(d['content'].splitlines(),1):
        ts=line.split(); label='#'+str(n)
        if ts and re.fullmatch(r'\.[0-9a-zA-Z]+',ts[0]): label=ts.pop(0)
        rows.append((label,ts))
        hits=[w for w in ts if norm(w) in targets]
        if hits: order.append(label+' '+' '.join(hits))
        for e in extra(ts): other[loc].append([d['id'],label]+e)
        for edge in edges(ts): events[loc].append([d['id'],label]+edge)
        if n>1:
            prev,pts=rows[-2]
            for edge in edges(pts,ts):events[loc].append([d['id'],prev+'/'+label]+edge)
    inventory[d['id']]=[d['heading_short'],d['scribe'],order]
report={'input_sha256':digest,'meta':data['_meta'],'design_sha256':hashlib.sha256(Path(__file__).with_name('DESIGN.md').read_bytes()).hexdigest(),
 'totals':{s:breakdown(s,[d for d in docs if d['site']==k],events[s]) for k,s in sites.items()},
 'events_id_row_first_second_amount1_amount2':events,
 'additional_id_row_from_to_steps_complete':other,
 'NI_docs_heading_damos_hand_target_only_projection':inventory}
print(json.dumps(report,indent=1,ensure_ascii=False))
