"""Round 7: bounded sign-string screening and occurrence-level constraints.

No English translation or sign-value optimization is performed. Conventional final
CV labels are used to nominate contrasts; a sign-level control verifies that the
main proposed four-form test does not require an exact reconstructed pronunciation.
All counts concern the inherited derivative index, never the complete ancient corpus.
"""
from __future__ import annotations
import csv, hashlib, itertools, json, re
from collections import defaultdict, Counter
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[1]
NONLEXICAL={'GRA','VIN','OLE','OLIV','AROM','CYP','VIR','HIDE','TELA','VS'}
SIGN=re.compile(r'(?:[A-Z]{1,3}[23]?|\*[0-9]{2,3}[A-Z]?)\Z')
CV=re.compile(r'([BCDFGHJKLMNPQRSTVWXYZ]+)([AEIOU])\Z')
Word=tuple[str,...]

def eligible(label:str)->bool:
    return bool(label) and all(SIGN.fullmatch(s) and s not in NONLEXICAL for s in label.split('-'))

def strict(o:dict[str,Any])->bool:
    return (o['left_boundary']==o['right_boundary']=='closed_as_edited'
            and not o['doubtful_positions'] and not o['restored_positions']
            and not o['segmentation_disputed'])

def final_cv_pairs(words:set[Word], min_preceding:int=2)->list[dict[str,Any]]:
    if min_preceding<0:raise ValueError('Negative preceding-sign bound')
    groups=defaultdict(list)
    for w in sorted(words):
        match=CV.fullmatch(w[-1])
        if match and len(w)-1>=min_preceding:
            groups[(w[:-1],match[1])].append(w)
    out=[]
    for (pre,c),forms in sorted(groups.items()):
        for a,b in itertools.combinations(sorted(forms),2):
            out.append({'stable_signs':list(pre),'last_sign_consonant_label':c,
                        'forms':['-'.join(a),'-'.join(b)],'endings':[a[-1],b[-1]]})
    return out

def three_corner_grids(words:set[Word], min_stable:int=2,max_prefix:int=1,
                       vowels:tuple[str,...]=tuple('AEIOU'))->list[dict[str,Any]]:
    if min_stable<1 or max_prefix<0:raise ValueError('Invalid search bound')
    groups=defaultdict(dict)
    for w in sorted(words):
        match=CV.fullmatch(w[-1])
        if not match or match[2] not in vowels:continue
        c,v=match.groups()
        for k in range(max_prefix+1):
            stable=w[k:-1]
            if len(stable)<min_stable:continue
            groups[(stable,c)][(w[:k],v)]=w
    out=[]
    for (stable,c),cells in sorted(groups.items()):
        prefixes=sorted({p for p,v in cells})
        for p1,p2 in itertools.combinations(prefixes,2):
            for v1,v2 in itertools.combinations(vowels,2):
                square=[(p,v) for p in (p1,p2) for v in (v1,v2)]
                found=[x for x in square if x in cells]
                if len(found)<3:continue
                out.append({'stable_signs':list(stable),'last_sign_consonant_label':c,
                    'prefixes':['-'.join(p1),'-'.join(p2)],'vowels':[v1,v2],
                    'observed':['-'.join(cells[x]) for x in found],
                    'missing':['-'.join(p+stable+(c+v,)) for p,v in square if (p,v) not in cells],
                    'filled_cells':len(found)})
    return out

def exact_square(words:set[Word], stable:Word,prefixes:tuple[Word,...], endings:tuple[str,...])->dict[str,Any]:
    cells=[]
    for p,end in itertools.product(prefixes,endings):
        w=p+stable+(end,)
        cells.append({'prefix':'-'.join(p),'ending_sign':end,'form':'-'.join(w),'present_in_supplied_set':w in words})
    return {'cells':cells,'missing':[c['form'] for c in cells if not c['present_in_supplied_set']],
            'missing_cell_count':sum(not c['present_in_supplied_set'] for c in cells)}

def admissible_last_signs(known_sign:str|None,candidates:tuple[str,...])->list[str]:
    """An unread sign is not independent support for whichever rule predicts it."""
    return list(candidates) if known_sign is None else [s for s in candidates if s==known_sign]

def dump(name:str,value:Any)->None:
    (ROOT/'results'/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def run()->dict[str,Any]:
    (ROOT/'results').mkdir(exist_ok=True)
    raw=(ROOT/'data/screening_index.csv').read_bytes()
    with (ROOT/'data/screening_index.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
    words={tuple(r['label'].split('-')) for r in rows if eligible(r['label'])}
    obs=json.loads((ROOT/'data/observations.json').read_text())
    byid={o['id']:o for o in obs}
    if len(byid)!=len(obs):raise ValueError('Duplicate observation IDs')
    sources={s['id'] for s in json.loads((ROOT/'data/sources.json').read_text())}
    for o in obs:
        if o['source_id'] not in sources:raise ValueError('Missing source for '+o['id'])
        for i in o['doubtful_positions']+o['restored_positions']:
            if i<0 or i>=len(o['signs']):raise ValueError('Invalid uncertainty position')

    pairs=final_cv_pairs(words)
    audit=json.loads((ROOT/'data/vowel_pair_audit.json').read_text())
    audit_map={tuple(sorted(x['forms'])):x for x in audit}
    for pair in pairs:
        pair['audit']=audit_map.get(tuple(sorted(pair['forms'])),{'status':'not_audited'})
    dump('final_cv_pairs.json',pairs)

    grids=three_corner_grids(words)
    boundary_label='JA-SA-SA-RA-MA'
    masked={w for w in words if '-'.join(w)!=boundary_label}
    for g in grids:
        g['inspected_boundary_problem_cells']=[x for x in g['observed'] if x==boundary_label]
        g['all_present_forms_have_strict_selected_observation']=all(any(strict(o) and '-'.join(o['signs'])==x for o in obs) for x in g['observed'])
    dump('three_corner_candidates.json',grids)
    sensitivity=[]
    for min_stable,pmax,vowels in itertools.product((1,2,3),(1,2),(tuple('EI'),tuple('AEIOU'))):
        candidates=three_corner_grids(words,min_stable,pmax,vowels)
        after=three_corner_grids(masked,min_stable,pmax,vowels)
        sensitivity.append({'min_stable_signs':min_stable,'max_prefix_signs':pmax,
            'vowels':''.join(vowels),'grids':len(candidates),
            'distinct_observed_form_sets':len({tuple(sorted(x['observed'])) for x in candidates}),
            'grids_after_one_boundary_label_mask':len(after)})
    dump('sensitivity.json',sensitivity)

    family_ids=['za10_tanate','za10_atanate','ht7_tanati','ht10_tanati','ht98_tanati']
    family=[byid[id] for id in family_ids]
    sq=exact_square(words,('TA','NA'),((),('A',)),('TE','TI'))
    sites=defaultdict(Counter)
    for o in family:sites[o['site']][o['signs'][-1]]+=1
    site_rows={site:dict(counts) for site,counts in sorted(sites.items())}
    within_site_contrast=any(len(counts)>1 for counts in sites.values())
    same_quantity=defaultdict(set)
    for o in family:same_quantity[o['quantity_notation']].add(o['signs'][-1])
    family_result={'operational_frame':'(A-)TA-NA-{TE,TI}',
        'square':sq,'complete_as_edited_observation_ids':family_ids,
        'strict_selected_witness_for_each_present_form':all(strict(o) for o in family),
        'site_by_ending_occurrence_counts':site_rows,
        'within_site_TE_TI_contrast_found':within_site_contrast,
        'all_TI_occurrences_share_one_quantity':len({o['quantity_notation'] for o in family if o['signs'][-1]=='TI'})==1,
        'quantity_one_supports_both_endings':same_quantity['1']=={'TE','TI'},
        'phonetic_assumption_required_for_exact_square':False,
        'new_predictive_string':'A-TA-NA-TI',
        'present_in_index':tuple('A-TA-NA-TI'.split('-')) in words,
        'github_literal_search':'No results returned for A-TA-NA-TI in mwenge/lineara.xyz during this pass; this is not a complete-corpus non-attestation claim.',
        'ZA9':{'default':byid['za9_atana_gap']['display'],
            'editorial_alternative':'A-TA-NA-TE?','candidate_set_is_only_a_demonstration':['TE','TI'],
            'unknown_final_sign_admits':admissible_last_signs(None,('TE','TI')),
            'independent_TE_reading_would_admit':admissible_last_signs('TE',('TE','TI')),
            'independent_TI_reading_would_admit':admissible_last_signs('TI',('TE','TI')),
            'independently_identified_as_TI':False,
            'not_exhaustive_sign_alternatives':True},
        'known_means_of_falsifying_a_simple_interpretation':[
            'Different independently known names or entities could explain the forms without inflection.',
            'The TE/TI contrast currently coincides with site; a site-sensitive spelling model fits it.',
            'A-TA-NA-*46 reported on another object permits a different base/ending division; no fixed t-final base is established.'
        ],'action_translated':False,'participant_roles_translated':False}
    # A newly consulted published spelling supplies a *third ending*, not the
    # absent A-prefixed TI cell. Keep its sign number rather than assuming JE.
    supplemented=words|{('A','TA','NA','*46')}
    expanded=exact_square(supplemented,('TA','NA'),((),('A',)),('TE','TI','*46'))
    for cell in expanded['cells']:
        cell['present_in_original_index']=tuple(cell['form'].split('-')) in words
    row_ends=defaultdict(set)
    for cell in expanded['cells']:
        if cell['present_in_supplied_set']:row_ends[cell['prefix']].add(cell['ending_sign'])
    shared=set.intersection(*row_ends.values())
    family_result['external_sign_level_extension']={
        'reported_added_form':'A-TA-NA-*46',
        'table':expanded,'shared_endings_between_prefix_rows':sorted(shared),
        'complete_two_by_two_present':len(shared)>=2,
        'either_missing_cell_would_complete_a_two_by_two':expanded['missing'],
        'interpretation':'The fourth spelling adds an ending column; it does not supply a crossed alternation. This analysis assumes the forms are related, not proves they are.'}
    dump('tana_family.json',family_result)

    qe_labels=sorted('-'.join(w) for w in words if w[-1]=='QE')
    se_labels=sorted('-'.join(w) for w in words if w[-1]=='SE')
    ending_context={'QE_index_labels':qe_labels,'SE_index_labels':se_labels,
        'strict_QE_always_ends_entire_document':{'compatible':not any(byid[x]['following_expression'] for x in ['ht6_kapaqe','za14_panuqe']),'counterexample_ids':['ht6_kapaqe','za14_panuqe'],
            'scope':'Rejects only an entire-document endpoint rule, not coordination, subgroup closure, or a suffix.'},
        'SE_alone_encodes_ZA10_face':{'compatible':byid['za10_durezase_a']['signs'] != byid['za10_durezase_b']['signs'],'counterexample_ids':['za10_durezase_a','za10_durezase_b'],
            'scope':'No claim that the two faces are paid versus owed; only their literal faces are checked.'},
        'same_composite_after_SE_and_SI':{'ids':['kh7_utaise','kh16_utaisi'],'composite':'*303+D',
            'both_complete_words':strict(byid['kh7_utaise']) and strict(byid['kh16_utaisi']),
            'known_transaction_direction':None},
        'cross_site_unchanged_controls':[['ht6_sama','za10_sama'],['ht88_pajare','za10_pajare']],
        'QE_or_SE_meaning_established':False}
    dump('ending_context_tests.json',ending_context)

    # Qualitative countermodels: all respect the *same* independently reported
    # pre-firing and import facts. They are neither posterior probabilities nor
    # exhaustive possible historical interpretations.
    models=[
        {'inscription_function':'production_place','reason':'A production location can be marked before firing and remain on an exported vessel.'},
        {'inscription_function':'intended_destination','reason':'A maker can mark an intended destination before firing; the observed export does not identify which word names that destination.'},
        {'inscription_function':'maker_designation','reason':'A maker name can travel on an exported vessel without marking a source grammatical case.'},
        {'inscription_function':'owner_designation','reason':'An owner or commissioning party may be recorded before firing, without the form expressing motion.'},
        {'inscription_function':'dedication','reason':'A dedicated vessel may be inscribed before firing and subsequently exported.'}
    ]
    dump('pithos_role_countermodels.json',{
        'source':'KARNAVA2016','reported_form':'A-TA-NA-*46','inherited_index_contains_form':tuple('A-TA-NA-*46'.split('-')) in words,
        'not_added_to_original_screen':True,'reported_physical_facts':['Inscribed before firing','Cretan manufacture','Imported to Akrotiri'],
        'published_proposal':'AB46 may express provenance and TE movement towards a place; explicitly tentative in source.',
        'competing_compatible_interpretations':models,'semantic_roles_independently_selected':False,
        'no_probabilistic_or_impossibility_claim':True})

    summary={'index_rows':len(rows),'eligible_distinct_sign_strings':len(words),
        'index_sha256':hashlib.sha256(raw).hexdigest(),'selected_observation_rows':len(obs),
        'distinct_document_identifiers':len({o['document'] for o in obs}),
        'source_records':len(sources),'strict_as_edited_observation_rows':sum(strict(o) for o in obs),
        'minimum_two_preceding_signs_final_CV_pairs':len(pairs),
        'pair_audit_status_counts':dict(Counter(x['audit']['status'] for x in pairs)),
        'default_three_corner_candidates_all_vowels':len(grids),
        'default_three_corner_candidates_after_boundary_mask':len(three_corner_grids(masked)),
        'default_three_corner_candidates_EI_only':len(three_corner_grids(words,vowels=tuple('EI'))),
        'missing_TANA_square_cells':sq['missing'],'semantic_goal_achieved':False,
        'scope':'Exploratory bounded screen plus selected editorial-text audits. No new visual reading; no corpus-wide absence or publication-priority claim.'}
    dump('summary.json',summary)
    return summary

if __name__=='__main__':print(json.dumps(run(),indent=2))
