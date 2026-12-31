"""Build derived type indices from specified source files. No network used."""
import json,re,sys,hashlib,unicodedata as ud
from collections import defaultdict, Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
# Shared inventory fixed to the following regular phonograms. No *65/ju, *56/pa3, *79 or subscript conversion.
V='a e i o u da de di du ja je ka ke ki ko ku ma me mi mu na ne ni nu pa pi po pu qa qe qi ra re ri ro ru sa se si su ta te ti to tu wa wi za ze zo'.split()
def word(w):
    s=w.split('-')
    return len(s)>1 and set(s)<=set(V)
def read(p,sha):
    t=Path(p).read_bytes()
    assert hashlib.sha256(t).hexdigest()==sha,p
    return json.loads(t)
def derive(base,db):
    disc=read(base/'corpus/discovery_snapshot.json','9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b')
    nav=read(base/'iterations/046/semantics/data/navarre_corpus_e4cb48b.json','1fc20814f4030f190704dff1d1ab81a25ee2d75dd1658657c8df56e6600524a8')
    damos=read(db,'eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2')
    data={s:defaultdict(list) for s in ['A','KN','PY']}
    count=Counter(); signs=defaultdict(set)
    for k,d in nav.items():
        if d.get('type')!='tablet' or d.get('word_source')!='sigla' or k.startswith(('KN Zg','KH 105')):continue
        count['A_sigla']+=1
        di=d.get('lineara_id')
        if di not in disc or disc[di]['support']!='Tablet':continue
        count['A_joined']+=1
        got=disc[di]
        if len(got['words'])!=len(got['transliteratedWords']):
            count['A_unaligned']+=1
            continue
        for i,(g,w) in enumerate(zip(got['words'],got['transliteratedWords']),1):
            w=w.lower()
            if not word(w):continue
            count['A_plain']+=1
            if w not in d['words']: continue
            count['A_in_both']+=1
            if len(g)!=len(w.split('-')) or not all(ud.name(c,'').startswith('LINEAR A SIGN AB') for c in g):continue
            if w=='pa-i-to':count['A_pa_i_to_excluded']+=1;continue
            for s,c in zip(w.split('-'),g):
                signs[s].add(ud.name(c).split()[-1])
            data['A'][w].append([di,i])
    for d in damos['documents']:
        if d['support']!='tablet' or d['site'] not in ('Knossos','Pylos'):continue
        site={'Knossos':'KN','Pylos':'PY'}[d['site']]
        count[site+'_tablets']+=1
        for line_no,line in enumerate(d['content'].splitlines(),1):
            # whitespace delimited, no brackets, restorations, quote removal or stripping of diacritics
            for w in line.split():
                if word(w):
                    data[site][w].append([d['id'],d['heading_short'],line_no])
    for s,rows in data.items():
        count[s+'_tokens']=sum(map(len,rows.values()))
        count[s+'_types']=len(rows)
    print({s:sorted(r) for s,r in signs.items()})
    print({s:Counter(len(w.split('-')) for w in rows) for s,rows in data.items()})
    print(count)
    out={'data':data,'signs':{s:sorted(r) for s,r in signs.items()},'counts':count,'inventory':V,'attribution':damos['_meta']}
    (HERE/'index.json').write_text(json.dumps(out,ensure_ascii=False,sort_keys=True)+'\n')
if __name__=='__main__':
    derive(Path(sys.argv[1]),Path(sys.argv[2]))
