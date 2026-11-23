#!/usr/bin/env python3
"""Iteration 31: exact SA-RA2 index and specified-form basket model checks.
No learned translation, inferred zero, cross-face merge, or inferred units.
Run from any cwd: python code/sara_baskets.py [workspace_root]
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import hashlib,json,sys
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
DATA=ROOT/'data/discovery_snapshot.json'
d=json.loads(DATA.read_text())
OUT=ROOT/'results';OUT.mkdir(exist_ok=True)

def enc(x):
 if isinstance(x,F):return str(x)
 raise TypeError(type(x).__name__)
def save(name,x):(OUT/name).write_text(json.dumps(x,ensure_ascii=False,indent=2,default=enc)+'\n')

# Full exact-token inventory. 'Raw_flag' is index annotation, not a complete
# palaeographic claim; dotted or corrected readings can require primary editions.
damage=('𐝫','\U0001076b','[',']','?','≈')
occ=[]
for doc,v in d.items():
 for j,t in enumerate(v['transliteratedWords']):
  if t!='SA-RA₂':continue
  a=v['transliteratedWords'];raw=v['words']
  occ.append({'document':doc,'index':j,'support':v.get('support'),
   'prefix_tokens':a[:j],'following_tokens':a[j+1:],
   'transliteratedWords':a,'raw_words':raw,
   'raw_flag':any(z in s for s in raw for z in damage),
   'transliteration_flag':any(z in s for s in a for z in damage)})

# Manual scope ledger; data exactly transcribed from the frozen index.
# Narrowest commodity run after SA-RA2, ends before next apparent lexical label.
# These six other cases are discovery-only. They do not acquire source authority
# from the primary-verified HT114a/HT121 pair.
panel={
 'HT18':{'GRA':10,'NI':10},
 'HT28a':{'OLE+DI':1,'NI':2,'VIN':3},
 'HT28b':{'GRA':20,'OLE+DI':5,'NI':2,'VIN':4},
 'HT90':{'GRA':20,'NI':10,'OLE+DI':3},
 'HT101':{'GRA':41,'OLE':10,'DI+QE':3},
 'HT114a':{'GRA':10,'OLE':7,'NI':1,'VIN':1,'*23M':3},
 'HT121':{'GRA':5,'OLE':4,'NI':2,'VIN':3,'*23M':3},
 'HT125a':{'GRA':2,'OLE':1},
}
scope={
 'HT18':'Begins after PA-SE GRA+QE20 OLE+KI2 *3043; GRA+QE not merged with GRA.',
 'HT28a':'Ends before A-RU-DA-RA; VIR+KA-VIN6 omitted as ambiguous composite, not recoded wine or people.',
 'HT28b':'Ends before PU-RA2. Extra U-MI-NA-SI heading means shared A-SI-JA-KA is not unique common account evidence.',
 'HT90':'Ends before SI-RU-MA-RI-TA2; its GRA/NI/OLE+MI/*304 run is not pooled.',
 'HT101':'Ends before KU-PA3; DI+QE kept distinct and not normalized to a familiar commodity.',
 'HT114a':'GORILA I pp186-187 verifies complete local five-item block. HT114b SA VIN9 kept separate.',
 'HT121':'GORILA I pp204-205 verifies block. Initial composite OLE+QE+DI10 kept separate from simple OLE4.',
 'HT125a':'Damaged-context sensitivity case, not primary verified; not used in promoted pair.',
}

scope.update({
 'HT30':'Two SA-RA2 / KI-RO runs with fractions, unidentified composites and damage. No independently anchored third amount; not a scaled basket or residual proof.',
 'HT32':'SA-RA2 before fractional composites; later SU-RE108 / DI65 and RE104 / DI53 not treated as people denominators or merged without a scope argument.',
 'HT33':'SA-RA2 at head; fractional composites then *30590 / *341+PI100 / PA3+QE100. No shared units inferred across signs or fractions decoded from visual strings.',
 'HT34':'SA-RA2 after DA-JU-TE and SI-*516. Mixed fractional/large quantities and KI-RO30[[7]]; inherited reading alternatives retained, not used as complete single basket.',
 'HT93a':'SA-RA2 immediately followed by20, without a repeated commodity sign. Commodity inheritance from preceding I-GRA+PA26 3/4 is a scope hypothesis.',
 'HT94a':'SA-RA2 follows KU-RO110 after person-like categories. CYP5 / NI3 + uncertain fraction and later double-mina tokens; no conversion to decimal people rations.',
 'HT97b':'Only SA-RA2 retained; absence of listed commodities is not a zero basket.',
 'HT99a':'A-DU heading, SA-RA2 then CYP4 / NI4 with raw damage and VIN1 + uncertain fraction; GRA+QE has lost following amount.',
 'HT100':'SA-RA2 follows KU-RO97 and person-like entries. CYP5 1/4, NI2 plus double-mina and several oil signs are distinct; no integer truncation or headcount-ration inference.',
 'HT102':'KA-PA; SA-RA2 GRA976 precedes other lexical/person-like labels and KU-RO1060. Later quantities not silently pooled under SA-RA2.',
 'HT105':'KA-PA and damaged VIR+[?]234 precede SA-RA2 VIR+[?]235. One-unit difference does not identify increase, completion, recipients or a common unique population.',
 'HT130':'SI3 / SA-RA2 CYP interrupted by damage; later reverse/section SI-CYP8 NI6 VIN3 kept separate. No complete SA-RA2 vector reconstructed.'
})
assert set(scope)=={x['document'] for x in occ}

# Verify curated figures against the narrow token extraction, not broad numeric parser.
def nearest(doc,label,start):
 a=d[doc]['transliteratedWords'];i=a.index(label,start)
 j=i+1
 while j<len(a) and a[j] in ['\n','𐄁']:j+=1
 return a[j]
checks=[]
for doc,b in panel.items():
 start=d[doc]['transliteratedWords'].index('SA-RA₂')+1
 for c,q in b.items():
  assert nearest(doc,c,start)==str(q),(doc,c,q)
  checks.append({'check':'curated_index_match','document':doc,'commodity':c,'passed':True})

A=panel['HT114a'];B=panel['HT121']
ratios={c:F(B[c],A[c]) for c in A}
minor=[]
for c,e in combinations(A,2):
 z=A[c]*B[e]-A[e]*B[c]
 minor.append({'commodities':[c,e],'determinant':z,'zero':z==0})
# q_ic = n_i*r_c, including any fixed positive commodity-specific unit factor:
# iff all ratios B/A agree. Constant unit factors cancel exactly.
minratio,maxratio=min(ratios.values()),max(ratios.values())
err=(maxratio-minratio)/(maxratio+minratio)
k=2*minratio*maxratio/(minratio+maxratio)

# Deliberately generous rounding sensitivity: each recorded quantity ±1/2.
# This is a hypothetical robustness check, NOT a proposed actual reading.
delta=F(1,2)
intervals={c:[(F(B[c])-delta)/(F(A[c])+delta),(F(B[c])+delta)/(F(A[c])-delta)] for c in A}
lo=max(z[0] for z in intervals.values());hi=min(z[1] for z in intervals.values())
# Conservatively retain only unmodified food-sign pair GRA, NI: no livestock,
# oil-composite, wine-identification, or disputed fractions needed.
core=['GRA','NI']
assert ratios['GRA']!=ratios['NI']
assert not all(B[c]<=A[c] for c in core)
assert not all(A[c]<=B[c] for c in core)

# Positive commodity-equivalence witness, arbitrary and non-identifying.
weights={'GRA':1,'OLE':1,'NI':2,'VIN':3,'*23M':1}
wa=sum(A[c]*weights[c] for c in A);wb=sum(B[c]*weights[c] for c in B)
assert wa==wb==25

pair_result={
 'question':'Can HT114a and HT121 be common-scale fixed baskets or nested quantities of the same commodity account?',
 'assumptions':['local SA-RA2 scope as edited','same logogram has stable unit across compared records','no unrecorded transfers, substitutions, or commodity-dependent period lengths in tested simple model'],
 'amounts':{'HT114a':A,'HT121':B},'source_tier':'GORILA I normalized tables plus photographs/facsimiles visually checked',
 'ratios_HT121_over_HT114a':ratios,'difference_HT121_minus_HT114a':{c:B[c]-A[c] for c in A},
 'rank':2,'all_2x2_minors':minor,'proportional':len(set(ratios.values()))==1,
 'exact_ratio_range_factor':maxratio/minratio,
 'componentwise_HT121_le_HT114a':all(B[c]<=A[c] for c in A),
 'componentwise_HT114a_le_HT121':all(A[c]<=B[c] for c in A),
 'conservative_core':{'commodities':core,'ratios':{c:ratios[c] for c in core},'proportional':False,'nested_either_direction':False},
 'stable_conversion_result':'Any fixed per-commodity positive conversion factors cancel from corresponding B/A ratios; cannot restore proportionality.',
 'rounding_sensitivity':{'hypothetical_error_each_amount':delta,'scale_intervals':intervals,'intersection_lower':lo,'intersection_upper':hi,'nonempty':lo<=hi,'not_epigraphic_uncertainty':True},
 'minimax_relative_target_error':{'criterion':'min_k max_c abs(k*A[c]-B[c])/B[c]','best_k':k,'minimum_error':err,'not_statistical_confidence':True},
 'weighted_equivalence_countermodel':{'weights_arbitrary':weights,'total_A':wa,'total_B':wb,'free_positive_weights_not_evidence':'Single equality 5*wGRA+3*wOLE=wNI+2*wVIN; infinitely many positive choices. Equality fitted to these records does not identify conversion rates.'},
 'not_excluded':['flexible provisioning','multiple ration types or separate periods by commodity','feasting','stocks, contributions, recipients or sources','institution or transaction term for SA-RA2','equal value under independently demonstrated prices'],
 'entity_identity':'KI-RI-TA2 repeated, but no independent proof of same person/institution and no participant direction anchor',
 'scope_exclusions':['HT114b SA VIN9 not merged','HT121 initial OLE+QE+DI10 not merged with OLE4','*23M retained conventionally; main exclusion survives omitting it']}

pairs=[]
for (a,x),(b,y) in combinations(panel.items(),2):
 common=sorted(x.keys()&y.keys())
 if len(common)<2:continue
 r={c:F(y[c],x[c]) for c in common}
 pairs.append({'documents':[a,b],'shared':common,'ratios':r,'proportional_on_shared':len(set(r.values()))==1,'source_status':'promoted' if [a,b]==['HT114a','HT121'] else 'discovery_only'})
header_hits={h:[k for k,v in d.items() if h in v['transliteratedWords']] for h in ['KI-RI-TA₂','A-SI-JA-KA','KA-PA']}
summary={'iteration':31,'snapshot_sha256':hashlib.sha256(DATA.read_bytes()).hexdigest(),'exact_SA_RA2_tokens':len(occ),'exact_SA_RA2_documents':len(set(x['document'] for x in occ)),'supports':dict(Counter(x['support'] for x in occ)),'all_documents_HT':all(x['document'].startswith('HT') for x in occ),'any_raw_flag_documents':sum(x['raw_flag'] for x in occ),'header_occurrences_in_full_index':header_hits,'exploratory_panel_pairs':len(pairs),'exploratory_panel_nonproportional':sum(not x['proportional_on_shared'] for x in pairs),'checks_passed':len(checks)+7,'source_scope':'20 exact uppercase-index occurrences; no claim all graphical variants or all Linear A attestations'}
checks.extend([
 {'check':'all_ten_pair_minors_nonzero','passed':all(x['determinant'] for x in minor)},
 {'check':'ratios_distinct','passed':len(set(ratios.values()))==5},
 {'check':'core_nonproportional','passed':ratios['GRA']!=ratios['NI']},
 {'check':'core_crosses','passed':B['GRA']<A['GRA'] and B['NI']>A['NI']},
 {'check':'half_unit_sensitivity_disjoint','passed':lo>hi},
 {'check':'weighted_countermodel','passed':wa==wb==25},
 {'check':'no_pooled_faces','passed':'HT114b' not in panel}])
assert all(x['passed'] for x in checks)
save('sara_inventory.json',{'summary':summary,'occurrences':occ,'scope_ledger':scope,'panel':panel,'exploratory_pairs':pairs})
save('sara_basket_models.json',pair_result)
save('sara_checks.json',checks)
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('primary-pair ratio test: nonproportional; no componentwise nesting; half-unit rounding cannot fit')
