#!/usr/bin/env python3
"""Build cumulative records from preserved pre-campaign registers; no network."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/'history/canonical_before_campaign'

def dump(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n')

rows=[
 (22,'KI-RO edition and scope audit','account_scope.py',['account_scope_22.json'],'Source audit and new bounded scope/subset tests',[21]),
 (23,'HT30 shared rates and third-quantity test','account_scope.py',['account_scope_23.json'],'New constrained model comparison and boundary-aware follow-up',[22]),
 (24,'Independent entity-type anchors','entity_identity.py',['entity_identity_24.json'],'Primary-argument audit plus targeted corpus census',[21]),
 (25,'Cohort identity controls','entity_identity.py',['entity_cohorts_25.json','entity_cohort_followup_25.json','entity_object_null_25.json'],'Prior lead reproduction plus object-collapsed null and permutation identifiability test',[24]),
 (26,'TI inventory and source qualification','ti_morphology.py',['ti_distribution.json'],'New distribution audit and damaged-reading qualification',[21]),
 (27,'TI matched-opportunity controls','ti_morphology.py',['ti_controls.json','ti_validation.json'],'New matched structural comparison; inherited HT104 ambiguity retained',[26]),
 (28,'Numerical-event coverage and scope','quantitative_events.py',['iteration28.json','quantity_events.json'],'Parser coverage repair and numerical scope diagnostics',[21]),
 (29,'Ritual order and complete omission','ritual_alternative.py',['ritual_alternative.json'],'Source-based completeness control, restoration correction and corpus test',[21]),
 (30,'Arithmetic discovery calibration','arithmetic_nulls.py',['iteration30.json'],'New exploratory nulls and reading/filter sensitivity',[28]),
 (31,'SA-RA2 matched basket models','sara_baskets.py',['sara_basket_models.json','sara_inventory.json','sara_checks.json'],'Primary-backed fixed-composition/nesting exclusions, no priority claim',[21]),
]
claims=[
 ('LA-021-001',21,'HT103 does not independently establish KI-RA as remainder.','inherited_conditional_candidate','GORILA V allows alternative numeral; lost leading values and account scope remain unresolved.','A=6.5 branch is exact but alternative readings remove it.','New reading/scope evidence independent of a desired equation.',['HT103'],'history/Linear_A_Iteration_21/REPORT.md'),
 ('LA-022-001',22,'HT94b closes with surviving 5[, not a certified complete 5.','source_qualification','Five surviving unit entries match the surviving digit; continuation damaged.','Complete subtotal is one branch.','Physical evidence resolves trailing edge.',['HT94b'],'iterations/022/source_ledger.json'),
 ('LA-022-002',22,'No nonempty subset of HT1 later amounts equals KI-RO197.','model_excluded_under_printed_values','All15 subsets of70,52,109,105 tested.','Local label/category or different scope remains.','Independent scope or different primary reading.',['HT1'],'results/account_scope_22.json'),
 ('LA-023-001',23,'HT30 matched blocks do not share one common positive rate under additive D and stable units.','conditional_model_exclusion','VIN ratio1/17 conflicts with OLE+TA ratio1/2 without selecting D value.','Commodity-specific quantities or different units remain.','Independent metrology or common-account anchor.',['HT30'],'results/account_scope_23.json'),
 ('LA-023-002',23,'HT114b has an edition-segmented VIN9, but no demonstrated third-vector link toHT30.','isolated_match_not_replication','Frozen SA-VIN token concealed an exact-label candidate; source overlay recovers it.','Same numerical value can belong to another account.','Second predicted commodity and independent entity/account link.',['HT114b','HT30'],'iterations/023/source_overlay.json'),
 ('LA-024-001',24,'MA-DI and PA-I-TO offer external type comparisons, not unique participants or direction.','limited_type_anchor','Linear B personal-name and place-type evidence separated from Linear A identity.','Reused name, designation, or a different historical referent.','Independent contextual role for a Linear A occurrence.',['HT85b','HT97a','HT118','HT120'],'iterations/024/REPORT.md'),
 ('LA-025-001',25,'HT86/95 is prior cohort evidence; the constant20:10 ratio adds no label-specific identity information.','prior_lead_with_new_identifiability_control','All120 assignments preserve factor2; object/Q-excluded overlap tested separately.','Shared administrative category rather than same historical persons.','Independent unit/event/heading interpretation.',['HT86a','HT95a','HT95b'],'iterations/025/REPORT.md'),
 ('LA-026-001',26,'PH(?)31b RI-RU-MA-TI has initial source damage omitted by the discovery index.','source_qualification','Published facsimile/normalized apparatus inspected.','Conventional complete reading remains a qualified branch.','Better independent evidence of first sign and boundary.',['PH(?)31b'],'sources/ti/source_reading_overrides.json'),
 ('LA-027-001',27,'Source-qualified TI comparisons do not establish a general productive role suffix.','unresolved_not_rejected','2/20 eligible ending types have bare matches;1/17 withoutHT104; matched controls executed.','Suffix, independent sign, lexical ending and mixed uses remain.','Independent base identity plus predictable contextual alternation.',['HT104','KN1a','MA2b'],'results/ti_controls.json'),
 ('LA-028-001',28,'Lowercase sign variants cause13 numeric events to be omitted by the inherited label parser.','verified_computational_correction','HT89 missing13 restores normalized87; full-event coverage retains uncertainty.','Parser omission does not settle other account discrepancies.','Use corrected event coverage and independently bounded scope.',['HT89','HT94a','HT100','HT127b'],'results/iteration28.json'),
 ('LA-029-001',29,'A mandatory complete canonical formula after the long opener fails on complete SYZa4.','model_exclusion','Published completeness and observed three-group inscription.','Short/alternative formula, unexpressed roles or different construction.','Source-edited cross-object comparison with independent role anchor.',['SYZa4'],'iterations/029/REPORT.md'),
 ('LA-029-002',29,'PKZa27 is not an unqualified complete U-NA-KA-NA-SI witness.','source_qualification','Original publication preserves partial U/DE-NA-KA sequence; normalized ending restored.','Expanded conventional formula remains conditional.','Independent complete witness rather than formula-based restoration.',['PKZa27'],'iterations/029/SOURCES.md'),
 ('LA-030-001',30,'Repaired repeated-label difference search yields only the damaged HT103 candidate.','conditional_candidate_no_replication','Published numeral sensitivity and two20,000-run exploratory nulls; zero raw-damage-free discoveries.','Additive/category alternatives, uncertain units and scope.','New independent evidence distinguishes transaction roles.',['HT103'],'results/iteration30.json'),
 ('LA-031-001',31,'HT114a/HT121 cannot be one fixed basket times one shared scale factor.','source_backed_model_exclusion','GRA10→5 versusNI1→2; stable per-commodity conversions cancel.','Variable composition, scopes, occasions or recipient groups.','Independent quantities/rates and out-of-fit predictions.',['HT114a','HT121'],'results/sara_basket_models.json'),
 ('LA-031-002',31,'Neither HT114a norHT121 basket is a componentwise whole/part of the other.','conditional_model_exclusion','GRA andNI move in opposite directions under comparable units/scopes.','Substitutions, extra transfers or unrelated obligations.','Independent account relation before semantic assignment.',['HT114a','HT121'],'results/sara_basket_models.json'),
]

def main():
    reg=json.loads((OLD/'registry/claims.json').read_text())
    original=list(reg['claims']);reg['updated_date']='2026-10-15'
    reg['authority']='Cumulative register: original44 records preserved; inherited iteration21 correction and campaign22–31 additions. Read CURRENT_STATE for scope; iterations11–20 not freshly re-audited.'
    for cid,n,claim,status,basis,rival,next_,witnesses,evidence in claims:
        reg['claims'].append({'id':cid,'iteration':n,'claim':claim,'disposition':status,'basis_and_limits':basis,
            'strongest_rival':rival,'evidence_needed_to_reopen_or_advance':next_,'witnesses':witnesses,
            'evidence_path':evidence,'evidence_access_level':'inherited primary audit' if n==21 else 'see cycle source ledger for per-witness inspection',
            'dependencies':['frozen iteration21 corpus','named source/segmentation/unit conditions in report'],
            'updated_date':'2026-10-15','campaign_archive':'iterations/022-031/Linear_A_Research_Iterations_22_31.zip',
            'novelty':'historical carry-forward' if n==21 else next(r[4] for r in rows if r[0]==n)})
    assert reg['claims'][:len(original)]==original
    dump(ROOT/'registry/claims.json',reg)
    experiments=json.loads((OLD/'registry/experiments.json').read_text());completion=[]
    for n,title,code,outs,novelty,deps in rows:
        record={'id':f'R{n:02d}','iteration':n,'title':title,'status':'completed','input':'data/discovery_snapshot.json',
                'code':f'code/{code}','outputs':[f'results/{p}' for p in outs],
                'report':f'iterations/{n:03d}/REPORT.md','depends_on':deps,'novelty':novelty,
                'limitations':'Source/reading/scope controls in report; no established action-and-role sentence.',
                'archive':'iterations/022-031/Linear_A_Research_Iterations_22_31.zip'}
        experiments.append(record);completion.append(record)
    dump(ROOT/'registry/experiments.json',experiments)
    dump(ROOT/'completion.json',{'range':[22,31],'completed_count':10,'execution':'Parallel branches with serial within-branch followups, plus cross-branch integration','integration_edges':[{'from':31,'to':23,'reason':'HT114b SA / VIN9 source segmentation'}],'iterations':completion})
    sources=json.loads((OLD/'registry/sources.json').read_text())
    sources.extend([
      {'id':'I21_FROZEN','title':'Iteration21 frozen discovery corpus','local':'data/discovery_snapshot.json','url':'https://github.com/mwenge/lineara.xyz','access':'Inherited immutable subset, not independent edition'},
      {'id':'I22_23_PRIMARY','title':'GORILA KI-RO and HT30 source audit','local':'iterations/022/source_ledger.json','access':'Normalized editions/apparatus for12 records; selected photos/facsimiles; see exact ledger'},
      {'id':'I24_25_ENTITY','title':'Entity and cohort source audit','local':'iterations/024/REPORT.md','access':'Primary research and selected GORILA edition pages; individual LB comparisons graded'},
      {'id':'I26_27_TI','title':'TI primary-source and override audit','local':'sources/ti/','access':'Selected GORILA scans inspected; source_reading_overrides.json records PH31 damage'},
      {'id':'I28_HT89','title':'GORILA I HT89 pp140–141','local':'sources/HT89_GORILA_I_scan177.jpg','url':'https://cefael.efa.gr/detail.php?actionID=page&serie_id=EtCret&volume_number=21&issue_number=1&sp=177&site_id=1','access':'Published photograph, facsimile and normalized edition visually inspected'},
      {'id':'I29_RITUAL','title':'Ritual completeness and restoration sources','local':'iterations/029/SOURCES.md','access':'Per-source text/image access and failed fetches recorded'},
      {'id':'I31_BASKETS','title':'GORILA HT114/121 plus corrigenda','local':'iterations/031/sources/provenance.json','access':'Five primary pages downloaded/visually inspected; exact hashes retained'},
    ])
    dump(ROOT/'registry/sources.json',sources)
    overlays=[
      {'document':'HT103','target':'first DA-KU-SE-NE amount','qualification':']6 J / ]8 alternative and possible leading loss;18J restoration is scholarly proposal','source':'history/Linear_A_Iteration_21/notes/HT103_SOURCE_AUDIT.md'},
      {'document':'HT94b','target':'KU-RO5','qualification':'5[; trailing damage prevents unqualified total','source':'iterations/022/source_ledger.json'},
      {'document':'HT30','target':'first CYP14½ and second *23M1','qualification':']14 J and1[ respectively','source':'iterations/022/source_ledger.json'},
      {'document':'HT93b','target':'165 andKI-RO','qualification':'Leading loss; amount precedes KI-RO','source':'iterations/022/source_ledger.json'},
      {'document':'HT123+124b','target':'KI-RO5','qualification':'5[; trailing damage','source':'iterations/022/source_ledger.json'},
      {'document':'HT130','target':'SI-CYP','qualification':'Edition gives separate SI and *303; do not assume a ligature','source':'iterations/023/REPORT.md'},
      {'document':'HT114b','target':'SA-VIN9','qualification':'Edition segmentation SA / VIN9; retain isolated VIN9 candidate','source':'iterations/023/source_overlay.json'},
      {'document':'PH(?)31b','target':'RI-RU-MA-TI','qualification':'Initial sign/boundary damaged although index token unflagged','source':'sources/ti/source_reading_overrides.json'},
      {'document':'PKZa27','target':'U-NA-KA-NA-SI','qualification':'Full word includes restoration; U/DE and next signs have stated primary uncertainty','source':'iterations/029/SOURCES.md'},
      {'document':'HT104','target':'TI','qualification':'Suffix and separate ideogram parses remain allowed; arithmetic cannot choose','source':'history/Linear_A_Iteration_21/notes/HT104_EXTERNAL_CONSTRAINT.md'},
      {'document':'HT34','target':'KI-RO30[[7]]','qualification':'Erasure-excluded30 and retained37 branches; not a single invariant partition','source':'iterations/022/source_ledger.json'},
    ]
    dump(ROOT/'data/source_corrections.json',{'policy':'Documentation overlay; frozen snapshot unchanged. Individual cycle code applies its named corrections. Do not assume every correction is globally applied to all exploratory outputs.','corrections':overlays})
    print(f'Created cumulative register: {len(reg["claims"])} claims; {len(experiments)} experiment records; ten campaign cycles.')

if __name__=='__main__':main()
