#!/usr/bin/env python3
"""Iterations 24–25: exact attestations, entity evidence, and cohort overlap.

The input is a discovery index, not a critical edition. No gloss or translation
is read. Token identity is distinct from referent identity throughout.
Run from project root: python code/entity_identity.py
"""
from pathlib import Path
import hashlib, itertools, json, random, re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/discovery_snapshot.json'
D = json.loads(INPUT.read_text())
OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)
SKIP = {'\n', '𐄁', '—'}
DAMAGE = '\U0001076b'
FUNCTION = {'KI-RO', 'KU-RO', 'PO-TO-KU-RO', 'SA-RA₂'}
FRACTIONS = {'¹⁄₂','¹⁄₄','³⁄₄','¹⁄₈','¹⁄₅','²⁄₅','³⁄₅','⁴⁄₅','¹⁄₃','²⁄₃'}
CANDIDATES = [
 ('PA-I-TO','external_place','pa-i-to','Phaistos; independently secure Linear B place identification; Linear A transfer remains inference'),
 ('MA-DI','exact_LB_personal_name','ma-di','Hallager catalogue confirms Linear B personal-name classification; two-sign identity does not establish the same person'),
 ('KU-PA₃-NU','nonfinal_and_final_LB_similarity','ka-pa3-no','Both initial and final vowels differ'),
 ('KU-KU-DA-RA','nonfinal_and_final_LB_similarity','ku-ka-da-ro','Internal and final vowels differ'),
 ('TE-JA-RE','final_LB_similarity','te-ja-ro','Final vowel differs'),
 ('NA-DA-RE','nonfinal_and_final_LB_similarity','no-da-ro','Initial and final vowels differ'),
 ('KI-DA-RO','exact_uncertain_LB_name','ki-da-ro','Linear B personal-name status expressly uncertain in Davis–Valério'),
 ('DI-KI-SE','contextual_recurrence',None,'No independent personal-name identification used; HT87/117 same label and headings'),
 ('U-SU','exact_uncertain_LB_name','u-su','Linear B classification obscure, possibly personal'),
 ('PA-JA-RE','final_LB_similarity','pa-ja-ro','Final vowel differs'),
 ('KU-RU-KU','final_LB_similarity','ku-ru-ka','Final vowel differs'),
 ('WA-DU-NI-MI','partial_name_family_similarity',None,'Shares initial material with proposed LB name family; not a full exact match'),
 ('TA-NA-TI','final_LB_similarity','ta-na-to','Final vowel differs; no unique referent link to TA-NA-TE assumed'),
 ('TA-NA-TE','target_without_external_identity',None,'No identity merger with TA-NA-TI or A-TA-NA-TE'),
 ('A-TA-NA-TE','target_without_external_identity',None,'No identity merger with TA-NA-TI or TA-NA-TE'),
]

def rawflag(s):
    return bool(DAMAGE in s or any(x in s for x in '[]?'))

def following(doc, i):
    t = doc['transliteratedWords']; raw = doc.get('words',[])
    j=i+1
    while j<len(t) and t[j] in SKIP:j+=1
    vals=[]
    k=j
    while k<len(t) and (re.fullmatch(r'\d+',t[k]) or t[k] in FRACTIONS):
        vals.append(t[k]);k+=1
    return {'next_token':t[j] if j<len(t) else None,
            'quantity_tokens':vals,
            'token_after_parsed_quantity':t[k] if k<len(t) else None,
            'unparsed_numeric_tail_possible':bool(vals and k<len(t) and t[k] not in SKIP and not lexical(t[k])),
            'strict_unit_one':vals==['1'] and not any(rawflag(x) for x in raw[i:k]),
            'raw_damage_or_uncertainty':any(rawflag(x) for x in raw[i:max(k,i+1)]),
            'span':t[max(0,i-3):min(len(t),max(k,i+4))]}

def attest(term):
    out=[]
    for key,doc in D.items():
        for i,t in enumerate(doc['transliteratedWords']):
            if t!=term:continue
            out.append({'record':key,'token_index':i,'support':doc['support'],
                        'raw_token':doc.get('words',[])[i],
                        'record_contains_VIR':any(x.startswith('VIR') for x in doc['transliteratedWords']),
                        **following(doc,i)})
    return out

def lexical(t):
    # Multi-sign labels only; excludes compound commodity and person logograms.
    return '-' in t and '+' not in t and t not in FUNCTION and bool(re.fullmatch(r'[A-Z0-9*₀-₉-]+',t))

def rows(doc,strict=False):
    out=[]
    for i,t in enumerate(doc['transliteratedWords']):
        if not lexical(t):continue
        nxt=following(doc,i)
        if not nxt['quantity_tokens']:continue
        if strict and nxt['raw_damage_or_uncertainty']:continue
        out.append((t,i,nxt))
    return out

def jaccard(a,b):return len(a&b)/len(a|b) if a|b else 0

evidence=[]
for term,kind,lb,limit in CANDIDATES:
    a=attest(term)
    evidence.append({'term':term,'external_evidence':kind,'LB_comparator':lb,'limit':limit,
                     'token_count':len(a),'record_count':len({x['record'] for x in a}),
                     'flagged_occurrences':sum(x['raw_damage_or_uncertainty'] for x in a),
                     'attestations':a})
iteration24={'input_sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),
             'records':len(D),'candidates':evidence,
             'negative_controls':{x:attest(x) for x in ['KI-RO','KU-RO','MA-KA-RI-TE','*21F-TU-NE']},
             'interpretive_limits':[
                 'VIR anywhere on a record is not a local determinative for every label.',
                 'Name types cannot identify the same historical person across scripts.',
                 'Exact label match is not entity identity; no suffix matching or semantic merging.',
                 'Quantity context includes source uncertainty; no computed amounts are promoted here.']}
(OUT/'entity_identity_24.json').write_text(json.dumps(iteration24,ensure_ascii=False,indent=2,sort_keys=True)+'\n')

# Prespecified pairs following iteration24 source evidence, plus positive and
# negative document controls. No pair is selected by its permutation result.
PAIRS=[('HT87','HT117b'),('HT88','HT117a'),('HT1','HT117a'),
       ('HT85b','HT97a'),('HT85a','HT122a'),('HT9a','HT9b'),
       ('HT85a','HT85b'),('HT117a','HT117b'),('HT88','HT94b')]

def analyze(strict):
    sets={k:{r[0] for r in rows(v,strict)} for k,v in D.items()
          if k.startswith('HT') and v['support']=='Tablet'}
    sets={k:v for k,v in sets.items() if v}
    freq=Counter(x for s in sets.values() for x in s)
    pairs=[]
    for a,b in PAIRS:
        sa,sb=sets.get(a,set()),sets.get(b,set())
        pairs.append({'a':a,'b':b,'n_a':len(sa),'n_b':len(sb),'common':sorted(sa&sb),
                      'overlap':len(sa&sb),'jaccard':jaccard(sa,sb)})
    # Uniform simple bipartite double-edge-swap chain; preserves each face's
    # label count and every label's frequency across faces. Diagnostic only:
    # selected tablets and edition-dependence prohibit confirmatory p-values.
    keys=sorted(sets); ss=[set(sets[k]) for k in keys]; lookup={k:i for i,k in enumerate(keys)}
    edges=[(i,t) for i,s in enumerate(ss) for t in sorted(s)]
    rng=random.Random(24025 if not strict else 24026)
    n_samples=1000; burn=100*len(edges); step=10*len(edges)
    accepted=0;attempted=0
    def swap(n):
        nonlocal accepted,attempted
        for _ in range(n):
            attempted+=1; x,y=rng.randrange(len(edges)),rng.randrange(len(edges))
            i,a=edges[x];j,b=edges[y]
            if i==j or a==b or b in ss[i] or a in ss[j]:continue
            ss[i].remove(a);ss[i].add(b);ss[j].remove(b);ss[j].add(a)
            edges[x]=(i,b);edges[y]=(j,a);accepted+=1
    swap(burn)
    null=[[] for _ in PAIRS]; max_null=[]
    for _ in range(n_samples):
        swap(step)
        for q,(a,b) in enumerate(PAIRS):
            null[q].append(len(ss[lookup[a]]&ss[lookup[b]]) if a in lookup and b in lookup else 0)
        max_null.append(max(v[-1] for v in null))
    for q,p in enumerate(pairs):
        p.update({'null_mean_overlap':sum(null[q])/n_samples,
                  'null_tail_fraction_plus_one':(1+sum(x>=p['overlap'] for x in null[q]))/(n_samples+1),
                  'null_histogram':dict(sorted(Counter(null[q]).items()))})
    assert [len(s) for s in ss]==[len(sets[k]) for k in keys]
    assert Counter(x for s in ss for x in s)==freq
    ranking=[]
    for a,b in itertools.combinations(keys,2):
        common=sets[a]&sets[b]
        if common:ranking.append({'a':a,'b':b,'overlap':len(common),'jaccard':jaccard(sets[a],sets[b]),'common':sorted(common)})
    ranking.sort(key=lambda v:(-v['overlap'],-v['jaccard'],v['a'],v['b']))
    return {'strict_raw_filter':strict,'faces':len(sets),'unique_labels':len(freq),'incidences':len(edges),
            'sets':{k:sorted(v) for k,v in sets.items()},'label_face_frequency':dict(freq),
            'prespecified_pairs':pairs,'exploratory_top_pairs':ranking[:30],
            'null':{'samples':n_samples,'seed':24026 if strict else 24025,'burn_attempts':burn,
                    'attempts_between_samples':step,'total_attempts':attempted,'accepted_swaps':accepted,
                    'row_and_column_margins_preserved':True,
                    'warning':'Descriptive permutation diagnostic, not calibrated proof: connected support/mixing not proved; inherited pairs selected from prior literature.'}}

iteration25={'input_sha256':iteration24['input_sha256'],'selection_rule':'Exact multi-sign label immediately followed by integer/fraction, skipping newline/divider; no glosses; excludes explicit accounting operators KI-RO/KU-RO/PO-TO-KU-RO/SA-RA2.',
             'broad':analyze(False),'strict':analyze(True)}
(OUT/'entity_cohorts_25.json').write_text(json.dumps(iteration25,ensure_ascii=False,indent=2,sort_keys=True)+'\n')

# Follow-up selected by the exploratory overlap ranking, before source checking.
# Commodity mediation is retained explicitly rather than hiding the missed rows.
def commodity(t):
    return t.split('+')[0] in {'GRA','VIN','OLE','OLIV','CYP','VIR','OVIS','CAP','BOS','SUS'}

def mediated_rows(key):
    d=D[key];t=d['transliteratedWords'];raw=d['words'];out=[]
    for i,label in enumerate(t):
        if not lexical(label):continue
        j=i+1
        while j<len(t) and t[j] in SKIP:j+=1
        c=t[j] if j<len(t) and commodity(t[j]) else None
        f=following(d,j if c else i)
        if not f['quantity_tokens']:continue
        out.append({'label':label,'token_index':i,'explicit_commodity':c,
                    'quantity_tokens':f['quantity_tokens'],
                    'raw_flag':rawflag(raw[i]) or f['raw_damage_or_uncertainty']})
    return out

follow={k:mediated_rows(k) for k in ['HT86a','HT95a','HT95b']}
vectors={k:{r['label']:int(r['quantity_tokens'][0]) for r in v if len(r['quantity_tokens'])==1 and r['quantity_tokens'][0].isdigit()} for k,v in follow.items()}
common5=sorted(set(vectors['HT86a'])&set(vectors['HT95b']))
assignment_trials=list(itertools.permutations(common5))
factor_two_count=sum(all(vectors['HT86a'][x]==2*vectors['HT95b'][y] for x,y in zip(common5,p)) for p in assignment_trials)
def compare(a,b):
    from fractions import Fraction
    shared=[r['label'] for r in follow[a] if r['label'] in vectors[b]]
    order_b=[r['label'] for r in follow[b] if r['label'] in shared]
    inv=sum(order_b.index(shared[i])>order_b.index(shared[j]) for i in range(len(shared)) for j in range(i+1,len(shared)))
    ratios={x:str(Fraction(vectors[a][x],vectors[b][x])) for x in shared}
    diff={x:vectors[a][x]-vectors[b][x] for x in shared}
    return {'a':a,'b':b,'shared_labels':shared,'differences_a_minus_b':diff,
            'ratios_a_over_b':ratios,'uniform_multiplier_fits':len(set(ratios.values()))==1,
            'unchanged_amounts_all_labels':all(x==0 for x in diff.values()),
            'a_componentwise_le_b':all(x<=0 for x in diff.values()),
            'b_componentwise_le_a':all(x>=0 for x in diff.values()),
            'order_inversions':inv,'comparable_pairs':len(shared)*(len(shared)-1)//2}
followup={'selection':'Exploratory follow-up, selected by direct-label overlap; no confirmatory significance claim',
          'rows':follow,'vectors':vectors,
          'comparisons':[compare('HT95a','HT95b'),compare('HT86a','HT95b'),compare('HT86a','HT95a')],
          'visible_face_sums':{k:sum(v.values()) for k,v in vectors.items()},
          'primary_source_notes':{
              'HT86a':'GORILA I p135: horizontal rule before A-DU; GRA compounds differ between two blocks; MI-NU-TE final sign has editorial note.',
              'HT95':'GORILA I p155: line2 of faceb has a difficult unquantified sign with multiple proposed readings; facea includes writing over erasures. Raw-index flags do not capture these notes.'},
          'counterfactual_label_permutation':{
              'HT86a_vs_HT95b_shared_five':{'permutations':len(assignment_trials),'factor_two_survives':factor_two_count,
                  'reason':'All five shared HT86a amounts are 20 and all HT95b amounts 10; reassignment of labels cannot alter the ratio.'}},
          'QA_QE_identity_sensitivity':{'strict':'QA-RA2-WA and QE-RA2-U are not merged',
              'hypothetical_merge_sixth_ratio':'1','uniform_factor_two_survives_if_merged':False},
          'role_identification':{'externally_anchored_transaction_direction':False,
              'compatible_families':['different commodity or class accounts','different accounting occasions','allocation quantities','contribution quantities'],
              'rejected_numeric_models':['single uniform multiplier over all six HT95a/b members','unchanged amount for each member on both HT95 faces'],
              'unknowns':['commodity scope on HT95b','chronological order of accounts','meaning of headings','real-world type of the six labels']}}
(OUT/'entity_cohort_followup_25.json').write_text(json.dumps(followup,ensure_ascii=False,indent=2,sort_keys=True)+'\n')

def object_null(omit_editorial_candidate=False):
    """Added after recovered iteration010: hold out Q and collapse physical faces.

    The known HT86/95 packet is not claimed as a discovery. This separately
    controls ubiquitous members, matched list size, and duplicate object faces.
    """
    omit={'QE-RA₂-U','QA-RA₂-WA'}
    if omit_editorial_candidate:omit.add('MI-NU-TE')
    obs={}
    for k,v in D.items():
        if not k.startswith('HT') or v['support']!='Tablet':continue
        obj=re.sub(r'[a-z]$','',k)
        labels={r['label'] for r in mediated_rows(k)}-omit
        if labels:obs.setdefault(obj,set()).update(labels)
    keys=sorted(obs);lookup={k:i for i,k in enumerate(keys)}
    ss=[set(obs[k]) for k in keys]
    edges=[(i,t) for i,s in enumerate(ss) for t in sorted(s)]
    counts=Counter(t for s in ss for t in s)
    rng=random.Random(25008695);attempts=0;accept=0
    def swap(n):
        nonlocal attempts,accept
        for _ in range(n):
            attempts+=1;x,y=rng.randrange(len(edges)),rng.randrange(len(edges))
            i,a=edges[x];j,b=edges[y]
            if i==j or a==b or b in ss[i] or a in ss[j]:continue
            ss[i].remove(a);ss[i].add(b);ss[j].remove(b);ss[j].add(a)
            edges[x]=(i,b);edges[y]=(j,a);accept+=1
    possible=list(itertools.combinations(range(len(keys)),2))
    def maxover():return max(len(ss[i]&ss[j]) for i,j in possible)
    observed=obs['HT86']&obs['HT95'];obs_max=maxover()
    swap(100*len(edges));tails=[];globaltails=[]
    for _ in range(1000):
        swap(10*len(edges))
        tails.append(len(ss[lookup['HT86']]&ss[lookup['HT95']]))
        globaltails.append(maxover())
    assert [len(s) for s in ss]==[len(obs[k]) for k in keys]
    assert Counter(t for s in ss for t in s)==counts
    return {'post_recovery_delta':'Degree-preserving, commodity-aware, Q-held-out, physical-object-collapsed overlap diagnostic; known packet reproduced, not discovered',
            'seed':25008695,'samples':1000,'objects':len(obs),'unique_labels':len(counts),'incidences':len(edges),
            'withheld_labels':sorted(omit),'object_collapsing':'Terminal lowercase face letter removed; joined-number labels otherwise unchanged',
            'target_object_sets':{k:sorted(obs[k]) for k in ['HT86','HT95']},'target_overlap':len(observed),
            'target_common':sorted(observed),'observed_global_max':obs_max,
            'target_null_histogram':dict(sorted(Counter(tails).items())),
            'max_overlap_any_pair_null_histogram':dict(sorted(Counter(globaltails).items())),
            'target_tail_count':sum(v>=len(observed) for v in tails),
            'global_tail_count':sum(v>=len(observed) for v in globaltails),
            'tail_fractions_plus_one':{'target':(1+sum(v>=len(observed) for v in tails))/1001,
                                      'global_max':(1+sum(v>=len(observed) for v in globaltails))/1001},
            'accepted_swaps':accept,'attempted_swaps':attempts,'margins_preserved':True,
            'limitations':['Literature-selected target; exploratory diagnostic only','No verified convergence or mixing proof','All objects are one archive; administrative subgroups not exchangeable','Counts do not establish labels as people or source/recipient roles','Critical-edition uncertainty not fully represented by raw index'],
            'interpretation':'Distinctive administrative packet under this null; not probability that proposed translation or historical identity is correct'}

object_result=object_null()
object_result['sensitivity_excluding_MI_NU_TE']=object_null(True)
(OUT/'entity_object_null_25.json').write_text(json.dumps(object_result,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
print(json.dumps({'iteration24':[(x['term'],x['token_count'],x['flagged_occurrences']) for x in evidence],
                  'iteration25':{b:{'faces':iteration25[b]['faces'],'labels':iteration25[b]['unique_labels'],
                                     'pairs':iteration25[b]['prespecified_pairs'],
                                     'top_pairs':iteration25[b]['exploratory_top_pairs'][:8]} for b in ['broad','strict']}},ensure_ascii=False,indent=2))
