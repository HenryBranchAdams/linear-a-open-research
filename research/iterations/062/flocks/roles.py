"""Position-independent reference tokens from the publications listed in ROLES.md."""
from collections import Counter
from pathlib import Path
import json
import sys
from mask import prepare, selected

# H, T, C = named shepherd (or responsible individual), locality, collector designation.
# Select by object + written word. Do not use line, slash, frequency or amount.
# Entries missing or in conflict between DĀMOS and the cited authority are not scored.
PAITO = {
    'Da 1156':('a-re-ke-se-u','we-we-si-jo'),
    'Da 1163':('wi-je-so','we-we-si-jo'),
    'Da 1164':('da-i-qo-ta','we-we-si-jo'),
    'Da 1170':('o-ku',''),
    'Da 1172':('ru-*56-ra-so','pe-ri-qo-te-jo'),
    'Da 1173':('du-pu2-ra-zo',''),
    'Da 1352':('ti-jo','u-ta-jo-jo'),
    'Da 1378':('wi-ja-ma-ro','u-ta-jo'),
    'Da 1495':('qo-te-ro',''),
    'Db 1160':('a-qe-mo','we-we-si-jo-jo'),
    'Db 1344':('•-tu-to','we-we-si-jo-jo'),
    'Dd 1342':('','ra-to-jo'),
    'Dd 1429':('za-ra-ro','u-ta-jo'),
    'De 1084':('ko-ti','a-ka-i-jo'),
    'De 1085':('ki-mu-ko','a-ka-i-jo'),
}
DAWO = {
    'Da 1313':('ku-mo-no-so',''),
    'Da 1315':('',''),  # divergent first syllable in rendered table
    'Da 1396':('ku-ne-u',''),
    'Da 5223':('a-da-ra-ro',''),
    'Da 5252':('',''),
    'Db 1368':('tu-ma-da-ro',''),
    'Db 1372':('',''),
    'Db 7107':('',''),
    'Dc 1515':('qi-nwa-so',''),
    'Dd 1366':('na',''),
    'Da 1314':('','te-ra-po-si-jo'),  # divergent shepherd spelling
    'Da 8228':('•-nwa-jo','u-ta-jo-jo'),
    'Db 1155':('wi-jo-ka-de','we-we-si-jo'),
    'Db 1460':('ma-di-qo','u-ta-jo'),
    'Dc 1154':('wo-*82-ni-jo','we-we-si-jo-jo'),
    'De 1138':('si-ta-ro','u-ta-jo-jo'),
    'De 1361':('','te-ra-po-si-jo'),
    'De 1371':('o-to-ro-qa','te-ra-po-si-jo'),
}
GOLD = {
    'Da 1135': ('ke-to','*56-ko-we','u-ta-jo-jo','J'),
    'Dc 1118': ('wa-du-na-ro','ku-ta-to','','K'),
    'Db 1242': ('wa-du-na-ro','tu-ri-so','','K'),
    'Dc 5228': ('wo-wo','ku-ta-to','','P'),
    **{k:(h,'pa-i-to',c,'R') for k,(h,c) in PAITO.items()},
    **{k:(h,'da-wo',c,'B') for k,(h,c) in DAWO.items()},
}
# Label-transfer audit. The list was obtained from publications, not the blinded corpus.
TRANSFER = {
    'place': ('da-wo','e-ko-so','e-ra','pa-i-to','ku-ta-to','da-*22-to','qa-mo',
              'qa-ra','su-ri-mo','ru-ki-to','ra-ja','ra-su-to','ri-jo-no','tu-ni-ja',
              'do-ti-ja','*56-ko-we','ra-to','ti-ri-to','tu-ri-so'),
    'collector': ('te-ra-po-si-jo','we-we-si-jo','we-we-si-jo-jo','u-ta-jo','u-ta-jo-jo',
                  'da-mi-ni-jo','a-ka-i-jo','pe-ri-qo-te-jo'),
}
TERMS = {w:role for role,words in TRANSFER.items() for w in words}
assert len(TERMS)==sum(map(len,TRANSFER.values()))


def roles(files):
    refs = files['key']['documents']
    symbols = files['key']['symbols']
    rows=[]
    checked=set()
    for fold in ('development','test'):
        for doc in files[fold]['documents']:
            r=refs[doc['id']]
            if r['group'] in ('Dk','Ak'):
                continue
            num=r['heading'].split()[-1]
            carrier=r['group']+' '+num
            names = GOLD.get(carrier, ('','','',''))
            words={w:role for w,role in zip(names,('handler','place','collector')) if w}
            observed=[]
            for i,line in enumerate(doc['lines']):
                if line['line'].startswith(('lat.','v.')):
                    break
                for token in line['tokens']:
                    if token['t']!='word':
                        continue
                    w=symbols[token['v']]
                    if w in words:
                        observed.append(w)
                        role,source,layer=words[w],names[3],'direct'
                    elif w in TERMS:
                        role,source,layer=TERMS[w],'X','lexical'
                    else:
                        continue
                    if token['flags']:
                        layer='flagged'
                    if w=='pe-ri-qo-te-jo':
                        layer='adjectival'
                    rows.append(dict(doc=doc['id'],lineIndex=i,x=token['x'],code=token['v'],
                                     role=role,source=source,layer=layer))
            assert sorted(observed)==sorted(words), (carrier,observed,words)
            if words:
                checked.add(carrier)
    assert checked==set(GOLD)
    return rows


def summary(rows,refs):
    c=Counter((refs[r['doc']]['fold'],r['layer'],r['role']) for r in rows)
    return {' '.join(k):v for k,v in sorted(c.items())}


if __name__=='__main__':
    files=prepare(selected(Path(sys.argv[1])))
    data=roles(files)
    print(json.dumps(summary(data,files['key']['documents']),indent=2))
