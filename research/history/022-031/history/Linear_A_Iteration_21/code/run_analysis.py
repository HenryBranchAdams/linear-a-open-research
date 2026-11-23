#!/usr/bin/env python3
"""Discovery scan with exact rational arithmetic and explicit source limits.

Corpus tokens are editorial, and their word divisions are NOT verified syntax.
No translatedWords field is used. Damage is retained from parallel raw words.
Repeated-label matches are lexical repetitions, not proven common referents.
"""
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BREAKS = {'\\n', '\n', '𐄁', '—'}
MISSING = {'\\U0001076b', '𐝫'}
TERMS = {'KI-RA', 'KI-RO'}

def quantity_token(token):
    """Only exact positive integer/fraction editorial values; ambiguity -> None."""
    token = unicodedata.normalize('NFKC', token).replace('⁄', '/')
    if re.fullmatch(r'\d+', token):
        return Fraction(int(token))
    if re.fullmatch(r'\d+/\d+', token):
        return Fraction(token)
    return None

def label_token(token, lexical_only=False):
    if token in BREAKS or token in MISSING or quantity_token(token) is not None:
        return False
    if lexical_only:
        return bool(re.fullmatch(r'[A-Z]+(?:[₂₃₄]|\d)?(?:-(?:[A-Z]+[₂₃₄]?|\*\d+[A-Za-z]?))+', token))
    return bool(re.fullmatch(r'[A-Z*][A-Z0-9₂₃₄*+?\[\]()-]*', token))

def rows_for(doc_id, document):
    t = document.get('transliteratedWords', [])
    raw = document.get('words', [])
    aligned = len(t) == len(raw)
    rows = []
    for i, label in enumerate(t):
        if not label_token(label):
            continue
        j = i + 1
        # Editorial parsedInscription often splits a physical word across lines.
        while j < len(t) and t[j] in {'\\n', '\n', '𐄁'}:
            j += 1
        start = j
        values = []
        while j < len(t) and quantity_token(t[j]) is not None:
            values.append(quantity_token(t[j])); j += 1
        if not values:
            continue
        flags = []
        # A mark immediately after a quantity can qualify it; never silently add.
        if j < len(t):
            tail=t[j]
            if (tail.startswith('[[') or tail in {'?', '.3'} or '≈' in tail
                    or '\\U0001076b' in tail or '𐝫' in tail
                    or any(0x10740 <= ord(ch) <= 0x10767 for ch in tail)):
                flags.append('following_quantity_uncertainty:' + tail)
        if any(v.denominator not in {1, 2} for v in values):
            flags.append('fraction_value_model_required')
        if aligned:
            span_end=j+1 if any(z.startswith('following_quantity_uncertainty:') for z in flags) else j
            source_tokens = raw[i:span_end]
            if any('\\U0001076b' in z or '𐝫' in z or '[' in z or ']' in z for z in source_tokens):
                flags.append('damage_or_editorial_brackets_in_raw_span')
        else:
            source_tokens = []
            flags.append('raw_alignment_unavailable')
        if any(z in MISSING for z in t[max(0, i-1):i]):
            flags.append('preceding_damage_token')
        rows.append({'document':doc_id, 'label':label, 'quantity':str(sum(values)),
                     'token_index':i, 'quantity_tokens':t[start:j],
                     'raw_span':source_tokens, 'flags':flags,
                     'lexical_label':label_token(label, True),
                     'complete_editorial_quantity':not any(z.startswith('following_quantity_uncertainty:') for z in flags)})
    return rows

def ordered_matches(rows, lexical_only=False):
    pairs, matches = [], []
    for ai, a in enumerate(rows):
        if lexical_only and not a['lexical_label']:
            continue
        for bi in range(ai+1, len(rows)):
            b = rows[bi]
            if a['label'] != b['label']:
                continue
            av, bv = Fraction(a['quantity']), Fraction(b['quantity'])
            pair = {'document':a['document'], 'label':a['label'],
                    'A':str(av), 'B':str(bv), 'first_index':a['token_index'],
                    'second_index':b['token_index'], 'pair_flags':sorted(set(a['flags']+b['flags'])),
                    'complete_editorial_quantities':a['complete_editorial_quantity'] and b['complete_editorial_quantity']}
            pairs.append(pair)
            if av <= bv:
                continue
            # Exhaustive later quantified labels; no selective arithmetic search.
            for ci in range(bi+1, len(rows)):
                c=rows[ci]
                if av == bv + Fraction(c['quantity']):
                    matches.append(dict(pair, TERM=c['label'], C=c['quantity'],
                        third_index=c['token_index'], later_row_distance=ci-bi,
                        adjacent_quantified_row=(ci==bi+1),
                        complete_editorial_quantities=pair['complete_editorial_quantities'] and c['complete_editorial_quantity'],
                        flags=sorted(set(pair['pair_flags']+c['flags']))))
    return pairs, matches

def main():
    corpus_path=ROOT/'data/discovery_snapshot.json'
    corpus=json.loads(corpus_path.read_text())
    by_doc={k: rows_for(k,v) for k,v in corpus.items()}
    tablet_ids={k for k,v in corpus.items() if v.get('support')=='Tablet'}
    lexical_pairs=[]; lexical_hits=[]; all_pairs=[]; all_hits=[]
    for k in sorted(tablet_ids):
        p,h=ordered_matches(by_doc[k],True); lexical_pairs.extend(p);lexical_hits.extend(h)
        p,h=ordered_matches(by_doc[k]); all_pairs.extend(p);all_hits.extend(h)
    term_occurrences=[]
    for k,v in corpus.items():
        t=v.get('transliteratedWords',[])
        for i,z in enumerate(t):
            if z in TERMS:
                term_occurrences.append({'document':k,'term':z,'token_index':i,
                                         'tokens':t,'support':v.get('support'),
                                         'source_status':'derived discovery index; edition audit needed'})
    constraints={
       'HT103_reading_sensitivity':[
           {'A':str(Fraction(n)+Fraction(1,2)), 'B':'1','C':'11/2',
            'A_equals_B_plus_C':Fraction(n)+Fraction(1,2)==Fraction(13,2)}
           for n in [6,8,16,18,26,28,36,38]
       ],
       'HT103_flat_sum':'27', 'HT103_fig_heading':'40',
       'HT103_double_relation':{'double_of_13_over_2':'13','equals_star188':True,
                                'status':'conditional on no lost numeral before surviving 6J'},
       'HT104':{'entries':['91/2','41/2','29'],'sum':str(Fraction(91,2)+Fraction(41,2)+29),
                'KU-RO':'95','balances':Fraction(91,2)+Fraction(41,2)+29==95,
                'reading_status':'conditional on conventional damaged second J reading',
                'TI_segmentation':'both syllabic suffix and independent ideogram allowed by edition'},
       'HT34':{'erasure_excluded':'100=70+30','erasure_included':'100!=70+37',
               'status':'editorial erasure policy matters'},
       'KIRO_unit_lists':[
           {'document':d,'entries':n,'unit_sum':str(sum([Fraction(1)]*n)),'KU-RO':str(n)}
           for d,n in [('HT88',6),('HT94b',5),('HT117a',10)]
       ],
       'HT103_flat_list_sensitivity':[
           {'A':str(Fraction(n)+Fraction(1,2)), 'entry_sum':str(Fraction(n)+Fraction(1,2)+Fraction(41,2)),
            'equals_FIG40':Fraction(n)+Fraction(1,2)+Fraction(41,2)==40}
           for n in [6,8,18]
       ],
       'HT123_same_X_subtotal':{'formula':'5/2 + 2X','assumptions':['first KI-RO 1+X','second KI-RO X','JE=3/4','0<X<1'],
             'range':'5/2 < sum < 9/2','X_required_for_total6':'7/4','X_required_for_total7':'9/4',
             'verdict':'same-X ordinary subtotal branch excluded; damaged second amount permits different branches'}}
    result={
      'iteration':21,'corpus_sha256':hashlib.sha256(corpus_path.read_bytes()).hexdigest(),
      'verdict':'Iteration 20 remainder claim downgraded: HT103 numeral and scope permit alternatives; no independently established action or participant roles.',
      'source_adjudication':json.loads((ROOT/'data/claims.json').read_text()),
      'scope':{'records':len(corpus),'tablet_records':len(tablet_ids),
               'records_are_not_necessarily_independent_objects':True,
               'numeric_rows':sum(len(by_doc[k]) for k in tablet_ids),
               'method':'same-record exact label; following editorial quantity allowing only newline/word-divider separators; later quantified TERM; physical faces are not merged'},
      'term_counts':dict(Counter(x['term'] for x in term_occurrences)),
      'term_document_counts':{z:len({x['document'] for x in term_occurrences if x['term']==z}) for z in sorted(TERMS)},
      'lexical_repeated_pairs':lexical_pairs,'lexical_difference_hits':lexical_hits,
      'all_label_repeated_pairs':all_pairs,
      'all_label_difference_hits':[h for h in all_hits if h['complete_editorial_quantities']],
      'partial_quantity_coincidences':[h for h in all_hits if not h['complete_editorial_quantities']],
      'target_term_hits':[h for h in all_hits if h['TERM'] in TERMS and h['complete_editorial_quantities']],
      'constraints':constraints,
      'limits':['No exhaustive claim about every Linear A inscription or alternative segmentation.',
                'A arithmetic match does not establish common referent, units, semantic direction, or causality.',
                'A damaged first quantity is conditional even when normalized arithmetic balances.',
                'Ordinal sign labels and source readings supersede phonetic/semantic inference.']}
    (ROOT/'results/results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'data/term_occurrences.json').write_text(json.dumps(term_occurrences,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'data/numeric_rows.json').write_text(json.dumps(by_doc,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'scope':result['scope'],'term_counts':result['term_counts'],
                      'lexical_pairs':len(lexical_pairs),'lexical_hits':lexical_hits,
                      'all_pairs':len(all_pairs),'all_hits_complete_editorial':len(result['all_label_difference_hits']),
                      'partial_quantity_coincidences':len(result['partial_quantity_coincidences']),
                      'target_term_hits':result['target_term_hits']},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
