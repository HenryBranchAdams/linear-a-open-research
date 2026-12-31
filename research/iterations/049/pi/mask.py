import random,json,collections,pathlib
here=pathlib.Path(__file__).resolve().parent
root=next((a for a in here.parents if (a/'corpus/discovery_snapshot.json').exists()),pathlib.Path('recovered/Linear_A_Research_Current'))
p=root/'iterations/046/semantics/data/navarre_corpus_e4cb48b.json'
d={k:v['unicode_text'] for k,v in json.load(p.open()).items() if ' Za ' in k and v.get('unicode_text')}
chars=sorted(set(''.join(d.values()))); r=random.Random(638515)
r.shuffle(chars); codec={c:('%02d'%i) for i,c in enumerate(chars)}
codec.update({'𐄁':'|','𐝫':'?','\n':'/',' ':'_'})
keys=sorted(d);r.shuffle(keys);lookup={'M%03d'%i:k for i,k in enumerate(keys)}
json.dump([lookup,codec],open(here/'key.json','w'),ensure_ascii=False)
json.dump({k:' '.join(codec[c] for c in d[v]) for k,v in lookup.items()},open(here/'../internal/blind.json','w'),indent=1)
print(len(keys),sorted(keys));print([hex(ord(x)) for x in chars if ord(x)<0x10600])
