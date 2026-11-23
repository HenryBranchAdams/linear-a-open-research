"""Reproducible specificity audit, not a language decipherer.

The permissive comparisons below are test assumptions. They are not recovered
Linear A sound laws. No word receives an English meaning from edit distance.
"""
from __future__ import annotations
import csv, hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NONLEXICAL={'GRA','VIN','OLE','OLIV','AROM','CYP','VIR','HIDE','TELA','VS'}
SIGN=re.compile(r'(?:[A-Z]{1,3}[23]?|\*[0-9]{2,3}[A-Z]?)\Z')
CV=re.compile(r'([BCDFGHJKLMNPQRSTVWXYZ]+)([AEIOU])\Z')

def tokens(form:str)->tuple[str,...]:
    return tuple(form.upper().split('-'))

def eligible(form:str)->bool:
    return bool(form) and all(SIGN.fullmatch(x) and x not in NONLEXICAL for x in tokens(form))

def edit_distance(a:tuple[str,...],b:tuple[str,...])->int:
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1):
            cur.append(min(cur[-1]+1,prev[j]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]

def final_vowel_match(a:tuple[str,...],b:tuple[str,...])->bool:
    if not a or len(a)!=len(b) or a[:-1]!=b[:-1]:return False
    if a[-1]==b[-1]:return True
    ma,mb=CV.fullmatch(a[-1]),CV.fullmatch(b[-1])
    return bool(ma and mb and ma[1]==mb[1])

def match(a:tuple[str,...],b:tuple[str,...],rule:str)->bool:
    if rule=='exact':return a==b
    if rule=='final_vowel':return final_vowel_match(a,b)
    if rule=='final_vowel_and_optional_A':
        return final_vowel_match(a,b) or (len(a)>1 and a[0]=='A' and final_vowel_match(a[1:],b))
    raise ValueError('Unknown matching rule: '+rule)

def specificity(words:set[tuple[str,...]],target:tuple[str,...])->dict:
    return {r:sorted('-'.join(w) for w in words if match(w,target,r)) for r in
            ('exact','final_vowel','final_vowel_and_optional_A')}

def dump(name:str,obj)->None:
    (ROOT/'results'/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def run()->dict:
    raw=(ROOT/'data/screening_index.csv').read_bytes()
    with (ROOT/'data/screening_index.csv').open(newline='',encoding='utf-8') as f:idx=list(csv.DictReader(f))
    words={tokens(r['label']) for r in idx if eligible(r['label'])}
    obs=json.loads((ROOT/'data/observations.json').read_text())
    sources={s['id'] for s in json.loads((ROOT/'data/sources.json').read_text())}
    if len({o['id'] for o in obs})!=len(obs):raise ValueError('Duplicate observations')
    for o in obs:
        if o['source_id'] not in sources:raise ValueError('Unlinked source')
        # Ensure a metadata-only/proposed identity is not promoted to a translated role.
        if o['actor_role'] is not None or o['action'] is not None:
            raise ValueError('Independent semantic finding must be audited before use')
    target=tokens('TA-NA-TO')
    candidate_forms=['TA-NA-TE','TA-NA-TI','A-TA-NA-TE']
    comparison=[]
    for f in candidate_forms:
        w=tokens(f)
        comparison.append({'form':f,'sign_edit_distance_to_TA_NA_TO':edit_distance(w,target),
            **{r:match(w,target,r) for r in ('exact','final_vowel','final_vowel_and_optional_A')}})
    matches=specificity(words,target)
    dump('anchor_specificity.json',{'target':'TA-NA-TO','target_status':'Reported Linear B personal name',
      'rules_are_explicit_assumptions_not_sound_laws':True,'candidate_comparison':comparison,
      'index_matches':matches,'TI_uniquely_identified_by_final_vowel_rule':matches['final_vowel']==['TA-NA-TI'],
      'interpretation':'Context, not this matching rule alone, must distinguish the candidates.'})

    ids={'za10_tanate','za10_atanate','ht7_tanati','ht10_tanati','ht98_tanati'}
    selected=[o for o in obs if o['id'] in ids]
    bysite=defaultdict(Counter)
    for o in selected:bysite[o['site']][tokens(o['form'])[-1]]+=1
    site_map={s:dict(c) for s,c in sorted(bysite.items())}
    dump('site_confound.json',{'observations':[o['id'] for o in selected],
      'occurrence_table':site_map,'independent_tablets':sorted({o['document'].split()[0] for o in selected}),
      'within_site_final_sign_contrast':any(len(c)>1 for c in bysite.values()),
      'warning':'Counts are descriptive. Repeated word tokens and same-tablet entries are not independent experiments.',
      'role_variable_observed':False})
    # Prospective observations differ in what they would establish. This is a
    # hand-declared prediction ledger, not estimated probabilities or model selection.
    predictions=[
     {'test':'Independently read TI in ZA9','result_now':'Not obtained',
      'would_establish':'A prefixed TI spelling at Zakros; reject strict TE-only-in-ZA rule for this sample.',
      'would_not_establish':'Meaning of TI, identity of word base, or an action.'},
     {'test':'Independently read TE in ZA9','result_now':'Only tentative editorial suggestion',
      'would_establish':'Another A-TA-NA-TE witness.',
      'would_not_establish':'Missing A-TA-NA-TI form or transfer direction.'},
     {'test':'A-TA-NA-TI in frozen index','result_now':'Present' if tokens('A-TA-NA-TI') in words else 'Not present',
      'would_establish':'A string occurrence only; boundaries and source must then be checked.',
      'would_not_establish':'An independently validated grammatical paradigm.'},
     {'test':'Correlated TE/TI change for a second identified base, with independently identified roles','result_now':'No qualifying witness assembled',
      'would_establish':'Evidence for a productive role-sensitive contrast if independently replicated.',
      'would_not_establish':'An action verb unless separately anchored.'}
    ]
    dump('prediction_ledger.json',predictions)
    with (ROOT/'results/claim_ledger.csv').open('w',newline='',encoding='utf-8') as f:
      claims=json.loads((ROOT/'data/claim_ledger.json').read_text())
      wr=csv.DictWriter(f,fieldnames=list(claims[0]));wr.writeheader();wr.writerows(claims)
    summary={'iteration':8,'index_rows':len(idx),'eligible_distinct_index_strings':len(words),
      'index_sha256':hashlib.sha256(raw).hexdigest(),'observation_records':len(obs),
      'independent_action_identified':False,'independent_source_or_recipient_identified':False,
      'original_sentence_goal_achieved':False,'TI_not_uniquely_selected_by_relaxed_name_matching':
       len(matches['final_vowel'])>1 and 'TA-NA-TI' in matches['final_vowel'],
      'current_research_priority':'Test person-related designation hypothesis before assigning TE/TI case roles.'}
    dump('summary.json',summary);return summary
if __name__=='__main__':print(json.dumps(run(),indent=2,ensure_ascii=False))
