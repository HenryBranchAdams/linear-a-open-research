"""Retrospective vessel check. Python 3.9+. No external packages or network."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse
import json

HERE = Path(__file__).resolve().parent
EXPECTED = "9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b"
PAIR = "𐘲𐘸"

def audit(snapshot):
    raw = snapshot.read_bytes()
    if sha256(raw).hexdigest() != EXPECTED:
        raise ValueError("This report is scoped to the frozen discovery_snapshot.json.")
    corpus = json.loads(raw)
    rows = sorted((k, i, w, r['words'][i]) for k, r in corpus.items()
                  for i, w in enumerate(r['transliteratedWords']))
    matches = [(k, i, w, [f"U+{ord(s):04X}" for s in u]) for k, i, w, u in rows
               if any([a,b] == ['SU','KI'] for a,b in zip(w.split('-'),w.split('-')[1:]))]
    assert [(k,i) for k,i,_,_ in matches] == [(k,i) for k,i,_,u in rows if PAIR in u]
    relaxed = sorted(k for k,r in corpus.items()
                     if PAIR in ''.join(r['words']).replace('\n','')
                     and not any(PAIR in w for w in r['words']))
    assert relaxed == ['ZA5a']
    # Plate-level decisions are manual inputs. No attempt to infer a reading from the image.
    a = ['69?', '09', '58', '67']
    b = ['58', '67', '53', '04', '28', '57']
    overlaps = {}
    for reading, third in [('GORILA V', '53'), ('SigLA', '60')]:
        nodule = ['58', '67', third, '59']
        n = next((i for i, (x,y) in enumerate(zip(b,nodule)) if x != y),min(len(b),len(nodule)))
        suffix_len = max(i for i in range(1,len(a)+1) if a[-i:] == b[:i])
        overlaps[reading] = dict(PHWa32=nodule, HTZb158b=b, HTZb158a_preserved=a,
                                  a_end_b_start=b[:suffix_len], b_and_PH_start=b[:n],
                                  b_rest=b[n:], PH_rest=nodule[n:])
    endings = [(k,w) for k,i,w,u in rows if w.split('-')[-2:] == ['I','JA']]
    long_to_short = {}
    for _,w in endings:
        if w.split('-')[-3:] != ['TE','I','JA']:
            continue
        short = '-'.join(w.split('-')[:-3] + ['TA'])
        long_to_short[w] = {short: [k for k,i,t,u in rows if t == short]}
    return dict(snapshot_sha256=EXPECTED, records_not_carriers=len(corpus),
                token_fields=['record','index_zero_based','transliteration','original_codepoints'],
                consecutive_SU_KI_in_token=matches,
                added_by_removing_token_boundaries_and_newlines_only=relaxed,
                added_record_tokens={k:corpus[k]['transliteratedWords'][:6] for k in relaxed},
                I_JA_endings=endings, TE_I_JA_to_TA_counterparts_snapshot_only=long_to_short,
                LAZb1_bis_count=dict(Counter(corpus['LAZb1(bis)']['transliteratedWords'])),
                manual_edition_inputs_and_computed_overlaps=overlaps,
                manual_exclusions={'HT49a.3':'GORILA V 72 withdraws secure KI. The earlier graph also touches a break.',
                                   'ZA5a.1-2':'GORILA III 153 prefers 131a with SU before KI-NI-MA.'})

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot',type=Path)
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    out = json.dumps(audit(args.snapshot),indent=2,ensure_ascii=False)+'\n'
    if args.check:
        if (HERE/'results.json').read_text(encoding='utf-8') != out:
            raise ValueError("Output differs from results.json")
        print("Verified vessel audit.")
    else:
        print(out,end='')
