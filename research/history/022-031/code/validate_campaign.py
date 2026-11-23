#!/usr/bin/env python3
"""Independent integrity and adversarial checks for the 22–31 campaign.

Run after the research scripts: python code/validate_campaign.py --rerun
The optional rerun executes each analysis in an isolated temporary directory
and compares bytes. Checks assess computation and evidence handling, never
whether an undeciphered word has acquired a demonstrated meaning.
"""
import argparse
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS, OBSERVATIONS = [], []


def load(relative):
    return json.loads((ROOT / relative).read_text())


def check(name, condition, detail=None):
    CHECKS.append({'check': name, 'passed': bool(condition), 'detail': detail})


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--rerun', action='store_true')
    opts = args.parse_args()
    corpus_path = ROOT / 'data/discovery_snapshot.json'
    corpus = load('data/discovery_snapshot.json')
    frozen_hash = sha(corpus_path)
    previous = ROOT / 'history/Linear_A_Iteration_21/data/discovery_snapshot.json'
    check('working corpus byte-identical to inherited corpus', sha(previous) == frozen_hash)
    mismatches = [k for k,d in corpus.items() if len(d['words']) != len(d['transliteratedWords'])]
    check('no alignment mismatch in any populated transliteration',
          not any(corpus[k]['transliteratedWords'] for k in mismatches), mismatches)

    declarations = []
    def collect_hashes(obj, where):
        if isinstance(obj,dict):
            for key,value in obj.items():
                if key in ('input_sha256','corpus_sha256','snapshot_sha256'):
                    declarations.append((where+'.'+key,value))
                else: collect_hashes(value,where+'.'+key)
        elif isinstance(obj,list):
            for i,value in enumerate(obj): collect_hashes(value,where+f'[{i}]')
    for path in sorted((ROOT / 'results').glob('*.json')):
        if path.name == 'validation.json': continue
        result = json.loads(path.read_text())
        collect_hashes(result,path.name)
    check('all analysis-declared corpus hashes match the frozen input',
          bool(declarations) and all(h == frozen_hash for _,h in declarations), declarations)

    # An independent Unicode check avoids trusting the transliteration parser
    # to validate its own integer conversion. It does not value fraction signs.
    n_numerals, numeral_disagreements = 0, []
    for doc, data in corpus.items():
        for pos, (text, raw) in enumerate(zip(data['transliteratedWords'], data['words'])):
            if text.isdecimal() and raw and all(0x10107 <= ord(c) <= 0x10133 for c in raw):
                n_numerals += 1
                value = sum(int(unicodedata.numeric(c)) for c in raw)
                if int(text) != value:
                    numeral_disagreements.append(dict(record=doc, position=pos, text=text, raw_value=value))
    check('unflagged encoded Aegean integers agree with editorial integers',
          not numeral_disagreements, {'checked': n_numerals, 'disagreements': numeral_disagreements})

    events = load('results/quantity_events.json')
    missing_numbers, duplicates, provenance_errors, crossed_lines = [], [], [], []
    for doc, data in corpus.items():
        if data['support'] != 'Tablet': continue
        covered = Counter(i for e in events[doc] for i in range(e['start'], e['end']))
        # Digits (including vulgar-fraction numerator/denominator glyphs) identify
        # the exact-number tokens independently of the production regex.
        for i,t in enumerate(data['transliteratedWords']):
            numeric = bool(t) and all(c.isdecimal() for c in t)
            fraction = '⁄' in t and '≈' not in t and all(c.isnumeric() or c == '⁄' for c in t)
            if (numeric or fraction) and not covered[i]: missing_numbers.append((doc,i,t))
        duplicates.extend((doc,i,n) for i,n in covered.items() if n != 1)
        for e in events[doc]:
            a,b=e['start'],e['end']
            if e['quantity_tokens'] != data['transliteratedWords'][a:b] or e['raw_quantity'] != data['words'][a:b]:
                provenance_errors.append((doc,a,b))
            if any(t in {'\n','\\n','𐄁'} for t in e['quantity_tokens']): crossed_lines.append((doc,a,b))
    check('every explicit tablet number is represented exactly once', not missing_numbers and not duplicates,
          {'missing': missing_numbers, 'duplicated': duplicates})
    check('all quantity-event spans reproduce their source arrays', not provenance_errors, provenance_errors)
    check('no quantity run combines amounts across a line or divider', not crossed_lines, crossed_lines)

    sys.path.insert(0, str(ROOT/'code'))
    from quantitative_events import events_for
    # Adversarial source features have externally specified expected outcomes.
    examples = {
        'unresolved_fraction': (['X','3','≈ ¹⁄₆'], ['𐘀','𐄉','𐝉']),
        'unknown_only': (['X','.3'], ['𐘀','𐝉']),
        'metrological_value': (['X','3','double mina'], ['𐘀','𐄉','𐝋']),
        'lowercase_identifier': (['VIR+*313a','13'], ['𐙇','𐄐𐄉']),
        'separate_lines': (['X','1','\n','2'], ['𐘀','𐄇','\n','𐄈']),
        'damage': (['X','6'], ['𐘀','𐝫𐄌']),
        'rule_blocks_marker': (['KU-RO','—','X','1'], ['𐙂𐘵','—','𐘀','𐄇']),
        'lacuna_blocks_marker': (['KU-RO','𐝫','X','1'], ['𐙂𐘵','𐝫','𐘀','𐄇']),
    }
    adversarial = {name: events_for(name, {'transliteratedWords':t,'words':r}) for name,(t,r) in examples.items()}
    check('unknown fraction and metrology cannot produce complete quantities',
          all(not adversarial[x][0]['complete_editorial_quantity'] for x in ['unresolved_fraction','unknown_only','metrological_value']))
    check('unknown-only fraction stays unknown rather than zero', adversarial['unknown_only'][0]['quantity'] is None)
    check('lowercase sign identifiers do not discard their numerals',
          adversarial['lowercase_identifier'][0]['label']=='VIR+*313a' and adversarial['lowercase_identifier'][0]['quantity']=='13')
    check('newline-separated quantities stay separate',
          [x['quantity'] for x in adversarial['separate_lines']]==['1','2'])
    check('damage stays flagged even when editorial amount is numeric',
          'raw_quantity_damage' in adversarial['damage'][0]['flags'] and not adversarial['damage'][0]['raw_quantity_unflagged'])
    check('rule and lacuna block a stranded accounting marker',
          all(adversarial[x][0]['marker'] is None for x in ['rule_blocks_marker','lacuna_blocks_marker']))

    r30 = load('results/iteration30.json')
    eq_errors, unflagged_hits = [], []
    for hit in r30['observed_hits']:
        if Fraction(hit['A']) != Fraction(hit['B'])+Fraction(hit['C']): eq_errors.append(hit)
        rows = [next(e for e in events[hit['document']] if e['start']==i) for i in hit['positions']]
        if [e['quantity'] for e in rows] != [hit['A'],hit['B'],hit['C']]: eq_errors.append(hit)
        if all(e['raw_quantity_unflagged'] and 'raw_label_damage' not in e['flags'] for e in rows):
            unflagged_hits.append(hit)
    check('reported repeated-label equalities reproduce source event values', not eq_errors, eq_errors)
    OBSERVATIONS.append({'finding':'strict source-damage sensitivity', 'discovery_hits':len(r30['observed_hits']),
                         'hits_without_raw_label_or_quantity_damage':len(unflagged_hits),
                         'meaning':'A valid arithmetic match does not make its underlying inscription complete.'})
    hist_errors=[]
    for name,n in r30['nulls'].items():
        histogram={int(k):v for k,v in n['histogram'].items()}
        target={int(k):v for k,v in n['target_histogram'].items()}
        reps=n['replicates']
        reconstructed=sum(v for k,v in histogram.items() if k>=n['observed_candidates'])
        target_tail=sum(v for k,v in target.items() if k>=n['target_observed'])/reps
        mean=sum(k*v for k,v in histogram.items())/reps
        if not (sum(histogram.values())==reps==sum(target.values()) and
                reconstructed==n['runs_at_least_observed'] and
                abs(reconstructed/reps-n['empirical_tail_frequency'])<1e-12 and
                abs(target_tail-n['target_empirical_tail_frequency'])<1e-12 and
                abs(mean-n['mean_candidates'])<1e-12): hist_errors.append(name)
    check('null counts, moments and tails reconcile independently', not hist_errors, hist_errors)

    cohorts=load('results/entity_cohorts_25.json')
    cohort_errors=[]
    for branch in ['broad','strict']:
        result=cohorts[branch]; sets={k:set(v) for k,v in result['sets'].items()}
        freq=Counter(x for s in sets.values() for x in s)
        if dict(freq)!=result['label_face_frequency'] or sum(map(len,sets.values()))!=result['incidences']:
            cohort_errors.append((branch,'margins'))
        for pair in result['prespecified_pairs']:
            overlap=sets.get(pair['a'],set()) & sets.get(pair['b'],set())
            if sorted(overlap)!=pair['common'] or len(overlap)!=pair['overlap']:
                cohort_errors.append((branch,pair['a'],pair['b']))
    check('cohort margins and pair overlaps reproduce stored incidence sets',not cohort_errors,cohort_errors)
    check('damage filtering never adds a cohort label',all(set(v)<=set(cohorts['broad']['sets'].get(k,[])) for k,v in cohorts['strict']['sets'].items()))

    ritual=load('results/ritual_alternative.json')
    modes=ritual['modes']
    check('PKZa27 full reconstructed groups cannot serve as strict independent replication',
          not any(o['record']=='PKZa27' for o in modes['source_corrected_exact']['occurrences']))
    check('complete short formula control actually lacks all four canonical later families',
          next(r for r in modes['normalized_exact']['records'] if r['record']=='SYZa4')['sequence']==['A'])
    order_errors=[]
    for mode,result in modes.items():
        for pair,p in result['pairs'].items():
            a,b=pair.split('->')
            for doc in p['forward_records']:
                row=next(r for r in result['records'] if r['record']==doc)
                positions={h['family']:h['position'] for h in row['hits']}
                if not positions[a]<positions[b]:order_errors.append((mode,pair,doc))
    check('reported ritual precedence follows retained source positions',not order_errors,order_errors)

    source_branch=load('results/account_scope_23.json')['later_iteration31_source_supplement']
    check('source-aware VIN9 recovery is retained without rewriting the frozen token',
          corpus['HT114b']['transliteratedWords']==['SA-VIN','9'] and
          any(x['doc']=='HT114b' and x['value']=='9' for x in source_branch['predicted_VIN9_source_aware_hits']) and
          not source_branch['independently_shared_entity_with_HT30_established'])
    ti=load('results/ti_distribution.json')
    source_pairs=ti['multisign_pairs_retained_after_targeted_source_audit']
    check('the PH31 source qualification reduces strict TI-pair claims',
          len(source_pairs)<len(ti['clean_multisign_base_types']) and 'RI-RU-MA-TI' not in source_pairs)

    followup=load('results/entity_cohort_followup_25.json')
    av,bv=followup['vectors']['HT95a'],followup['vectors']['HT95b']
    changes=[av[k]-bv[k] for k in av.keys() & bv.keys()]
    check('HT95 shared-label vectors cross in both directions',min(changes)<0<max(changes))
    shared=set(followup['vectors']['HT86a']) & set(bv)
    check('HT86/95 factor-two pattern is independent of label assignments',
          len({followup['vectors']['HT86a'][k] for k in shared})==1 and
          len({bv[k] for k in shared})==1 and
          all(followup['vectors']['HT86a'][k]==2*bv[k] for k in shared))
    object_path=ROOT/'results/entity_object_null_25.json'
    if object_path.exists():
        objects=load('results/entity_object_null_25.json')
        errors=[]
        for name,result in [('main',objects),('without_MI_NU_TE',objects['sensitivity_excluding_MI_NU_TE'])]:
            target=result['target_object_sets']
            a,b=set(target['HT86']),set(target['HT95'])
            withheld=set(result['withheld_labels'])
            if withheld & (a|b) or len(a&b)!=result['target_overlap']:errors.append((name,'target'))
            for hist_key,count_key,tail_key in [('target_null_histogram','target_tail_count','target'),('max_overlap_any_pair_null_histogram','global_tail_count','global_max')]:
                hist={int(k):v for k,v in result[hist_key].items()}
                count=sum(v for k,v in hist.items() if k>=result['target_overlap'])
                if sum(hist.values())!=result['samples'] or count!=result[count_key] or abs((count+1)/(result['samples']+1)-result['tail_fractions_plus_one'][tail_key])>1e-12:
                    errors.append((name,hist_key))
        check('object-level null retains withheld-label and tail-count controls',not errors,errors)

    basket=load('results/sara_basket_models.json')
    aa,bb=basket['amounts']['HT114a'],basket['amounts']['HT121']
    # This two-sign witness must survive removal of every other commodity.
    check('basket exclusion survives omitting oil wine and livestock signs',
          aa['GRA']*bb['NI'] != aa['NI']*bb['GRA'] and
          bb['GRA']<aa['GRA'] and bb['NI']>aa['NI'])
    fitted=basket['minimax_relative_target_error']
    scale=Fraction(fitted['best_k']); error=Fraction(fitted['minimum_error'])
    losses={k:abs(scale*aa[k]-bb[k])/bb[k] for k in aa}
    # Active lower/upper constraints touching proves this is the optimum,
    # independently of the production closed-form formula.
    lower=max((1-error)*Fraction(bb[k],aa[k]) for k in aa)
    upper=min((1+error)*Fraction(bb[k],aa[k]) for k in aa)
    check('reported basket minimax error is attained and optimal',max(losses.values())==error and lower==upper==scale)
    check('all ten iteration reports are present',
          all((ROOT/f'iterations/{i:03}/REPORT.md').is_file() and (ROOT/f'iterations/{i:03}/REPORT.md').stat().st_size>100 for i in range(22,32)))

    if opts.rerun:
        jobs={
            'account_scope.py':['account_scope_22.json','account_scope_23.json'],
            'entity_identity.py':['entity_identity_24.json','entity_cohorts_25.json','entity_cohort_followup_25.json','entity_object_null_25.json'],
            'ti_morphology.py':['ti_distribution.json','ti_controls.json','ti_validation.json'],
            'quantitative_events.py':['quantity_events.json','iteration28.json'],
            'ritual_alternative.py':['ritual_alternative.json'],
            'arithmetic_nulls.py':['iteration30.json'],
            'sara_baskets.py':['sara_inventory.json','sara_basket_models.json','sara_checks.json'],
        }
        with tempfile.TemporaryDirectory(prefix='linear_a_independent_') as name:
            temp=Path(name)
            for folder in ['code','data','history','iterations','sources']:
                shutil.copytree(ROOT/folder,temp/folder,ignore=shutil.ignore_patterns('__pycache__','*.jpg','*.png','*.pdf','*.zip'))
            (temp/'results').mkdir()
            for script, outputs in jobs.items():
                proc=subprocess.run([sys.executable,str(temp/'code'/script)],cwd=temp,capture_output=True,text=True)
                differences=[f for f in outputs if not (temp/'results'/f).exists() or
                             (temp/'results'/f).read_bytes()!=(ROOT/'results'/f).read_bytes()]
                check('clean-directory reproduction: '+script,proc.returncode==0 and not differences,
                      {'exit_code':proc.returncode,'different_outputs':differences,'stderr_tail':proc.stderr[-1500:] if proc.returncode else ''})
    else:
        OBSERVATIONS.append({'finding':'isolated reproduction not requested','run':'python code/validate_campaign.py --rerun'})

    output={'review_scope':'software integrity, provenance retention, adversarial source features and reproduction',
            'corpus_sha256':frozen_hash,'checks':CHECKS,'observations':OBSERVATIONS,
            'passed':sum(c['passed'] for c in CHECKS),'failed':sum(not c['passed'] for c in CHECKS),
            'language_decipherment_established':False,
            'interpretation':'Passing these checks supports reproducible computation. It cannot certify readings, identify ancient referents, discriminate action meanings or establish a translated sentence.'}
    (ROOT/'results/validation.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'passed':output['passed'],'failed':output['failed'],'failures':[c for c in CHECKS if not c['passed']]},indent=2))
    return int(output['failed']>0)


if __name__=='__main__':
    raise SystemExit(main())
