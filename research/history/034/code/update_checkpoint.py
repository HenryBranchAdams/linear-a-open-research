#!/usr/bin/env python3
"""Append Iteration34 records without changing inherited registry entries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text())


common = {
    'iteration': 34, 'updated_date': '2026-10-16',
    'campaign_archive': 'iterations/034/Linear_A_Iteration_34.zip',
    'archive_path_resolution': 'New paths relative to iteration34 archive root; inherited records retain historical checkpoint scope.',
    'novelty': 'New project source control or bounded analysis of known material; no bibliographic priority, new ancient object or decipherment claim.',
}
additions = [
    {
        'id': 'LA-034-001',
        'claim': 'DA-ME does not select one invariant following exact grain-compound sign in the source-checked HT86a and HT120 entries.',
        'disposition': 'restricted_exact_graphic_association_model_rejected',
        'witnesses': ['HT86a DA-ME GRA+B20', 'HT120 DA-ME GRA+K+L74'],
        'evidence_path': 'results/commodity_context_results.json',
        'additional_evidence_paths': ['data/critical_commodity_contexts.json', 'results/commodity_context_rows.json', 'results/commodity_context_omissions.json', 'code/commodity_context_audit.py', 'agents/review/REVIEW_CHECKS.json'],
        'basis_and_limits': 'GORILA I pp135 and205 directly support the two indexed adjacent forms; HT120 wraps physical lines1–2. Published Hand6 attribution for both objects is retained. Census of205 HT tablet records yields57 literal occurrences,41 labels and4 conflicting labels; all six branches retained. No quantities compared; no calibrated probability or priority claim. Exact graphic categories do not decode materials.',
        'strongest_rival': 'Broad commodity terms, contextual qualifiers, accounts, offices, places, people and homonyms can coexist with differing following compounds. Same spelling and shared hand need not identify one referent or event.',
        'evidence_needed_to_reopen_or_advance': 'A source correction affecting the exact sequence or compound, or an independently linked referent/event/role that makes competing readings predict different observations.',
        'evidence_access_level': 'Original edition images checked by lead/source reviewer; source-coded hand attribution; independent computational reconstruction.',
        'dependencies': ['GORILA_I_135', 'ARC34-S03', 'ARC34-S01', 'LA-033-004'],
    },
    {
        'id': 'LA-034-002',
        'claim': 'The source-checked KI-RE-TA-NA sequence occurs before two disjoint graphic families on HT108 and HT120.',
        'disposition': 'restricted_invariant_graphic_family_association_rejected',
        'witnesses': ['HT108 A100/102-family entry', 'HT120 GRA+B entry'],
        'evidence_path': 'results/graphic_family_results.json',
        'additional_evidence_paths': ['data/critical_commodity_contexts.json', 'agents/archive_context/component_check.json', 'agents/archive_context/HT108_HT120_COMPONENT_AUDIT.md'],
        'basis_and_limits': 'GORILA I pp174–175 and205 support the same four-sign label before an anthropomorphic-family sign and an AB120-family compound. VIR+[?] and automatic flags remain in the raw index; the precise qualifier provenance and variant/sex/adjunct interpretation are unresolved. Follow-up selected after the new census; not held-out prediction. The flagged HT2 witness is not required.',
        'strongest_rival': 'A place, account, office, category or personal designation can head/count different resources. Adjacent human notation does not establish that the label names that counted person or their grammatical role.',
        'evidence_needed_to_reopen_or_advance': 'A materially different sign-family reading, explanation of the indexed alias, or an independent referent and direction/action link.',
        'evidence_access_level': 'Original images inspected independently; component-level observation with unresolved narrower interpretation.',
        'dependencies': ['ARC34-S06', 'ARC34-S03', 'LA-034-001'],
    },
    {
        'id': 'LA-034-003',
        'claim': 'The inherited five-label cohort is partitioned3+2 across HT86a blocks and occurs together in one visible HT95a list.',
        'disposition': 'invariant_single_block_model_rejected_with_scope_limits',
        'witnesses': ['HT86a upper and lower blocks', 'HT95a', 'HT95b source limit'],
        'evidence_path': 'results/source_scope_results.json',
        'additional_evidence_paths': ['data/critical_commodity_contexts.json', 'notes/ANALYSIS_PLAN.md'],
        'basis_and_limits': 'Original GORILA I pp135,155 support the horizontal division and list. Source-mapped indices validated before result calculation. Commodity carryover is an explicit assumption. HT95b later header scope and commodity remain null across uncertain traces. QA-RA2-WA and QE-RA2-U are not merged; no numerical ratio used.',
        'strongest_rival': 'Recurring persons, places, accounts or categories may be grouped differently; block change alone cannot identify headers as recipients or lists as contributors.',
        'evidence_needed_to_reopen_or_advance': 'A reading/layout correction or independently anchored meaning, scope or role relationship.',
        'evidence_access_level': 'Original edition layout checked; deterministic partition from explicit human-coded mapping.',
        'dependencies': ['GORILA_I_135', 'GORILA_I_155', 'LA-033-005'],
    },
    {
        'id': 'LA-034-004',
        'claim': 'The newly accessed full2019 contextual discussion does not supply a named HT86/95 subpacket, temporal sequence or independent direction anchor in the inspected material.',
        'disposition': 'source_access_gate_completed_bounded_role_result_unresolved',
        'witnesses': ['HT86', 'HT95', 'HT120', 'Casa del Lebete Rooms7/9'],
        'evidence_path': 'agents/archive_context/observations.json',
        'additional_evidence_paths': ['agents/archive_context/ARCHIVE_CONTEXT_AUDIT.md', 'agents/archive_context/source_ledger.json'],
        'basis_and_limits': 'Complete Montecchi2019 PDF recovered. Her museum assessment retains Hand6 for86/120/123;95 remains unattributed. Published diary transcription allows multiple deposits/dispersal. Room7 above-threshold and Room9 below-threshold statements remain separate; no individual-tablet assignment to those points. No A-DU/Bastione anchor or HT120 conversion equation recovered in selected sections. Full Militello2011 remains unread.',
        'strongest_rival': 'Common fall/storage, several original locations, recurring administrative cycles, allocations and collections remain compatible with these context observations.',
        'evidence_needed_to_reopen_or_advance': 'Tablet-specific original context, physical attachment, explicit chronological/stock relationship, or other evidence that constrains an action independently.',
        'evidence_access_level': 'Full monograph plus its published primary-diary transcriptions; selected original1977 OCR; no independent original-manuscript prose autopsy.',
        'dependencies': ['ARC34-S01', 'ARC34-S02', 'ARC34-S04', 'LA-033-004'],
    },
    {
        'id': 'LA-034-005',
        'claim': 'PHWa32 organic contact and PHWa52 same-seal links do not independently identify written-document attachment, direction or participant role in the inspected source packet.',
        'disposition': 'bounded_mechanism_test_retains_rivals_and_reading_branches',
        'witnesses': ['PHWa32/HM1491', 'PH12b', 'PHWa52/HM689', 'CMS II.5 no.300'],
        'evidence_path': 'agents/role_anchors/CANDIDATE_OBSERVATIONS.json',
        'additional_evidence_paths': ['agents/role_anchors/ROLE_ANCHOR_AUDIT.md', 'agents/role_anchors/SOURCE_LEDGER.json'],
        'basis_and_limits': 'Notti–Greco2023 p507 gives tentative papyrus-like contact and pending specialists; PH12b work-surface interpretation is a concrete competing mechanism, not a demonstration for Wa32. SigLA RA and published RI readings remain unadjudicated. GORILA II locator is printed90, selector150. Hallager1995 reports Wa52 seal on two box sealings while qualifying AB131a/WINE and room assignment. Linked boxes not individually identified; no scientific clay origin recovered.',
        'strongest_rival': 'Document/goods attachment, manufacture/resting contact, retained or transferred tags, FROM/TO and nondirectional place/category association remain live; same device need not mean one person.',
        'evidence_needed_to_reopen_or_advance': 'Object-specific attachment topology and completed material identification; accessible RI/RA apparatus; exact related objects and externally oriented transaction/participant link.',
        'evidence_access_level': 'Original2023 and1995 pages and2017 study inspected, direct database markup retained;1994 full arguments unaccessed.',
        'dependencies': ['RA34-S01', 'RA34-S02', 'RA34-S03', 'RA34-S04', 'RA34-S05', 'LA-H011', 'LA-H015'],
    },
    {
        'id': 'LA-034-006',
        'claim': 'Sparse existing Anetaki index entries and differently defined corpus totals cannot support lexical-absence or numerical coverage claims.',
        'disposition': 'bounded_coverage_and_source_gate_recorded',
        'witnesses': ['KNZg57a', 'KNZg57b', 'KNZg58', 'RILA-S1 metadata'],
        'evidence_path': 'results/coverage_results.json',
        'additional_evidence_paths': ['sources/coverage_observations.json', 'sources/root_source_ledger.json', 'code/coverage_audit.py'],
        'basis_and_limits': 'KNZg57a has17 nonblank indexed slots;57b has0 against10 raw slots;58 has one empty slot. These are existing entries, not newly discovered objects. The known ring/handle overview supplies no full critical sequence for the proposed new comparison. CNR2025 counts107 added documents/427signs and1534 inscriptions;1721 index records are a different unit. Full RILA-S1 and a complete new Anetaki edition not recovered.',
        'strongest_rival': 'An absent normalized token can reflect missing transcription/coverage rather than absence on the ancient object. Publication availability beyond the inspected routes remains open.',
        'evidence_needed_to_reopen_or_advance': 'A complete source-checked edition plus explicit object/face/record crosswalk and an independently comparable lexical or role context.',
        'evidence_access_level': 'Frozen index inventory, full overview, institutional announcement/metadata only for supplement.',
        'dependencies': ['ROOT34-S01', 'ROOT34-S02', 'ROOT34-S03', 'LA-H035'],
    },
]
old_claims = read('history/iteration33_claims.json')
claims = {**old_claims, 'authority': 'Cumulative research claims through iteration34; source grades, strongest rivals and conditional dispositions preserved. No decipherment claimed.',
          'claims': old_claims['claims'] + [{**common, **c} for c in additions]}
old_experiments = read('history/iteration33_experiments.json')
experiments = old_experiments + [
    {
        'id': 'R34-COMMODITY-CONTEXT', 'iteration': 34, 'status': 'completed',
        'title': 'Exact adjacent graphic categories, source-graded family contrast and physical-block partition',
        'input': ['data/discovery_snapshot.json', 'data/critical_commodity_contexts.json'],
        'code': 'code/commodity_context_audit.py',
        'outputs': ['results/commodity_context_rows.json', 'results/commodity_context_omissions.json', 'results/commodity_context_results.json', 'results/graphic_family_results.json', 'results/source_scope_results.json'],
        'method': 'Exhaustive bounded HT tablet adjacency census; literal and newline-only tiers, three index-flag branches, exact-form conflicts; separate source-family set-intersection and source-mapped block tests.',
        'finding': '57 literal rows/41 labels/4 conflicts; DA-ME fixed-form association fails; source-graded KI-RE-TA-NA family association fails; cohort3+2 versus5. No role result.',
        'novelty': 'New project calculation plus primary HT120 and108 checks; known cohort not rediscovered; KI follow-up selected after census.',
        'limitations': 'Heuristic incomplete token eligibility; no quantity values, probabilities, semantic subtype, historical identity or action. Raw alias and source-scope uncertainties retained.',
    },
    {
        'id': 'R34-ARCHIVE-ROLE-GATE', 'iteration': 34, 'status': 'completed',
        'title': 'Full monograph and published diary search for independently oriented account links',
        'input': ['agents/archive_context/source_ledger.json', 'agents/archive_context/observations.json'],
        'outputs': ['agents/archive_context/ARCHIVE_CONTEXT_AUDIT.md'],
        'method': 'Targeted reading of context, hand, commodity, classification and diary sections; exact source-version and access distinctions.',
        'finding': 'Full2019 source access obtained; Hand6 comparison retained; no named86/95 subpacket, chronological/stock equation or independent role anchor recovered.',
        'novelty': 'Completes a source gate explicitly left open in33; new access is not a new ancient attestation.',
        'limitations': 'Published diary transcriptions, not a complete original-notebook examination; full Militello2011 still unavailable; bounded negative.',
    },
    {
        'id': 'R34-MATERIAL-ROLE-GATE', 'iteration': 34, 'status': 'completed',
        'title': 'PHWa32 contact/attachment and PHWa52 cross-media sealing test',
        'input': ['agents/role_anchors/SOURCE_LEDGER.json'],
        'outputs': ['agents/role_anchors/CANDIDATE_OBSERVATIONS.json', 'agents/role_anchors/ROLE_ANCHOR_AUDIT.md'],
        'method': 'Original source/plate inspection with explicit material, attachment, sign, place, device and direction levels; retain rival mechanisms.',
        'finding': 'PH12b supplies competing work-surface contact mechanism; PHWa32 tentative material and RA/RI branches remain; Wa52 device link does not orient a transaction.',
        'novelty': 'Source-specific mechanics and version control; no repeat of prior seal/count tests.',
        'limitations': 'No object autopsy, completed PHWa32 material/provenance test, exact linked box IDs, or1994 full arguments; null role fields.',
    },
    {
        'id': 'R34-COVERAGE-GATE', 'iteration': 34, 'status': 'completed',
        'title': 'Anetaki sparse-entry and RILA-S1 access/denominator check',
        'input': ['data/discovery_snapshot.json', 'sources/coverage_observations.json'],
        'code': 'code/coverage_audit.py',
        'outputs': ['results/coverage_results.json'],
        'method': 'Exact named-entry token inventory compared with accessible original overview and institutional publication/access metadata.',
        'finding': 'Known sparse entries cannot support lexical absence; no complete critical addition or comparable corpus denominator recovered.',
        'novelty': 'Source/coverage extension; Anetaki material and cloth adjunct are inherited prior work.',
        'limitations': 'Not a full corpus update, latest-world census, new-object discovery or full supplement reading.',
    },
]
for entry in experiments[len(old_experiments):]:
    entry['archive'] = common['campaign_archive']
    entry['report'] = 'REPORT.md'
old_sources = read('history/iteration33_sources.json')
new_sources = []
for path, scope in [
    ('agents/archive_context/source_ledger.json', 'agents/archive_context'),
    ('agents/role_anchors/SOURCE_LEDGER.json', 'agents/role_anchors'),
    ('sources/root_source_ledger.json', 'sources'),
]:
    ledger = read(path)
    records = ledger['sources'] if isinstance(ledger, dict) else ledger
    for record in records:
        new_sources.append({**record,
            'iteration': 34, 'checkpoint_archive': common['campaign_archive'],
            'portable_provenance': path,
            'path_scope': f'Original acquisition paths refer to investigator workspace under {scope}; new full external publications/images not redistributed.',
            'independent_new_ancient_objects': 0,
        })
sources = old_sources + new_sources
assert claims['claims'][:len(old_claims['claims'])] == old_claims['claims']
assert experiments[:len(old_experiments)] == old_experiments
assert sources[:len(old_sources)] == old_sources
for name, records in [('claims', claims['claims']), ('experiments', experiments), ('sources', sources)]:
    ids = [r['id'] for r in records]
    assert len(ids) == len(set(ids)), f'Duplicate {name} IDs'
(ROOT / 'registry').mkdir(exist_ok=True)
for name, value in [('claims', claims), ('experiments', experiments), ('sources', sources)]:
    (ROOT / 'registry' / f'{name}.json').write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'claims': len(claims['claims']), 'experiments': len(experiments), 'sources': len(sources),
                  'preserved_claims': len(old_claims['claims']), 'new_claims': len(additions), 'new_sources': len(new_sources)}))
