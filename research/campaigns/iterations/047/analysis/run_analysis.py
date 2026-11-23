#!/usr/bin/env python3
"""Reproduce Campaign 047's omission discovery and exact constraint analyses.

Python 3.10+; standard library only. Sources are frozen and copied unchanged.
Use --output to write a new results directory without altering released results.
Source judgments in overlays and constraint_inputs.json are explicit inputs;
running the arithmetic does not validate those judgments or decode Linear A.
"""
from pathlib import Path
import argparse
import contextlib
import hashlib
import io
import json
import subprocess
import sys

import apply_omission_overlays
import audit_historical_transforms
import constraint_tests
import livestock_screen
import roundel_initial_test
import screen_omissions

ROOT = Path(__file__).resolve().parent
FROZEN_SHA256 = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--corpus', type=Path, default=ROOT/'inputs/discovery_snapshot.json')
    ap.add_argument('--output', type=Path, default=ROOT/'reproduced')
    ap.add_argument('--c046-inputs', type=Path, default=ROOT/'inputs/c046')
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    checks = []
    logs = {}

    def check(name, condition, observed):
        checks.append({'check': name, 'passed': bool(condition), 'observed': observed})
        if not condition:
            raise AssertionError((name, observed))

    def step(name, fn, *call_args):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            fn(*call_args)
        logs[name] = stream.getvalue()

    original_sha = sha(args.corpus)
    check('frozen source matches recovered C046 corpus', original_sha == FROZEN_SHA256, original_sha)
    step('source_overlay', apply_omission_overlays.run, args.corpus, args.output/'overlays')
    working = args.output/'overlays/working_discovery_snapshot.json'
    step('raw_screen', screen_omissions.run, args.corpus, args.output/'screen')
    step('corrected_screen', screen_omissions.run, working, args.output/'corrected_screen')
    step('exact_constraints', constraint_tests.run, ROOT/'constraint_inputs.json', args.output/'constraints')
    step('roundel_initials', roundel_initial_test.run, working, args.output/'roundel_initial')
    step('livestock', livestock_screen.run, working, args.output/'livestock')
    step('historical_transform_audit', audit_historical_transforms.run, working, ROOT, args.output/'audit')

    target = args.output/'c046_dependency_check'
    completed = subprocess.run([
        sys.executable, str(args.c046_inputs/'account_category_analysis.py'),
        '--corpus', str(working),
        '--overlay', str(args.c046_inputs/'account_source_overlay.json'),
        '--output', str(target)
    ], text=True, capture_output=True, check=True)
    logs['c046_dependency_rerun'] = completed.stdout
    old = read(args.c046_inputs/'baseline_account_category_results.json')
    new = read(target/'account_category_results.json')
    same = {k:v for k,v in old.items() if k != 'inputs'} == {k:v for k,v in new.items() if k != 'inputs'}
    comparison = {
        'account_results_identical_excluding_input_provenance': same,
        'old_inputs': old['inputs'], 'new_inputs': new['inputs'],
        'cause':'Working corrections affect HTWc3024, HT86b, GOWc3 and PH(?)31b; none enters the selected C046 SA-RA2 numerical contrasts.',
        'fraction_or_zero_assumptions_changed':False
    }
    write(target/'reproduction_comparison.json', comparison)
    check('C046 scientific results unchanged', same, comparison)

    raw = read(args.output/'screen/screen_summary.json')
    current = read(args.output/'corrected_screen/screen_summary.json')
    check('full inventory retained', raw['index_records'] == current['index_records'] == 1721, current['index_records'])
    check('numerical token coverage correction', (raw['numeric_records'],current['numeric_records']) == (394,395), [raw['numeric_records'],current['numeric_records']])
    check('roundel rows and provisional objects distinguished', (current['roundel_records'],current['roundel_provisional_objects']) == (151,150), [current['roundel_records'],current['roundel_provisional_objects']])
    check('roundel numerical token coverage correction', (raw['roundel_numeric_records'],current['roundel_numeric_records']) == (7,8), [raw['roundel_numeric_records'],current['roundel_numeric_records']])
    check('sole array alignment exception retained and excluded from joining', [x['record'] for x in current['source_alignment_anomalies']] == ['KNZg57b'], current['source_alignment_anomalies'])
    check('erased HT86b removed from intact terminal candidate screen', raw['terminal_tablet_labels_without_source_damage_flags'] == ['HT86b:token10'] and not current['terminal_tablet_labels_without_source_damage_flags'], {'raw':raw['terminal_tablet_labels_without_source_damage_flags'],'corrected':current['terminal_tablet_labels_without_source_damage_flags']})
    opportunities = {x['opportunity_id']:x for x in read(args.output/'corrected_screen/token_opportunity_screen.json')}
    boundary = []
    for key, expected in [('HT8b:token0',1),('HT49a:token42',1),('HT101:token24',2),('KH31:token2',None),('PH8a:token10',2)]:
        found = opportunities[key]['integer_part_observed']
        boundary.append({'opportunity_id':key,'observed_integer_part_with_section_stop':found,'expected':expected})
    check('section boundaries prevent five demonstrated numerical misattachments', all(x['observed_integer_part_with_section_stop']==x['expected'] for x in boundary), boundary)
    check('line continuation preserved as flagged discovery links', current['crossline_numeric_links']==74, current['crossline_numeric_links'])
    d = read(working)
    go = screen_omissions.numeric_info(d['GOWc3']['words'][1])
    check('GO3 comma groups recognized without addition to22', go is not None and go.get('group_relation_unresolved') and go['integer_part'] is None, go)
    check('three upstream HTML blanks have explicit frozen quantities', all(any(ts[i]==label and ts[i+1]==quantity for i in range(len(ts)-1)) for rid,label,quantity in [('HT49a','KI','1'),('HT50a','OLE+E','¹⁄₂'),('KH11','*306','1')] for ts in [d[rid]['transliteratedWords']]), ['HT49a KI1','HT50a OLE+E J','KH11 *3061'])

    exact = read(args.output/'constraints/exact_constraint_results.json')
    check('HT89 exhaustive subset result', exact['HT89']['all_subset_count']==32 and len(exact['HT89']['matching_subsets'])==1, exact['HT89']['matching_subsets'])
    units = exact['HT89']['reading_sensitivity'][1]
    check('HT89 final7 sensitivity includes at least one unclassified entry', units['possible_subset_totals']==['27','37','47','87'] and units['every_admissible_subset_contains_an_unclassified_entry'] and not units['both_unclassified_entries_always_included'], units)
    check('HT118 retains scope and reading nonidentifiability', exact['HT118']['closed_shared_scope_equation']=='q = T - 15' and exact['HT118']['branches'][0]['observed_zero'] is False and exact['HT118']['branches'][2]['q'] is None, exact['HT118']['branches'])
    initials = read(args.output/'roundel_initial/roundel_A_initial_results.json')
    check('A-initial index cohort counted as four objects', initials['A_initial_object_count']==4, initials['A_initial_objects_in_frozen_or_working_index'])
    branches = initials['primary_defined_expanded_face_numeral_cohort_branches']
    check('GO3 lacks a designation and is never called observed non-A', all(b['initial_status_for_GOWc3'] is None and 'GOWc3' in b['no_syllabic_designation'] and 'GOWc3' not in b['observed_non_A_designations'] for b in branches), branches)
    check('HT3016 reading branch tests actual non-A designation', all(('HTWc3016' in b['observed_non_A_designations']) == b['accept_HT3016_numeral'] for b in branches), [{'ZA2':b['accept_ZA2_numeral'],'HT3016':b['accept_HT3016_numeral'],'objects':b['face_numeral_object_count'],'A_designations':b['A_initial_designation_count'],'non_A':b['observed_non_A_designations']} for b in branches])
    livestock = read(args.output/'livestock/livestock_screen_summary.json')
    check('restricted livestock coverage', (livestock['graphic_candidate_occurrences'],livestock['immediately_numerically_followed']) == (47,34), [livestock['graphic_candidate_occurrences'],livestock['immediately_numerically_followed']])
    audit = read(args.output/'audit/transformation_audit_results.json')
    residual = audit['HT30_omission_sensitive_residual_search']
    check('HT30 zero-optional residual search gives no new object match', not residual['mandatory_positive_dimensions_same_record'] and not residual['mandatory_positive_dimensions_same_provisional_object'], residual)
    check('frozen source unchanged after reproduction', sha(args.corpus)==original_sha, sha(args.corpus))

    result = {
        'passed':all(x['passed'] for x in checks),'check_count':len(checks),
        'source_sha256':original_sha,'working_source_sha256':sha(working),
        'scope':'Source-qualified discovery, exact conditional arithmetic, four roundel reading branches and C046 numerical dependency reproduction. This is not a validation of a translated administrative status.',
        'checks':checks,
        'final_counts':{
            'index_records':current['index_records'], 'provisional_objects':current['provisional_physical_object_groups'],
            'recognized_numerical_records_raw':raw['numeric_records'],'recognized_numerical_records_corrected':current['numeric_records'],
            'lexical_screen_slots':current['lexical_token_slots_screened'],'unnumbered_screen_candidates':current['unnumbered_labels_on_numeric_records'],
            'crossline_numeric_links':current['crossline_numeric_links'],'raw_unqualified_interior_flags':current['unqualified_interior_unnumbered_screen'],
            'roundel_records':current['roundel_records'],'roundel_provisional_objects':current['roundel_provisional_objects'],
            'roundel_numerical_records_raw':raw['roundel_numeric_records'],'roundel_numerical_records_corrected':current['roundel_numeric_records'],
            'roundel_numerical_records_plus_located_HT3004':9,
            'all_counts_are_coverage_not_ancient_omission_prevalence':True
        },
        'code_sha256':{p.name:sha(p) for p in sorted(ROOT.glob('*.py'))},
        'frozen_audit_input_sha256':{str(p.relative_to(ROOT)):sha(p) for p in sorted((ROOT/'inputs').rglob('*')) if p.is_file()}
    }
    write(args.output/'REPRODUCTION_CHECK.json',result)
    write(args.output/'reproduction_logs.json',logs)
    report = f"""# Reproduction check\n\nAll **{len(checks)} checks passed**.\n\nFrozen corpus SHA256: `{original_sha}`.\n\nWorking source SHA256: `{sha(working)}`.\n\nThe source remains unchanged. The corrected screen contains 1,721 records, 395 records with recognized numerical tokens, and 151 roundel records grouped into 150 provisional objects. The numerical-token roundel count is 8; a separately located A713 mark on HTWc3004 gives 9 documented numerical-graphic records/objects within this inventory. These are coverage counts, not ancient omission rates.\n\nHT89: all 32 subsets were enumerated; only all five quantities sum to 87. With only final units 7 retained, subset totals 27, 37, 47 and 87 remain; every such subset includes at least one entry without a repeated classifier. HT118 retains `q = T - 15` only under shared closed scope, with explicit conditional-zero and different-scope branches. No recorded zero is introduced.\n\nThe A-initial test keeps four reading branches and treats GO3's absent designation separately from a written non-A designation. HT3016 supplies the latter only if its disputed numeral is accepted.\n\nC046's scientific result JSON is identical after removing input-provenance metadata. Its positive-amount model exclusions remain unchanged; this reproduction supplies no zero convention or transaction direction.\n\nSee `REPRODUCTION_CHECK.json` for every check and source/code hashes, and `README.md` for commands and limits.\n"""
    (args.output/'REPRODUCTION_CHECK.md').write_text(report)
    print(json.dumps({'passed':result['passed'],'check_count':len(checks),'source_sha256':original_sha,'working_source_sha256':sha(working),'final_counts':result['final_counts'],'C046_scientific_results_unchanged':same},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
