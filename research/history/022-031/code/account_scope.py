#!/usr/bin/env python3
"""Iterations 22 then 23: source-sensitive scope tests and HT30 account linking.
Standard-library only. No English translations or inferred numerical repairs.
Run from any cwd. Corpus remains unchanged; source overlays live in iterations/022.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import json,re,unicodedata,hashlib
R=Path(__file__).resolve().parents[1]
SEP={'\\n','\n','𐄁','—'}
def q(t):
 t=unicodedata.normalize('NFKC',t).replace('⁄','/')
 return F(t) if re.fullmatch(r'\d+(?:/\d+)?',t) else None
def qtyevents(doc,d):
 t=d['transliteratedWords']; raw=d['words']; out=[];i=0
 while i<len(t):
  if q(t[i]) is None:i+=1;continue
  a=i; v=F(0)
  while i<len(t) and q(t[i]) is not None:v+=q(t[i]);i+=1
  k=a-1
  while k>=0 and t[k] in SEP:k-=1
  lab=t[k] if k>=0 and q(t[k]) is None and re.fullmatch(r'[A-Z*][A-Za-z0-9₂₃₄*+?\[\]()-]*',t[k]) else None
  tail=t[i] if i<len(t) else ''
  flags=[]
  if tail in {'.3','?'} or '≈' in tail or tail.startswith('[[') or any(0x10740<=ord(c)<=0x1076b for c in tail):flags.append('uncertain_or_damage_tail')
  if len(raw)==len(t) and any('\\U0001076b' in z or '𐝫' in z or '[' in z or ']' in z for z in raw[max(k,0):i]):flags.append('raw_span_damage')
  out.append({'doc':doc,'quantity_index':a,'label':lab,'value':str(v),'flags':flags})
 return out
def dump(path,x):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def main():
 cp=R/'data/discovery_snapshot.json';c=json.loads(cp.read_text());sha=hashlib.sha256(cp.read_bytes()).hexdigest()
 targets={k:v for k,v in c.items() if 'KI-RO' in v['transliteratedWords']}
 source=json.loads((R/'iterations/022/source_ledger.json').read_text())
 assert set(targets)==set(x['record'] for x in source['records'])
 # Scope controls: whole-record sums deliberately test and reject mechanical scope.
 scopes=[{'record':'HT88','local_items':6,'local_sum':6,'closing_quantity':'6','closing_damage':False,'candidate_scope_sums':{'KIRO_block':6,'prior_RE_ZA_alone':6,'include_prior_7':13,'include_prior_6_and_7':19,'whole_record_excluding_total':39},'independent_boundary':'vacat line 3'},
 {'record':'HT94b','local_items':5,'local_sum':5,'closing_quantity':'5[','closing_damage':True,'candidate_scope_sums':{'KIRO_block':5,'include_following_two_surviving_units':7},'independent_boundary':'vacat line 4 after closing quantity; new *86 heading'},
 {'record':'HT117a','local_items':10,'local_sum':10,'closing_quantity':'10','closing_damage':False,'candidate_scope_sums':{'KIRO_first_block':10,'all_face_a_items':15,'both_faces_items':17},'independent_boundary':'ruled line below KURO10; new SA-TA heading'}]
 for s in scopes:
  s['arithmetic_closure_only_if_no_lost_numeral']=s['closing_damage']
  s['numerically_compatible_candidate_scopes']=[k for k,v in s['candidate_scope_sums'].items() if v==s['local_sum']]
 later=[70,52,109,105];sub=[]
 for n in range(1,len(later)+1):
  for ids in combinations(range(len(later)),n):sub.append({'indices':list(ids),'sum':sum(later[i] for i in ids)})
 out22={'iteration':22,'corpus_sha256':sha,'exact_KIRO_records':len(targets),'exact_KIRO_tokens':sum(v['transliteratedWords'].count('KI-RO') for v in targets.values()),'scope_controls':scopes,
 'HT1_later_subset_test':{'target':197,'later_values':later,'all_nonempty_subsets':sub,'matches':[z for z in sub if z['sum']==197],'later_sum':sum(later)},
 'HT94_same_object_test':{'a_visible_component_sum':sum([62,20,7,18,4]),'a_KURO':110,'b_visible_KIRO_unit_sum':5,'a_sum_minus_b':111-5,'a_sum_plus_b':111+5,'a_total_minus_b':110-5,'a_total_plus_b':110+5,'a_discrepancy':111-110,'warning':'Source text has damaged/reworked signs; no repair chosen to force arithmetic.'},
 'HT15_local_test':{'values':[684,570,400],'684_minus_570':684-570,'equals_KIRO400':684-570==400,'common_commodity_not_established':True},
 'edition_checked_records':[x['record'] for x in source['records'] if x['normalized_inspected']],
 'verdict':'Two complete local unit-list closures, one damage-conditional closure; universal whole-record subtotal and selected cross-face residual models fail. Semantic class remains undetermined.'}
 dump(R/'results/account_scope_22.json',out22)
 # Iteration 23 follows the missing-third-quantity finding. All candidate hits are discoveries.
 rows=[x for d,v in c.items() if v['support']=='Tablet' for x in qtyevents(d,v)]
 pairs=[{'label':'CYP','a':'29/2','b':'8','source_status':'first is ]14 J: nominal branch only'}, {'label':'VIN','a':'17/2','b':'1/2','source_status':'both quantities printed complete'}, {'label':'*23M','a':'1','b':'1','source_status':'second 1[: no-lost-numeral branch only'}]
 for p in pairs:
  a,b=F(p['a']),F(p['b']);p.update({'b_over_a':str(b/a),'a_minus_b':str(a-b),'a_plus_b':str(a+b)})
 prototypes={'A_minus_B':{'CYP':'13/2','VIN':'8','*23M':'0'},'A_plus_B':{'CYP':'45/2','VIN':'9','*23M':'2'}}
 candidate_sets={}
 for name,vec in prototypes.items():
  hits={lab:[x for x in rows if x['doc']!='HT30' and x['label']==lab and F(x['value'])==F(val)] for lab,val in vec.items()}
  strict={lab:[x for x in rr if not x['flags']] for lab,rr in hits.items()}
  both=set(x['doc'] for x in strict['CYP']) & set(x['doc'] for x in strict['VIN'])
  candidate_sets[name]={'target':vec,'all_label_value_hits':hits,'unflagged_label_value_hits':strict,'CYP_and_VIN_same_record':sorted(both),'all_three_same_record':sorted(both & set(x['doc'] for x in strict['*23M']))}
 # Loose sensitivity search: any quantity in a record mentioning the commodity.
 # Deliberately over-inclusive; these hits must not be labeled same-account amounts.
 broad={}
 for name,vec in prototypes.items():
  broad[name]={lab:[x for x in rows if x['doc']!='HT30' and lab in c[x['doc']]['transliteratedWords'] and F(x['value'])==F(val)] for lab,val in vec.items()}
 header_hits={z:[k for k,v in c.items() if z in v['transliteratedWords']] for z in ['SA-RA₂','SA-RA-RA']}
 si4=[x for x in rows if x['label']=='SI' and x['value']=='4']
 # Common d makes OLE+TA ratio 1/2 without selecting D's numerical value.
 out23={'iteration':23,'depends_on':'account_scope_22.json','corpus_sha256':sha,'parsed_quantity_events':len(rows),'nominal_pairs':pairs,
 'shared_scalar_test':{'nominal_ratios':sorted(set(p['b_over_a'] for p in pairs)),'fits':len(set(p['b_over_a'] for p in pairs))==1,'stronger_symbolic_control':'VIN: B/A=1/17. OLE+TA: B/A=D/(D+D)=1/2 for D>0 and additive repeated fraction signs. Different rates regardless of D value.','condition':'same commodity units within each pair; additive DD interpretation; matched block scope'},
 'shared_offset_test':{'nominal_offsets':sorted(set(p['a_minus_b'] for p in pairs)),'fits':len(set(p['a_minus_b'] for p in pairs))==1,'cross_commodity_absolute_offsets_dimensionally_problematic':True},
 'third_quantity_search':candidate_sets,'loose_same_record_commodity_mentions':broad,'shared_header_occurrences':header_hits,'SI4_occurrences':si4,
 'account_identity_gate':{'SA_RA_RA_is_unique_to_HT30':header_hits['SA-RA-RA']==['HT30'],'SI4_is_identity_anchor':False,'reason':'single sign plus numeral is not independently identified entity; SA-RA2 is recurrent category; same site/period/scribe would not establish same account','seal_or_join_link_to_separate_account_established':False},
 'surviving_models':['commodity-specific shortfalls','two differently classified commodity inventories','allocation versus reserve','requested versus provided quantities','unrelated account sections sharing commodities'],
 'rejected_models':['one common percentage across the matched blocks, conditional on matched units and DD additivity','one common numerical offset on the nominal three-pair branch','third-quantity translation proof based only on two observed blocks'],
 'verdict':'HT30 constrains simple shared-rate models but does not supply a third independently anchored amount or uniquely identify an action/direction.'}
 # Later source integration: preserve frozen exact-token search, separately test edition segmentation.
 overlay=json.loads((R/'iterations/023/source_overlay.json').read_text())
 assert c[overlay['record']]['transliteratedWords']==overlay['frozen_tokens']
 corrected={'doc':overlay['record'],'quantity_index':1,'label':overlay['commodity'],'value':overlay['quantity'],'flags':[], 'source_edition_branch':True}
 scoped_rows=[x for x in rows if x['doc']!=overlay['record']]+[corrected]
 target=prototypes['A_plus_B']
 vin_hits=[x for x in scoped_rows if x['doc']!='HT30' and x['label']=='VIN' and F(x['value'])==F(target['VIN']) and not x['flags']]
 cyp_hits=[x for x in scoped_rows if x['doc']!='HT30' and x['label']=='CYP' and F(x['value'])==F(target['CYP']) and not x['flags']]
 same=set(x['doc'] for x in vin_hits)&set(x['doc'] for x in cyp_hits)
 ht114_object=[x for x in scoped_rows if x['doc'] in ('HT114a','HT114b')]
 out23['later_iteration31_source_supplement']={'source_overlay':overlay,'predicted_VIN9_source_aware_hits':vin_hits,'predicted_CYP45_over_2_source_aware_hits':cyp_hits,'joint_vector_same_record':sorted(same),'HT114_both_faces_have_predicted_CYP45_over_2':any(x['label']=='CYP' and F(x['value'])==F('45/2') for x in ht114_object),'HT114b_matches_isolated_VIN_sum':F(overlay['quantity'])==F('17/2')+F('1/2'),'independently_shared_entity_with_HT30_established':False,'verdict':'An isolated predicted VIN9 is attested under edition segmentation. No matching CYP22.5 or independent common account/entity link establishes it as HT30 third quantity. Original zero VIN9 result remains true only of frozen exact-token branch.'}
 dump(R/'results/account_scope_23.json',out23)
 print(json.dumps({'iteration22':{'records':len(targets),'tokens':out22['exact_KIRO_tokens'],'HT1_subset_matches':len(out22['HT1_later_subset_test']['matches'])},'iteration23':{'shared_scalar_fits':out23['shared_scalar_test']['fits'],'third_quantity_records':{k:v['CYP_and_VIN_same_record'] for k,v in candidate_sets.items()},'headers':header_hits,'SI4':si4}},indent=2,ensure_ascii=False))
if __name__=='__main__':main()
