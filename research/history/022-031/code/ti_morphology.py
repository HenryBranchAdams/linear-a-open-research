#!/usr/bin/env python3
"""Iterations 26/27. Frozen-index character audit, not an affix parser.

All 'base' and 'ending' labels below describe removal of the final *encoded*
syllabogram from a digital group. They do not assert ancient word boundaries,
lexical relatedness, or case morphology. Standard-library-only; run from anywhere.
"""
import collections
import hashlib
import json
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/discovery_snapshot.json'
D = json.loads(INPUT.read_text())
SOURCE_AUDIT = json.loads((ROOT/'sources/ti/source_reading_overrides.json').read_text())
SOURCE_EXCLUDE = {x['word'] for x in SOURCE_AUDIT['exclude_from_strict_multisign_pair_branch']}
TI = '\U00010620'
DAMAGE = '\U0001076b'
SYLL = re.compile(r'^[A-Z]+[₀₁₂₃₄₅₆₇₈₉]*$')
SEPARATORS = {'\n', '𐄁'}


def has_damage(raw, text):
    return DAMAGE in raw or any(0xF0000 <= ord(c) <= 0x10FFFF for c in raw) or any(c in text for c in '?[]')


def site(doc):
    return re.match(r'^[A-Z]+', doc).group(0)


def raw_signs(raw):
    return ''.join(c for c in raw if 0x10600 <= ord(c) <= 0x10736)


def syllabic(text, raw):
    parts = text.split('-')
    # Excludes commodities, sign-number labels, compounds and non-syllabic codes.
    return all(SYLL.fullmatch(p) and len(p.rstrip('₀₁₂₃₄₅₆₇₈₉')) <= 2 for p in parts) and len(raw) == len(parts) and all(0x10600 <= ord(c) <= 0x10646 for c in raw)


O, mismatches = [], []
for doc, r in D.items():
    texts, raws = r['transliteratedWords'], r['words']
    if len(texts) != len(raws):
        mismatches.append({'record': doc, 'text_tokens': len(texts), 'raw_tokens': len(raws), 'raw_TI_count': sum(x.count(TI) for x in raws)})
        continue
    for i, (t, raw) in enumerate(zip(texts, raws)):
        j = i + 1
        while j < len(texts) and texts[j] in SEPARATORS:
            j += 1
        next_t = texts[j] if j < len(texts) else None
        o = dict(record=doc, index=i, support=r['support'], site=site(doc), text=t, raw=raw,
                 raw_codepoints=[f'U+{ord(c):X}' for c in raw], damage=has_damage(raw,t),
                 next_nonseparator=next_t, next_is_number=bool(next_t and (next_t[0].isdigit() or '⁄' in next_t)),
                 prefix=texts[max(0,i-3):i], suffix=texts[i+1:i+5],
                 raw_syllabic_clean=syllabic(t,raw) and not has_damage(raw,t))
        O.append(o)
INDEX = collections.defaultdict(list)
for o in O:
    INDEX[o['text']].append(o)

ti_rows = []
for o in O:
    t, raw = o['text'], o['raw']
    if re.search(r'(^|[-+])TI($|[-+])', t):
        kind = ('compound' if '+' in t else 'standalone' if t == 'TI' else
                'final_sequence' if t.endswith('-TI') else 'nonfinal_sequence')
        row = dict(o, category=kind, encoded_TI_signs=raw.count(TI), text_TI_parts=sum(p == 'TI' for p in re.split(r'[-+]',t)))
        row['raw_text_TI_count_agrees'] = kind == 'compound' or row['encoded_TI_signs'] == row['text_TI_parts']
        ti_rows.append(row)

all_final_types = sorted({o['text'] for o in ti_rows if o['category'] == 'final_sequence'})
base_candidates=[]
for word in all_final_types:
    base = word[:-3]
    derived = INDEX[word]
    bare = INDEX.get(base,[])
    if not bare:
        continue
    clean_pairs=[]
    for a in derived:
        for b in bare:
            if a['raw_syllabic_clean'] and b['raw_syllabic_clean'] and a['raw'][:-1] == b['raw']:
                clean_pairs.append({'derived_record':a['record'],'derived_index':a['index'],'base_record':b['record'],'base_index':b['index']})
    base_candidates.append(dict(word=word,base=base,base_sign_count=len(base.split('-')),derived=derived,bare=bare,
                                clean_raw_pairs=clean_pairs,
                                eligible_multisign_base=bool(len(base.split('-'))>=2 and clean_pairs)))

classification=collections.Counter((o['category'],o['damage']) for o in ti_rows)
untranscribed=[o for o in O if TI in o['raw'] and not re.search(r'(^|[-+])TI($|[-+])',o['text'])]
report26 = {
 'input_sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),
 'scope':'Exhaustive of TI in this frozen digital snapshot, not every possible reading or the surviving Linear A corpus.',
 'records':len(D), 'alignment_mismatches':mismatches, 'raw_TI_without_transliterated_TI':untranscribed,
 'TI_token_count':len(ti_rows),'TI_record_count':len({x['record'] for x in ti_rows}),
 'encoded_TI_sign_count':sum(o['encoded_TI_signs'] for o in ti_rows),
 'classification':[dict(category=k[0],damage=k[1],tokens=v) for k,v in sorted(classification.items())],
 'all_final_TI_types':all_final_types,'all_final_TI_type_count':len(all_final_types),
 'tokens':ti_rows,'base_candidates':base_candidates,
 'clean_multisign_base_types':[o['word'] for o in base_candidates if o['eligible_multisign_base']],
 'targeted_source_audit':SOURCE_AUDIT,
 'multisign_pairs_retained_after_targeted_source_audit':[o['word'] for o in base_candidates if o['eligible_multisign_base'] and o['word'] not in SOURCE_EXCLUDE],
 'negative_controls':{'HT20_first_group':D['HT20']['transliteratedWords'][0],
                      'PA_DA_SU_bare_count':len(INDEX['PA-DA-SU']),
                      'I_DU_bare_count':len(INDEX['I-DU']),
                      'TA_NA_bare_count':len(INDEX['TA-NA']),
                      'compound_TI_not_counted_as_suffix':sum(x['category']=='compound' for x in ti_rows)},
 'limits':['absence of a raw damage marker is not an epigraphic guarantee',
           'digital grouping does not decide suffix versus adjacent ideogram',
           'one-sign groups excluded from strong bare-base evidence',
           'shared spelling is not independently established referent identity']}

# Iteration 27 consumes the audit outcome. Match opportunities, not selected successes.
types={}
for word, occs in INDEX.items():
    clean=[x for x in occs if x['raw_syllabic_clean']]
    parts=word.split('-')
    if len(parts)<3 or not clean:
        continue
    # If encodings disagree for a transliteration, do not silently merge them.
    variants=sorted({x['raw'] for x in clean})
    if len(variants)!=1:
        continue
    base='-'.join(parts[:-1]); baseraw=variants[0][:-1]
    bare=[x for x in INDEX.get(base,[]) if x['raw_syllabic_clean'] and x['raw']==baseraw]
    # Majority class, deterministic tie handling; distribution retained as well.
    supports=collections.Counter('tablet' if x['support']=='Tablet' else 'other' for x in clean)
    sites=collections.Counter('HT' if x['site']=='HT' else 'nonHT' for x in clean)
    support=max(sorted(supports),key=lambda x:supports[x]); loc=max(sorted(sites),key=lambda x:sites[x])
    types[word]=dict(word=word,ending=parts[-1],sign_count=len(parts),frequency=len(clean),
                     frequency_bin='1' if len(clean)==1 else '2+',support=support,site_group=loc,
                     has_bare=bool(bare),same_site_bare=any(a['site']==b['site'] for a in clean for b in bare),
                     derived_records=sorted({x['record'] for x in clean}),base_records=sorted({x['record'] for x in bare}),
                     base=base,derived_occurrences=clean,bare_occurrences=bare)

by_ending=collections.defaultdict(list)
for t in types.values():by_ending[t['ending']].append(t)
ending_rates=[]
for ending, ts in sorted(by_ending.items()):
    ending_rates.append(dict(ending=ending,opportunities=len(ts),with_bare=sum(x['has_bare'] for x in ts),
                             same_site_bare=sum(x['same_site_bare'] for x in ts),
                             rate=sum(x['has_bare'] for x in ts)/len(ts)))

def stratum(t):return (min(t['sign_count'],5),t['frequency_bin'],t['support'],t['site_group'])
controls=collections.defaultdict(list)
for t in types.values():
    if t['ending']!='TI': controls[stratum(t)].append(t)
matched=[]
for t in by_ending['TI']:
    pool=controls[stratum(t)]
    matched.append(dict(word=t['word'],stratum=stratum(t),TI_has_bare=t['has_bare'],
                        TI_same_site=t['same_site_bare'],controls=len(pool),
                        control_bare=sum(x['has_bare'] for x in pool),
                        control_same_site=sum(x['same_site_bare'] for x in pool),
                        expected_bare=sum(x['has_bare'] for x in pool)/len(pool) if pool else None,
                        control_words=[x['word'] for x in pool]))

def conditional_reference(exclude_ht104=False,exclude_source_damaged=False):
    """Exact random-label reference, preserving TI count per matching stratum.

    Randomization treats types as exchangeable *conditional on measured strata*.
    Related lexemes may violate that assumption. This is a diagnostic reference,
    not a language null model, posterior, or a test of case semantics.
    """
    groups=collections.defaultdict(list)
    for t in types.values():
        if exclude_ht104 and t['derived_records']==['HT104']:
            continue
        if exclude_source_damaged and t['word'] in SOURCE_EXCLUDE:
            continue
        groups[stratum(t)].append(t)
    dist={0:1.0}; strata=[]; observed=0; n_ti=0
    for key,pool in sorted(groups.items()):
        N=len(pool); K=sum(t['has_bare'] for t in pool); n=sum(t['ending']=='TI' for t in pool)
        if not n:continue
        obs=sum(t['ending']=='TI' and t['has_bare'] for t in pool)
        observed+=obs;n_ti+=n
        h={j:math.comb(K,j)*math.comb(N-K,n-j)/math.comb(N,n)
           for j in range(max(0,n-(N-K)),min(K,n)+1)}
        new=collections.defaultdict(float)
        for a,p in dist.items():
            for b,q in h.items():new[a+b]+=p*q
        dist=dict(new);strata.append(dict(stratum=key,N=N,K=K,TI_count=n,TI_matches=obs))
    return dict(observed=observed,TI_opportunities=n_ti,expected=sum(k*v for k,v in dist.items()),
                tail_at_least_observed=sum(v for k,v in dist.items() if k>=observed),
                distribution=dist,strata=strata,
                warning='Conditional random-label reference assumes type exchangeability; shared lexemes/editorial groups can violate it. Exploratory, not a decipherment p-value.')

numlabels=collections.defaultdict(list)
for o in O:
    if o['raw_syllabic_clean'] and len(o['text'].split('-'))>=2 and o['next_is_number'] and o['text'] not in {'KU-RO','PO-TO-KU-RO','KI-RO','KI-RA'}:
        numlabels[o['record']].append(o)
concentration=[]
for doc,rows in numlabels.items():
    if len(rows)<3:continue
    c=collections.Counter(o['text'].split('-')[-1] for o in rows)
    concentration.append(dict(record=doc,n=len(rows),endings=dict(c),maximum_share=max(c.values())/len(rows),TI_share=c['TI']/len(rows),labels=[x['text'] for x in rows]))
concentration.sort(key=lambda x:(-x['TI_share'],-x['maximum_share'],x['record']))
report27={
 'input_sha256':report26['input_sha256'],
 'question':'Does stripping terminal TI yield independently attested multi-sign strings unusually often compared with matched other endings?',
 'unit':'Distinct clean digitally grouped syllabic types, at least three signs; one final sign removed; remaining base must be at least two signs.',
 'type_count':len(types),'ending_comparison':ending_rates,
 'TI_opportunities':len(by_ending['TI']), 'TI_with_bare':sum(t['has_bare'] for t in by_ending['TI']),
 'TI_same_site_bare':sum(t['same_site_bare'] for t in by_ending['TI']),
 'TI_types':by_ending['TI'],'matched_opportunities':matched,
 'matched_expected_bare':sum(x['expected_bare'] for x in matched if x['expected_bare'] is not None),
 'matched_expected_same_site':sum(x['control_same_site']/x['controls'] for x in matched if x['controls']),
 'conditional_random_label_reference':conditional_reference(),
 'conditional_reference_excluding_HT104':conditional_reference(True),
 'conditional_reference_source_qualified':conditional_reference(exclude_source_damaged=True),
 'conditional_reference_source_qualified_excluding_HT104':conditional_reference(True,True),
 'source_qualified_TI_opportunities':len([x for x in by_ending['TI'] if x['word'] not in SOURCE_EXCLUDE]),
 'source_qualified_TI_with_bare':sum(x['has_bare'] for x in by_ending['TI'] if x['word'] not in SOURCE_EXCLUDE),
 'source_qualified_matched_expected_bare':sum(x['expected_bare'] for x in matched if x['expected_bare'] is not None and x['word'] not in SOURCE_EXCLUDE),
 'unmatched_TI_types':[x['word'] for x in matched if not x['controls']],
 'quantified_label_concentration':concentration,
 'cross_context_pairs':[x for x in by_ending['TI'] if x['has_bare']],
 'limits':['descriptive comparison, not a random-language model or calibrated significance test',
           'controls may share stems; morphology and editorial tokenization can affect every ending',
           'matching uses sign length (5+ pooled), occurrence count 1/2+, Tablet/other, HT/nonHT',
           'selected HT104 concentration is a local pattern, not independent evidence of grammatical meaning',
           'pooled absence of suffix enrichment cannot disprove a local TI affix']}

checks={
 'all_TI_raw_counts_match_except_encoded_compounds':all(x['raw_text_TI_count_agrees'] for x in ti_rows),
 'no_raw_TI_missing_in_transliteration':not untranscribed,
 'unmatched_record_has_no_raw_TI':all(x['raw_TI_count']==0 for x in mismatches),
 'HT20_negative_control':report26['negative_controls']['HT20_first_group']=='PA-RO-SU' and not INDEX['PA-DA-SU'],
 'HT104_three_TI_groups':len([x for x in ti_rows if x['record']=='HT104' and x['category']=='final_sequence'])==3,
 'only_three_clean_multisign_base_types':set(report26['clean_multisign_base_types'])=={'DA-KU-SE-NE-TI','JA-KU-TI','RI-RU-MA-TI'},
 'damaged_SA_MA_not_promoted':not next(x for x in base_candidates if x['word']=='SA-MA-TI')['eligible_multisign_base'],
 'compound_not_in_TI_opportunities':all('+' not in t['word'] for t in by_ending['TI']),
 'TI_opportunity_matches_audit':set(t['word'] for t in by_ending['TI'] if t['has_bare'])==set(report26['clean_multisign_base_types'])}
checks['PH31_source_damage_qualification_applied']=report27['source_qualified_TI_with_bare']==2
assert all(checks.values()),checks
for filename,obj in [('ti_distribution.json',report26),('ti_controls.json',report27),('ti_validation.json',checks)]:
    (ROOT/'results'/filename).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'iteration26':{k:report26[k] for k in ['TI_token_count','TI_record_count','encoded_TI_sign_count','classification','all_final_TI_type_count','clean_multisign_base_types']},'iteration27':{k:report27[k] for k in ['type_count','TI_opportunities','TI_with_bare','TI_same_site_bare','matched_expected_bare','unmatched_TI_types']},'checks':checks},indent=2,ensure_ascii=False))
