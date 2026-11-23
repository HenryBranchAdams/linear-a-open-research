#!/usr/bin/env python3
"""Source-sensitive ritual comparison. Python 3.10+, standard library, offline.

This code tests supplied readings and model consequences. It does not decipher
Linear A, establish palaeographic readings, or make statistical significance claims.
"""
from __future__ import annotations
from collections import Counter
from itertools import product
from pathlib import Path
from typing import Any, Sequence
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SHA = '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
U, I, S = 'U-NA-KA-NA-SI', 'I-PI-NA-MA', 'SI-RU-TE'
DAMAGE, DIVIDER = '\U0001076b', '𐄁'


def write_json(name: str, value: Any) -> None:
    path = ROOT / 'results' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def load_corpus() -> dict[str, Any]:
    raw = (ROOT / 'data/discovery_snapshot.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED_SHA:
        raise ValueError('The frozen corpus checksum changed; stop instead of silently proceeding.')
    return json.loads(raw)


def lexical_view(corpus: dict[str, Any], qualified: bool = False,
                 first_sign: str = 'OLIV', oil_reading: str = 'OLE',
                 aja_separate: bool = False) -> dict[str, list[dict[str, Any]]]:
    """Retain original token indices. A newline is not a newly proved word boundary.

    Only the named SYZa2 joins are split; no damaged sequence is completed or
    concatenated. Raw index numeric token 1 is not a lexical item in either view.
    Numeric interpretation is separately audited and never silently discarded.
    """
    records: dict[str, list[dict[str, Any]]] = {}
    for rid, rec in corpus.items():
        ts, raw = rec.get('transliteratedWords') or [], rec.get('words') or []
        if ts and len(ts) != len(raw):
            raise ValueError(f'{rid}: nonparallel raw and transliterated arrays')
        entries: list[dict[str, Any]] = []
        for pos, token in enumerate(ts):
            if not token.strip() or token == DIVIDER or re.fullmatch(r'[0-9]+', token):
                continue
            parts = [token]
            if qualified and rid == 'SYZa2' and pos == 2:
                parts = ['JA-SU-MA-TU', 'OLIV'] if first_sign == 'OLIV' else ['JA-SU-MA-TU-RE']
            if qualified and rid == 'SYZa2' and pos == 5:
                parts = [U, oil_reading]
            for part in parts:
                source_flags = []
                if rid == 'PKZa27' and token == U:
                    source_flags.append('inherited_PKZa27_restored_full_word')
                if qualified and rid == 'SYZa4' and pos == 2:
                    source_flags.append('ZA_underdotted_in_Thomas2020')
                if qualified and rid == 'KOZa1' and pos == 4:
                    source_flags.append('group_underdotted_in_Steele2024')
                entries.append({'record': rid, 'token': part, 'raw_index': pos,
                                'raw_token': token, 'raw_signs': raw[pos],
                                'raw_damage': DAMAGE in raw[pos],
                                'source_flags': source_flags,
                                'segment': 'AJA_separate' if (qualified and aja_separate and rid == 'SYZa2' and pos == 7) else 'serialized',
                                'boundary_status': 'named_source_overlay' if part != token else 'index_token'})
        records[rid] = entries
    return records


def locally_eligible(entry: dict[str, Any]) -> bool:
    return not entry['raw_damage'] and not entry['source_flags']


def occurrences(records: dict[str, list[dict[str, Any]]], target: Sequence[str],
                strict: bool = False) -> list[dict[str, Any]]:
    out = []
    n = len(target)
    for rid, entries in records.items():
        for pos in range(len(entries) - n + 1):
            cells = entries[pos:pos+n]
            if [e['token'] for e in cells] != list(target):
                continue
            if len({e['segment'] for e in cells}) != 1:
                continue
            if strict and not all(locally_eligible(e) for e in cells):
                continue
            left = entries[pos-1] if pos else None
            right = entries[pos+n] if pos+n < len(entries) else None
            if left and left['segment'] != cells[0]['segment']:
                left = None
            if right and right['segment'] != cells[-1]['segment']:
                right = None
            out.append({'record': rid, 'lexical_start': pos,
                        'target': list(target), 'raw_indices': [e['raw_index'] for e in cells],
                        'raw_damage': any(e['raw_damage'] for e in cells),
                        'source_flags': sorted({f for e in cells for f in e['source_flags']}),
                        'left': left['token'] if left else None,
                        'right': right['token'] if right else None,
                        'flanks_eligible': bool(left and right and locally_eligible(left) and locally_eligible(right))})
    return out


def two_flank_pairs(records: dict[str, list[dict[str, Any]]], oil: str = 'OLE') -> list[dict[str, Any]]:
    """Exact observed lexical flanks; unknown or missing flanks never match."""
    out = []
    oil_hits = occurrences(records, [oil], strict=True)
    for target in ([I], [S], [I, S]):
        for oh in oil_hits:
            for th in occurrences(records, target, strict=True):
                if oh['record'] == th['record']:
                    continue
                if oh['flanks_eligible'] and th['flanks_eligible'] and oh['left'] == th['left'] and oh['right'] == th['right']:
                    out.append({'oil': oh, 'syllabic': th})
    return out


def enumerate_alignments(a: Sequence[str], b: Sequence[str]) -> list[list[tuple[str | None, str | None]]]:
    """All monotone global alignments; gap-gap columns disallowed. Tiny inputs only."""
    if len(a) + len(b) > 10:
        raise ValueError('Exhaustive aligner is bounded to tiny diagnostic sequences.')
    if not a and not b:
        return [[]]
    paths = []
    if a and b:
        paths += [[(a[0], b[0])] + rest for rest in enumerate_alignments(a[1:], b[1:])]
    if a:
        paths += [[(a[0], None)] + rest for rest in enumerate_alignments(a[1:], b)]
    if b:
        paths += [[(None, b[0])] + rest for rest in enumerate_alignments(a, b[1:])]
    return paths


def alignment_cost(path: Sequence[tuple[str | None, str | None]],
                   substitution: int = 1, deletion: int = 1, insertion: int = 1) -> int:
    if min(substitution, deletion, insertion) <= 0:
        raise ValueError('Edit costs must be positive.')
    return sum(insertion if x is None else deletion if y is None else 0 if x == y else substitution
               for x, y in path)


def alignment_result(a: Sequence[str], b: Sequence[str], costs: tuple[int, int, int] = (1,1,1)) -> dict[str, Any]:
    all_paths = enumerate_alignments(a, b)
    scored = [(alignment_cost(p, *costs), p) for p in all_paths]
    best = min(c for c, _ in scored)
    opt = [p for c,p in scored if c == best]
    mappings = sorted({x if x is not None else '<gap>' for path in opt for x,y in path if y == 'OLE'})
    return {'a': list(a), 'b': list(b), 'costs': dict(zip(['substitution','deletion','insertion'],costs)),
            'all_alignment_count': len(all_paths), 'minimum_cost': best,
            'optimal_alignment_count': len(opt), 'ole_partner_set': mappings,
            'optimal_alignments': opt}


def run() -> dict[str, Any]:
    corpus = load_corpus()
    raw = lexical_view(corpus)
    corrected = lexical_view(corpus, qualified=True)
    separate = lexical_view(corpus, qualified=True, aja_separate=True)
    missing = [rid for rid,r in corpus.items() if not r.get('transliteratedWords')]
    numeric_raw = [{'raw_index':i, 'value':t, 'raw_signs':corpus['SYZa2']['words'][i]}
                   for i,t in enumerate(corpus['SYZa2']['transliteratedWords']) if re.fullmatch(r'[0-9]+',t)]
    qualified_numbers = [x for x in numeric_raw if x['raw_index'] != 3]
    substring_not_exact = []
    content_components = []
    for rid,r in corpus.items():
        for i,t in enumerate(r.get('transliteratedWords') or []):
            if U in t and t != U:
                substring_not_exact.append({'record':rid,'raw_index':i,'token':t,'raw':r['words'][i]})
            # Deliberately narrow: exact content aliases or hyphen-delimited aliases,
            # not every ligature/variant/metrological compound in the whole index.
            if any(x in {'OLE','OLIV'} for x in t.split('-')) and r.get('support') == 'Stone vessel':
                content_components.append({'record':rid,'raw_index':i,'token':t})
    census = {'input_sha256':EXPECTED_SHA, 'records':len(corpus), 'stone_vessel_records':sum(r.get('support')=='Stone vessel' for r in corpus.values()),
              'unscannable_missing_transliteration':missing,
              'raw_exact_U':occurrences(raw,[U]), 'raw_marker_filtered_source_corrected_U':occurrences(raw,[U],True),
              'source_split_U':occurrences(corrected,[U]), 'source_split_marker_filtered_U':occurrences(corrected,[U],True),
              'substring_but_not_exact_U':substring_not_exact,
              'raw_exact_I_S':occurrences(raw,[I,S]), 'qualified_marker_filtered_I_S':occurrences(corrected,[I,S],True),
              'raw_exact_U_I_S':occurrences(raw,[U,I,S]), 'qualified_marker_filtered_U_I_S':occurrences(corrected,[U,I,S],True),
              'stone_vessel_OLE_OLIV_alias_hits':content_components,
              'SYZa2_numeric_raw':numeric_raw,'SYZa2_numeric_source_informed':qualified_numbers,
              'numeric_disposition':'Mismatch quarantined in the source-informed view; original corpus untouched. Original edition plate not audited.',
              'warning':'Local no-detected-flag filter is not an epigraphic certification. No damaged-token joins or restorations are introduced.'}
    write_json('corpus_census.json',census)
    flanks = {'definition':'Different records, same immediate observed nonempty left and right lexical flanks, target and flanks without detected raw/source flags. No matching of unknown boundaries.',
              'serialized_OLE_contexts':occurrences(corrected,['OLE']),
              'separate_AJA_OLE_contexts':occurrences(separate,['OLE']),
              'syllabic_candidate_contexts':{'+'.join(target):occurrences(corrected,target) for target in ([I],[S],[I,S])},
              'serialized_certificates':two_flank_pairs(corrected),
              'separate_AJA_certificates':two_flank_pairs(separate),
              'scope':'Named I, S and I+S targets in this frozen index with only explicitly listed overlays. No claim of all possible Linear A substitutions.'}
    write_json('two_flank_diagnostic.json',flanks)
    alignments = {'warning':'Unit costs and monotonicity are diagnostic assumptions, not a linguistic probability model. Alignments do not prove synonymy.',
                  'serialized':alignment_result([I,S],['OLE','A-JA']),
                  'spatial_local':alignment_result([I,S],['OLE']),
                  'positive_cost_grid_local':[alignment_result([I,S],['OLE'],c) for c in product((1,2,3), repeat=3)]}
    write_json('alignment_sensitivity.json',alignments)
    branches=[]
    for first,oil,sep in product(('OLIV','RE'),('OLE','*302'),(False,True)):
        view=lexical_view(corpus,True,first,oil,sep)
        observed=[e['token'] for e in view['SYZa2']]
        pos=observed.index(U)
        local=observed[pos:pos+2]
        serialized=observed[pos:]
        predicted=[U,oil,S]
        branches.append({'first_sign_branch':first,'second_sign_branch':oil,
                         'AJA_branch':'separate_physical_segment' if sep else 'published_serialization',
                         'source_informed_SYZa2':observed,'local_post_U':local,
                         'tested_continuation':local if sep else serialized,
                         'single_I_substitution_with_rest_unchanged_prediction':predicted,
                         'strict_prediction_matches':predicted==(local if sep else serialized),
                         'two_flank_certificate_count':len(two_flank_pairs(view,oil)),
                         'content_anchor': 'oil under conventional logographic reading' if oil=='OLE' else 'not semantically assigned',
                         'scope_note':'These are sensitivity branches, not eight inscriptions or equally likely readings.'})
    rivals=[
      {'id':'M1','model':'Replace I by OLE; keep S and everything else in the post-U sequence','predicts_local':[U,'OLE',S],'observed_local':[U,'OLE'],'status':'fails the stipulated no-other-change comparison; does not refute I=oil with other changes'},
      {'id':'M2','model':'Replace I by OLE and omit S','predicts_local':[U,'OLE'],'status':'not distinguished by local ordering; omission is an added assumption; no lexical identity established'},
      {'id':'M3','model':'Replace S by OLE and omit I','predicts_local':[U,'OLE'],'status':'not distinguished by local ordering; omission is an added assumption; no lexical identity established'},
      {'id':'M4','model':'Replace the entire I S phrase by OLE','predicts_local':[U,'OLE'],'status':'not distinguished by local ordering; the phrase-equivalence assumption is unproved'},
      {'id':'M5','model':'Post-U logogram without a recoverable lexical equation to I or S','predicts_local':[U,'OLE'],'status':'not distinguished by local ordering; not a full grammatical account'}]
    models={'branches':branches,'rival_models':rivals,
            'role_discrimination':'No tested observation independently selects offering, possession/affiliation, invocation or object dedication. Their compatibility is not an equal-likelihood claim or a complete grammar.',
            'negative_control_SYZa4':{'tokens':[e['token'] for e in corrected['SYZa4']],
              'complete_inscription_control':'Inherited from iteration29 and Olivier2013; complete does not mean every sign is read with certainty.',
              'underdotted_group_qualified':True}}
    write_json('model_comparison.json',models)
    summary={'iteration':32,'input_records':len(corpus),'input_sha256':EXPECTED_SHA,
             'raw_exact_U_count':len(census['raw_exact_U']),
             'source_split_U_count':len(census['source_split_U']),
             'source_split_marker_filtered_U_records':[h['record'] for h in census['source_split_marker_filtered_U']],
             'raw_exact_I_S_count':len(census['raw_exact_I_S']),
             'qualified_I_S_records':[h['record'] for h in census['qualified_marker_filtered_I_S']],
             'qualified_U_I_S_records':[h['record'] for h in census['qualified_marker_filtered_U_I_S']],
             'stone_vessel_content_alias_records':sorted({h['record'] for h in content_components}),
             'SYZa2_raw_integer_count':len(numeric_raw),'SYZa2_source_informed_integer_count':len(qualified_numbers),
             'two_flank_serialized_count':len(flanks['serialized_certificates']),
             'two_flank_local_count':len(flanks['separate_AJA_certificates']),
             'alignment_serialized':{k:alignments['serialized'][k] for k in ['all_alignment_count','minimum_cost','optimal_alignment_count','ole_partner_set']},
             'alignment_local':{k:alignments['spatial_local'][k] for k in ['all_alignment_count','minimum_cost','optimal_alignment_count','ole_partner_set']},
             'cost_grid_cases':len(alignments['positive_cost_grid_local']),
             'cost_grid_unique_I_mappings':sum(x['ole_partner_set']==[I] for x in alignments['positive_cost_grid_local']),
             'source_sensitivity_branches':len(branches),
             'strict_substitution_prediction_matches':sum(x['strict_prediction_matches'] for x in branches),
             'mission':'No independently supported action-and-participant-role construction established.',
             'novelty':'New-to-project source mismatch/uncertainty overlays and explicit minimal-context/alignment tests. Core oil comparison and complete SYZa4 control are prior scholarship/work.'}
    write_json('summary.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    return summary

if __name__ == '__main__':
    run()
