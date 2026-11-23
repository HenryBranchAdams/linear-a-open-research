#!/usr/bin/env python3
"""Object-level check of the published A-initial / face-numeral association.

Do not equate absence of a syllabic designation with an observed non-A word.
Denominator counts are index coverage, not preserved opportunities. No p-value.
"""
from pathlib import Path
from collections import defaultdict,Counter
import argparse,hashlib,json,re
from screen_omissions import object_key,numeric_info

def run(inp,out):
    out.mkdir(parents=True,exist_ok=True);raw=inp.read_bytes();d=json.loads(raw)
    groups=defaultdict(list)
    for k,r in d.items():
        if r['support']=='Roundel':groups[object_key(k)].append(k)
    objects=[]
    for obj,faces in groups.items():
        a_tokens=[{'record':rid,'token_index':i,'token':t} for rid in faces for i,t in enumerate(d[rid]['transliteratedWords']) if t=='A' or t.startswith('A-')]
        objects.append({'object':obj,'records':faces,'A_initial_sequence_tokens':a_tokens,
                        'A_initial_presence_in_index':bool(a_tokens),
                        'face_numeral_observation':'not_established_by_index_absence',
                        'chronology':'not_individually_source_verified_in_this_screen',
                        'source_locator':[f'corpus/discovery_snapshot.json#/{rid}' for rid in faces]})
    by={x['object']:x for x in objects}
    primary={
      'GOWc1':{'site':'GO','chronology':'Neopalatial','face_numeral':'5','face_numeral_secure_presence':True,'syllabic_designation_present':True,'designation':'A-SA-SU-MA-I-SE','initial_A':True,'primary_study_cohort':True},
      'HTWc3024':{'site':'HT','chronology':'Neopalatial','face_numeral':'6','face_numeral_secure_presence':True,'syllabic_designation_present':True,'designation':'A-RA-TU-ME','initial_A':True,'primary_study_cohort':True},
      'MAWc<5>':{'site':'MA','chronology':'Neopalatial','face_numeral':'4 with E; arithmetic relation unresolved','face_numeral_secure_presence':True,'syllabic_designation_present':True,'designation':'A-SA-DA-KA','initial_A':True,'primary_study_cohort':True},
      'ZAWc2':{'site':'ZA','chronology':'Neopalatial','face_numeral':'2 versus erased MI','face_numeral_secure_presence':False,'syllabic_designation_present':True,'designation':'A-TI-KA(-)A-DU-KO(-MI); segmentation unresolved','initial_A':True,'primary_study_cohort':True,'reading_branch_required':True},
      'GOWc3':{'site':'GO','chronology':'Neopalatial (LMIB)','face_numeral':'2(20); groups relationship unresolved','face_numeral_secure_presence':True,'syllabic_designation_present':False,'designation':None,'initial_A':None,'primary_study_cohort':False,'source':'Younger in Watrous et al2015 pp446–448 Fig33; source prose inspected','scope':'Face numerals beside a new logogram; separate probable1 rim marks'},
      'HTWc3016':{'site':'HT','chronology':'Neopalatial','face_numeral':'possible2 versus damage/stylus marks','face_numeral_secure_presence':False,'syllabic_designation_present':True,'designation':'KA-KU-PA','initial_A':False,'primary_study_cohort':False,'reading_branch_required':True},
      'PHWc41':{'site':'PH','chronology':'Protopalatial','face_numeral':'1+J','face_numeral_secure_presence':True,'syllabic_designation_present':False,'designation':None,'initial_A':None,'primary_study_cohort':False,'exclude_from_Neopalatial_test':True},
      'KEWc2':{'site':'KE','chronology':'Not individually verified here','face_numeral':'D / BB in raw tokens; regional identity unresolved','face_numeral_secure_presence':False,'syllabic_designation_present':False,'designation':None,'initial_A':None,'primary_study_cohort':False,'exclude_from_Neopalatial_test':True},
    }
    for obj,e in primary.items():
        if obj in by:by[obj]['source_overlay']=e
    branches=[]
    for za in [False,True]:
        for ht in [False,True]:
            accepted=['GOWc1','HTWc3024','MAWc<5>','GOWc3']+(['ZAWc2'] if za else [])+(['HTWc3016'] if ht else [])
            named=[k for k in accepted if primary[k]['syllabic_designation_present']]
            aa=[k for k in named if primary[k]['initial_A']]
            nonaa=[k for k in named if primary[k]['initial_A'] is False]
            nodes=[k for k in accepted if primary[k]['syllabic_designation_present'] is False]
            branches.append({'accept_ZA2_numeral':za,'accept_HT3016_numeral':ht,'face_numeral_objects':accepted,
                             'face_numeral_object_count':len(accepted),'with_designation':named,'with_designation_count':len(named),
                             'A_initial_designation_count':len(aa),'observed_non_A_designations':nonaa,
                             'no_syllabic_designation':nodes,'all_face_numeral_objects_have_A_designation':len(aa)==len(accepted),
                             'all_observed_designations_start_A':len(aa)==len(named),
                             'initial_status_for_GOWc3':None})
    a_objs=[x['object'] for x in objects if x['A_initial_presence_in_index']]
    result={'corpus_sha256':hashlib.sha256(raw).hexdigest(),'index_roundel_records':sum(len(v) for v in groups.values()),
            'index_roundel_provisional_objects':len(groups),'A_initial_objects_in_frozen_or_working_index':a_objs,
            'A_initial_object_count':len(a_objs),'initialA_objects_with_source_confirmed_face_numeral':['GOWc1','HTWc3024','MAWc<5>'],
            'initialA_object_with_disputed_face_numeral':['ZAWc2'],
            'restricted_2026_publication_cohort':['GOWc1','HTWc3024','MAWc<5>','ZAWc2'],
            'primary_defined_expanded_face_numeral_cohort_branches':branches,
            'coverage_exclusions':[
                'PHWc41 excluded from Neopalatial association because source dates it Protopalatial, not because it lacks A.',
                'KEWc2 excluded from chronology-specific association pending physical/chronological verification; raw numerical presence retained.',
                'Supra-sigillum-only marks excluded from face-numeral association; they remain numerical information elsewhere on objects.',
                'The remaining146 index objects without an A-initial token are not146 source-certified opportunities where A or a numeral was omitted.',
                'GOWc3 remains one object, despite face numerical groups, two impressions and two countermarks.'
            ],
            'method':'Retrospective enumeration and source-confronted counterexample search. No significance test; a source-selected four-object cohort is not a random sample or independent holdout.',
            'conclusion':'The restricted A-initial pattern among the three secure syllabic-bearing numerical roundels, plus the ZA2 branch, is reproduced. GO3 has face numerals but no syllabic designation; it defeats a blanket claim that every face-numeral roundel carries an A-initial group, while leaving the conditional statement about observed word initials intact. HT3016 would add an observed non-A designation if its strokes are accepted as numerals.',
            'administrative_status_identified':False,
            'surviving_explanations':['a word/name category correlated with explicit numerical notation','different information requirements for identified versus purely logographic records','small selected sample with no independent category meaning','a status convention still possible but without an independently directed semantic bridge']}
    (out/'roundel_A_initial_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    (out/'roundel_A_initial_object_ledger.json').write_text(json.dumps(objects,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['index_roundel_records','index_roundel_provisional_objects','A_initial_objects_in_frozen_or_working_index','primary_defined_expanded_face_numeral_cohort_branches']},ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--corpus',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.corpus,a.output)
