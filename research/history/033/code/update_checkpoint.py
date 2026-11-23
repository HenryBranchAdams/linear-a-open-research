#!/usr/bin/env python3
"""Build this iteration's append-only registers and explicit source overlay.

Historical claims are compared as JSON values, not silently revised. This
script does not acquire sources, infer ancient meanings or alter the corpus.
"""
from copy import deepcopy
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-10-16'
ARCHIVE = 'iterations/033/Linear_A_Iteration_33.zip'


def read(path):
    return json.loads((ROOT / path).read_text())


def write(path, value):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def run():
    corpus_bytes = (ROOT / 'data/discovery_snapshot.json').read_bytes()
    digest = hashlib.sha256(corpus_bytes).hexdigest()
    expected = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
    assert digest == expected
    corpus = json.loads(corpus_bytes)
    obs = read('data/source_observations.json')
    sy_raw = corpus['SYZa2']['transliteratedWords']
    assert sy_raw[3] == '1'
    minimum = list(sy_raw)
    minimum[3] = 'DIVIDER'
    overlay = {
        'iteration': 33,
        'id': 'R33-CRITICAL-OVERLAY',
        'frozen_input_sha256': digest,
        'original_index_modified': False,
        'inherited_overlay': 'data/inherited_source_overlays.json',
        'precedence': 'New source-backed overlay for current analysis; earlier overlays retained as historical decisions.',
        'SYZa2': {
            'raw_transliteratedWords': sy_raw,
            'minimal_divider_overlay': minimum,
            'minimal_overlay_retains_legacy_lexical_aliases': True,
            'legacy_alias_warning': 'OLIV and OLE in the minimal view are inherited index aliases, not established function or meaning in this object.',
            'correction': {
                'zero_based_index_token': 3, 'raw': '1', 'critical': 'DIVIDER',
                'source_observation': 'R33-O001',
                'basis': 'GORILA V64–65; Muhly–Olivier204 and especially punctuation table221.',
                'conversion_cause_established': False,
            },
            'critical_regions': deepcopy(obs['witnesses']['SYZa2']['physical_regions']),
            'sign_function': {
                'AB122': {'shape_reading': 'qualified AB122; AB27 alternative discussed', 'function': None, 'material_meaning_in_this_text': None, 'grammatical_role': None},
                'A302': {'shape_reading': 'qualified A302; unspecified syllabogram also considered', 'function': None, 'material_meaning_in_this_text': None, 'grammatical_role': None},
            },
            'publication_numbering_crosscheck': deepcopy(obs['witnesses']['SYZa2']['publication_numbering_crosscheck']),
            'syntax': {'region_b_sentence_end': None, 'b_and_d_same_clause': None, 'b_and_d_different_clause': None},
        },
        'SYZa4': {
            'qualified_sign': deepcopy(obs['witnesses']['SYZa4']['qualifier_at_second_group_final_sign']),
            'complete_short_form_is_inherited_result': True,
            'source': 'R33-S1 pp207–208',
        },
        'KOZa1': {
            'physical_map': 'data/source_observations.json#witnesses.KOZa1',
            'conventional_sound_values_independently_established_here': False,
            'AB27_AB122_rival': {'full_paper_inspected': False, 'source': 'R33-S4', 'correction_adopted': False},
        },
        'qa_corrections': deepcopy(obs.get('qa_corrections', [])),
        'semantic_result': {'action': None, 'participant_roles': None, 'independent_new_objects': 0},
    }
    write('data/critical_overlays_33.json', overlay)

    common = {
        'iteration': 33, 'updated_date': DATE, 'campaign_archive': ARCHIVE,
        'archive_path_resolution': 'New evidence paths relative to iteration33 archive root; earlier records retain their stated historical checkpoint scope.',
        'novelty': 'New-to-project source control or bounded calculation; no claim of bibliographic priority or new ancient attestation.',
    }
    additions = [
        {
            'id': 'LA-033-001',
            'claim': 'Original/revised editions support a divider, not a numeral, at the frozen SYZa2 index1 position; a named critical overlay records this without altering the index.',
            'disposition': 'original_edition_arbitration_of_iteration32_source_conflict',
            'witnesses': ['SYZa2'],
            'evidence_path': 'data/critical_overlays_33.json',
            'additional_evidence_paths': ['data/source_observations.json', 'agents/source/SOURCE_AUDIT.md', 'sources/ritual_source_ledger.json'],
            'basis_and_limits': 'GORILA V64–65 and Muhly–Olivier204; the latter p221 sign table explicitly places both SYZa2a circular marks in punctuation. Edition-level determination, not object autopsy or explanation of the index conversion.',
            'strongest_rival': 'A numerical use would require physical/source evidence that addresses the explicit punctuation classification; mark shape alone is insufficient.',
            'evidence_needed_to_reopen_or_advance': 'A materially different original reading, object examination or documented editorial correction; no inferred numeral from a desired commodity interpretation.',
            'evidence_access_level': 'Original publisher images and original full-journal PDF inspected; source bytes digested, full newly downloaded sources not redistributed.',
            'dependencies': ['LA-032-001', 'R33-S1', 'R33-S2', 'immutable discovery snapshot'],
        },
        {
            'id': 'LA-033-002',
            'claim': 'Two conventional KOZa1 words cross external-face boundaries, rejecting an unqualified face-end-to-word/phrase-end rule; SYZa2b has a physical endpoint but no independently established sentence endpoint.',
            'disposition': 'new_source_based_physical_boundary_control',
            'witnesses': ['KOZa1', 'SYZa2'],
            'evidence_path': 'results/boundary_audit.json',
            'additional_evidence_paths': ['data/source_observations.json', 'code/boundary_audit.py', 'agents/review/FINAL_REVIEW.md'],
            'basis_and_limits': 'GORILA IV18–20: I-DA-A crosses b/c; I-PI-NA-MA crosses c/d within the inherited27-sign,7-word serialization. SY top-rim regions differ from KO external faces. Surviving SYd A-JA neither establishes nor excludes a clause link to b.',
            'strongest_rival': 'An inscription-specific SYb linguistic boundary remains possible; the general physical-boundary rule is what fails.',
            'evidence_needed_to_reopen_or_advance': 'Independent inscription-specific linguistic scope or comparable context; never use the desired lexical equation to define END.',
            'evidence_access_level': 'Original GORILA photos/facsimiles inspected; conventional sign labels and word spans inherited; independent derivation of crossings.',
            'dependencies': ['LA-032-002', 'R33-S1', 'R33-S2', 'R33-S3', 'retained conventional segmentation'],
        },
        {
            'id': 'LA-033-003',
            'claim': 'Original apparatus records SI–A302 overlap, explicitly suppressed in a straightened drawing, and qualified sign identifications; sign shape still does not establish sign function, material meaning or role.',
            'disposition': 'original_apparatus_refinement_and_semantic_limit',
            'witnesses': ['SYZa2', 'SYZa4', 'KOZa1'],
            'evidence_path': 'data/source_observations.json',
            'additional_evidence_paths': ['data/critical_overlays_33.json', 'agents/source/SOURCE_AUDIT.md', 'sources/ritual_source_ledger.json'],
            'basis_and_limits': 'GORILA V65 and Muhly–Olivier205 n19 document overlap; no divider or stroke order follows. SYZa4 AB17 preferred over harder AB02; SYZa2 AB80 preferred over AB39, with AB122/AB27 and possible unidentified syllabogram at finalb. KO AB27/AB122/rebus rival is abstract-only and not adopted as correction.',
            'strongest_rival': 'Syllabic/rebus expression, inline material sign and separate addition remain open; physical overlap alone does not select one.',
            'evidence_needed_to_reopen_or_advance': 'Full relevant paleographic argument, better physical evidence or independent functional/role anchor. Preserve unequal source support.',
            'evidence_access_level': 'Original Syme/GORILA apparatus inspected; Montecchi rebus paper abstract/author summary only.',
            'dependencies': ['LA-032-003', 'R33-S1', 'R33-S2', 'R33-S4'],
        },
        {
            'id': 'LA-033-004',
            'claim': 'HT86/95 share the source-defined certain Room7 recovery group; original GORILA assigns HT86 to Hand6 and leaves HT95 blank, so known same-hand or same-event linkage is unavailable.',
            'disposition': 'newly_recovered_archaeological_and_scribal_metadata_with_limits',
            'witnesses': ['HT86', 'HT95', 'HT122', 'HT154', 'HT154A'],
            'evidence_path': 'data/findspot_metadata.json',
            'additional_evidence_paths': ['data/scribe_metadata.json', 'agents/accounts/ACCOUNTS_AUDIT.md', 'sources/accounts_source_ledger.json'],
            'basis_and_limits': 'Montecchi2019 abstract417–418 supplies context categories; GORILA V83,85–86 supplies hand/museum concordance.2010 vs2019 HT122 Room7/9 conflict kept separate;2019 governs. HT154 and154A have different museum IDs, unresolved index crosswalk. Hole/palimpsest evidence supplies no directed event.',
            'strongest_rival': 'Shared recovery location may combine dates, functions and original storage groups; tentative different-hand scholarship is not identification of two people.',
            'evidence_needed_to_reopen_or_advance': 'Full contextual/hand arguments, original finds documentation, readable relative sequence or independent physical event link; unknown hand must not become a shared class.',
            'evidence_access_level': '2019 author extract,2010 author full text and original GORILA scans; full2019 contextual chapter/diary appendix and fullMilitello2011 not accessed.',
            'dependencies': ['inherited HT86/95 cohort', 'R33-A1', 'R33-A2', 'R33-A3', 'R33-A4'],
        },
        {
            'id': 'LA-033-005',
            'claim': 'The inherited HT86/95 exact-label cohort remains distinctive in four source-defined room pools under fixed object/label incidence margins, without identifying people, a common event, an action or direction.',
            'disposition': 'new_context_conditioned_diagnostic_for_known_target',
            'witnesses': ['HT86', 'HT95', 'HT85', 'HT122'],
            'evidence_path': 'results/cohort_context.json',
            'additional_evidence_paths': ['results/cohort_summary.json', 'results/quantified_label_events.json', 'code/cohort_context.py', 'agents/review/REVIEW_CHECKS.json'],
            'basis_and_limits': 'Baseline exact shared labels5; target unique overlap maximum in all4pools. OmittingMI-NU-TE leaves4 and tiesHT85/122 in both pooled-room branches. Jaccard1vs1/7.12branches,2chains/branch,2000samples/chain, margins preserved. No quantity values scored; inherited eligibility limits retained. Retrospective, sampler mixing/uniformity not proved; no confirmatory p-values.',
            'strongest_rival': 'Recurring categories/institutions, commodity or layout conventions, archival subgroups and multiple-event reuse remain unmodeled alternatives to recurring historical people.',
            'evidence_needed_to_reopen_or_advance': 'New source-checked event/role or stock-scope anchor, materially discriminating contextual variable, or corrected reading/mapping. Repeating fixed-margin runs without new evidence is not another iteration.',
            'evidence_access_level': 'Frozen index plus human-coded source-defined room metadata; independently reconstructed extraction and all pair/result arithmetic; one production Markov-chain run.',
            'dependencies': ['LA-033-004', 'iteration25 bounded commodity-aware label extraction', 'global exclusion of both Q forms without merging', 'MI-NU-TE and local-flag sensitivities'],
        },
    ]
    claims = read('history/iteration32_claims.json')
    old = deepcopy(claims['claims'])
    claims['claims'].extend([{**common, **item} for item in additions])
    claims['authority'] = 'Cumulative research claims through iteration33. Preserve source access, rivals and conditional dispositions; this is not a decipherment.'
    claims['updated_date'] = DATE
    assert len(old) == 62 and claims['claims'][:62] == old and len(claims['claims']) == 67
    write('registry/claims.json', claims)

    experiments = read('history/iteration32_experiments.json')
    old_experiments = deepcopy(experiments)
    experiments.extend([
        {
            'id': 'R33-BOUNDARY', 'iteration': 33, 'title': 'Original ritual source arbitration and physical-boundary negative control',
            'status': 'completed', 'depends_on': [29, 32],
            'input': ['data/discovery_snapshot.json', 'data/source_observations.json'],
            'code': 'code/boundary_audit.py', 'archive': ARCHIVE, 'report': 'REPORT.md',
            'outputs': ['data/critical_overlays_33.json', 'results/boundary_audit.json'],
            'method': 'Original-edition inspection; explicit sign-to-physical-region and conventional-word map; algorithmic and independently implemented crossing derivation.',
            'novelty': 'New original-source adjudication and boundary control; prior alignments/absence census not rerun.',
            'limitations': 'Conventional sound values/word segmentation inherited; geometries differ; no inscription-specific sentence endpoint, action or role established.',
        },
        {
            'id': 'R33-CONTEXT', 'iteration': 33, 'title': 'HT86/95 exact-label diagnostic conditioned on archaeological context',
            'status': 'completed', 'depends_on': [25, 32],
            'input': ['data/discovery_snapshot.json', 'data/findspot_metadata.json', 'data/scribe_metadata.json'],
            'code': 'code/cohort_context.py', 'archive': ARCHIVE, 'report': 'REPORT.md',
            'outputs': ['results/quantified_label_events.json', 'results/cohort_context.json', 'results/cohort_summary.json', 'agents/review/REVIEW_CHECKS.json'],
            'method': 'Inherited bounded label eligibility; exact object sets; all-pairs overlap/Jaccard; four room pools and three sensitivities; degree-preserving double-edge-swap diagnostic with24seeded chains and48000retained samples.',
            'novelty': 'New source-defined context and within-pool margin conditioning for a previously known target. No new20:10ratio experiment.',
            'limitations': 'Selected-target retrospective analysis; heuristic incomplete label eligibility; source room categories not independently reconstructed from diaries; no known target same-hand group; semantic/commodity/layout/event confounds unresolved; no proven mixing or calibrated significance; no action/participant roles.',
        },
    ])
    assert len(experiments) == 18 and experiments[:16] == old_experiments
    write('registry/experiments.json', experiments)

    sources = read('history/iteration32_sources.json')
    old_sources = deepcopy(sources)
    for s in read('sources/ritual_source_ledger.json'):
        item = deepcopy(s)
        item.update({
            'checkpoint_archive': ARCHIVE,
            'path_scope': 'Source-ledger local/raw/rendered paths refer to acquisition execution under agents/source; full newly acquired external source files not redistributed.',
            'portable_provenance': 'sources/ritual_source_ledger.json',
        })
        sources.append(item)
    for s in read('sources/accounts_source_ledger.json')['sources']:
        if not s['id'].startswith('S'):
            continue
        item = deepcopy(s)
        item['original_agent_ledger_id'] = item['id']
        item['id'] = 'R33-A' + item['id'][1:]
        item.update({
            'checkpoint_archive': ARCHIVE,
            'path_scope': 'Source-ledger raw/inherited paths refer to acquisition execution under agents/accounts; full newly acquired external source files not redistributed.',
            'portable_provenance': 'sources/accounts_source_ledger.json',
            'independent_new_object_count': 0,
        })
        sources.append(item)
    assert len(sources) == 35 and sources[:25] == old_sources
    write('registry/sources.json', sources)
    print(json.dumps({'claims': len(claims['claims']), 'experiments': len(experiments), 'sources': len(sources), 'prior_records_preserved': True}))


if __name__ == '__main__':
    run()
