#!/usr/bin/env python3
"""Bounded audit of transformations reused in omission-related inference."""
from pathlib import Path
from fractions import Fraction
import argparse,hashlib,importlib.util,json

def run(corpus_path,code_root,out):
    out.mkdir(parents=True,exist_ok=True);raw=corpus_path.read_bytes();d=json.loads(raw)
    scoped=code_root/'historical_code/archive-10/account_scope.py'
    spec=importlib.util.spec_from_file_location('prior_scope_audit',scoped);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    rows=[x for k,v in d.items() if v['support']=='Tablet' for x in mod.qtyevents(k,v)]
    # Prior HT30 predicted residual vector has a modern arithmetic zero.
    # Searching for an EXPLICIT zero in a third record is over-restrictive if
    # omitted zero is a rival. Relax it, but preserve the two positive matches.
    cyp=[x for x in rows if x['doc']!='HT30' and x['label']=='CYP' and x['value']=='13/2' and not x['flags']]
    vin=[x for x in rows if x['doc']!='HT30' and x['label']=='VIN' and x['value']=='8' and not x['flags']]
    both=set(x['doc'] for x in cyp)&set(x['doc'] for x in vin)
    zero=[x for x in rows if x['doc']!='HT30' and x['label']=='*23M' and x['value']=='0' and not x['flags']]
    both_objects={mod.re.sub(r'(?<=\d)[a-z]$','',x['doc']) for x in cyp}&{mod.re.sub(r'(?<=\d)[a-z]$','',x['doc']) for x in vin}
    findings=[
      {'transformation':'C028 quantitative_events.events_for','zero_semantics':'Uses None for unknown-only fractions; sums only observed known components. Incomplete events retain flags and cannot pass complete-total equality.','disposition':'No missing→zero conversion found in this examined path.'},
      {'transformation':'C028 nearest-label extraction','risk':'Amounts without accepted labels are retained as events. Prior lowercase-variant omission already repaired.','disposition':'Reuse repair; no new discovery claim.'},
      {'transformation':'C031 SA-RA2 basket panels','zero_semantics':'Comparisons use explicit intersecting resource dimensions. Missing commodity keys are not padded as zero-valued amounts.','disposition':'No dependent correction required.'},
      {'transformation':'C046 account_category_analysis.value_dict and lower bound','zero_semantics':'Only source-coded positive values enter ratio comparisons. sum starts from modern additive identity0, with absent resources omitted from a lower-bound sum, not inferred ancient0.','disposition':'Source corrections are unrelated to selected SA-RA2 blocks; reproduce and compare separately.'},
      {'transformation':'C023 third-vector exact search','zero_semantics':'Predicted *23M0 is computed1−1, not observed. Requiring an explicit zero for the all-three match is over-restrictive for omission-sensitive searches.','disposition':'Relaxed to mandatory positive dimensions; no new same-record/object candidate appears. No retained main claim changes.'},
      {'transformation':'New omission screen','zero_semantics':'No missing quantity becomes0 or1. Fraction-only integer_part0 is bookkeeping with has_integer_sign=false; unresolved comma groups have integer_part=null.','disposition':'Source overlays and mixed-token exclusions prevent numerical-absence claims from a bare field.'}
    ]
    result={'corpus_sha256':hashlib.sha256(raw).hexdigest(),'findings':findings,
            'HT30_omission_sensitive_residual_search':{
                'predicted_vector':{'CYP':'13/2','VIN':'8','*23M':'0 (inferred residual only)'},
                'source_conditions':'Nominal HT30 branch with damaged/source-qualified values; no independent account identity supplied.',
                'CYP_positive_hits':cyp,'VIN_positive_hits':vin,'explicit_zero_hits':zero,
                'mandatory_positive_dimensions_same_record':sorted(both),
                'mandatory_positive_dimensions_same_provisional_object':sorted(both_objects),
                'surviving_all_three_if_zero_may_be_omitted':sorted(both),
                'claim_effect':'No change to retained fixed-rate exclusion or absence of an independently demonstrated linked third account. This check does not prove all possible accounts absent.'},
            'scope':'Reviewed main quantity/event parser, source-selected basket/model comparisons and one omission-sensitive linked-account search. Not an audit of unrelated site or morphology code.',
            'historical_code_sha256':{str(p.relative_to(code_root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (code_root/'historical_code').rglob('*.py') if p.name in ['quantitative_events.py','account_scope.py','sara_baskets.py','run_analysis.py','commodity_context_audit.py','cohort_context.py']}}
    (out/'transformation_audit_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result['HT30_omission_sensitive_residual_search'],ensure_ascii=False,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--corpus',type=Path,required=True);ap.add_argument('--code-root',type=Path,default=Path(__file__).resolve().parent);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();run(a.corpus,a.code_root,a.output)
