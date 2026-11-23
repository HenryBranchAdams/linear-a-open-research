"""Boundary/identity audits on explicitly selected Linear A excerpts.

No network dependencies. No probability or decipherment score is produced.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from pathlib import Path
import json
from typing import Any

HERE = Path(__file__).resolve().parent
VALID_STATUSES = {'P','D','R','G'}


def labels(record: dict[str, Any], *, require_preserved: bool = True) -> tuple[str, ...]:
    """Return labels; never promote a doubtful/restored reading into preserved data."""
    signs = record['signs']
    if not signs:
        raise ValueError('Empty sign sequence is not analyzable.')
    for sign in signs:
        if sign.get('status') not in VALID_STATUSES:
            raise ValueError(f"Invalid status: {sign.get('status')!r}")
        if require_preserved and sign['status'] != 'P':
            raise ValueError('Sequence contains non-preserved material.')
        if not isinstance(sign.get('sign'), str):
            raise ValueError('A gap has no exact sign label.')
    return tuple(s['sign'] for s in signs)


def fragment_match(observed: dict[str, Any], candidate: tuple[str, ...]) -> dict[str, Any] | None:
    """Return an exact alignment respecting surviving boundaries.

    Unknown boundaries may admit missing material; they do not prove it existed.
    This audit requires every observed sign used in the match to be preserved.
    """
    obs = labels(observed)
    if len(candidate) < len(obs):
        return None
    hits = []
    for start in range(len(candidate)-len(obs)+1):
        end = start + len(obs)
        if candidate[start:end] != obs:
            continue
        if observed['left_complete'] and start != 0:
            continue
        if observed['right_complete'] and end != len(candidate):
            continue
        hits.append({'start': start, 'end': end,
                     'conjectural_prefix': list(candidate[:start]),
                     'conjectural_suffix': list(candidate[end:]),
                     'surviving_signs': list(obs)})
    return {'candidate': list(candidate), 'alignments': hits} if hits else None


def exact_embedded_base(fragment: dict[str, Any], base: tuple[str, ...]) -> list[dict[str, Any]]:
    """Match only preserved subspans, allowing doubtful signs elsewhere in the fragment."""
    out = []
    signs = fragment['signs']
    for start in range(len(signs)-len(base)+1):
        span = signs[start:start+len(base)]
        if any(s['status'] != 'P' for s in span):
            continue
        if tuple(s['sign'] for s in span) != base:
            continue
        end = start + len(base)
        out.append({'start': start, 'end': end, 'base': list(base),
                    'following_visible_signs': [dict(s) for s in signs[end:]],
                    'final_word_boundary_observed': fragment['right_complete'],
                    'established_suffix': False})
    return out


def survives(model: dict[str, Any], constraints: dict[str, Any]) -> bool:
    """A finite countermodel check; not a statistical model of an ancient language."""
    for key,value in constraints.items():
        if key == 'independent_x_role':
            if value not in model['compatible_x_roles']:
                return False
        elif model.get(key) != value:
            return False
    return True


def run(data: dict[str, Any]) -> dict[str, Any]:
    for record in data['lexical_occurrences'] + data['fragments']:
        if record['source'] not in data['sources']:
            raise ValueError(f"Missing provenance for {record['id']}")
    lexical = defaultdict(list)
    excluded = []
    for record in data['lexical_occurrences']:
        try:
            word = labels(record)
        except ValueError as exc:
            excluded.append({'id': record['id'], 'reason': str(exc)})
            continue
        if not (record['left_complete'] and record['right_complete']):
            excluded.append({'id': record['id'], 'reason': 'Word boundary not established.'})
            continue
        lexical[word].append({'object': record['object'], 'locus': record['locus'], 'source': record['source']})
    io = next(r for r in data['fragments'] if r['object']=='IO Za 16')
    ap = next(r for r in data['fragments'] if r['object']=='AP Za 2')
    completions=[]
    for word, occurrences in sorted(lexical.items()):
        hit = fragment_match(io,word)
        if hit:
            completions.append({**hit,'attested_elsewhere': occurrences})
    candidate_checks=[]
    for hypothesis in data['countermodels']:
        word = labels(hypothesis)
        original = fragment_match(io,word)
        counterfactual = fragment_match({**io,'left_complete':True},word)
        candidate_checks.append({'id':hypothesis['id'], 'transcription_compatible':original is not None,
                                  'requires_lost_prefix':original['alignments'][0]['conjectural_prefix'] if original else None,
                                  'would_survive_observed_left_word_boundary':counterfactual is not None,
                                  'physical_feasibility_measured':False,
                                  'priority_verified':False})
    base=labels({'signs': data['linear_b_comparison']['linear_a']})
    b=labels({'signs': data['linear_b_comparison']['linear_b']})
    if len(base)!=len(b):
        raise ValueError('This particular parallel requires equal-length groups.')
    mismatches=[{'position_1_based':i+1,'linear_a':a,'linear_b':bb}
                for i,(a,bb) in enumerate(zip(base,b)) if a!=bb]
    grants=data['assumed_observations']
    retained=[m['id'] for m in data['role_models'] if survives(m,grants)]
    semantic_sensitivity={}
    for condition,extra in data['conditional_new_evidence'].items():
        semantic_sensitivity[condition]=[m['id'] for m in data['role_models'] if survives(m,{**grants,**extra})]
    return {
      'scope': {'curated_account_occurrences':len(data['lexical_occurrences']),
                'strictly_preserved_occurrences':sum(map(len,lexical.values())),
                'unique_complete_preserved_groups':len(lexical),
                'fragments_examined':len(data['fragments']),
                'excluded_occurrences':excluded,
                'not_a_corpus_frequency_estimate':True},
      'IO16_cross_register_completions':completions,
      'IO16_boundary_sensitivity':candidate_checks,
      'AP2_exact_base_match':exact_embedded_base(ap,base),
      'Linear_B_parallel_label_differences':mismatches,
      'semantic_countermodels':{
          'evidence_status':data['assumed_observations_status'],
          'surviving_models_under_grants':retained,
          'additional_evidence_sensitivity':semantic_sensitivity,
          'warning':'Counts describe four deliberately constructed candidates, not probabilities or an exhaustive inventory of meanings.'},
      'verdict':{'new_testable_restoration_counterhypothesis':True,
                 'restoration_established':False,'new_English_sentence_deciphered':False,
                 'publication_priority_established':False}
    }


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,default=HERE/'evidence.json')
    parser.add_argument('--out',type=Path,default=HERE/'results.json')
    args=parser.parse_args()
    try:
        data=json.loads(args.data.read_text(encoding='utf-8'))
        result=run(data)
        args.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    except (OSError,ValueError,KeyError,TypeError) as exc:
        parser.exit(2,f'Analysis failed: {exc}\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
