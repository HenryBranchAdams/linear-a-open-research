"""Reconstruct one masked challenge from the archived index. Writes in cwd.
Run only after recording a prediction. Page observations are manual.
"""
import hashlib,json,re,sys
from pathlib import Path
from collections import Counter

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,data):
    Path(p).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

path=Path(sys.argv[1])
assert digest(path)=='9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b'
data=json.loads(path.read_bytes())
pool=[]
for key,record in data.items():
    if record['support']!='Tablet' or key.startswith(('HT','KH105','KNZg57','KNZg58')):
        continue
    t=record['transliteratedWords']
    nums=[i for i,x in enumerate(t) if re.fullmatch('[0-9]+',x)
          and (i+1==len(t) or t[i+1] in ('\n','𐄁'))]
    if len(nums)<3:
        continue
    damage=sum(bool(re.search(r'𐝫|\[|\]|\?|\.\.\.',w)) for w in t)
    pool.append((damage,-len(nums),key,nums))
pool.sort()
damage,neg_n,key,positions=pool[0]
t=data[key]['transliteratedWords'].copy()
target=positions[len(positions)//2]
answer=int(t[target])
assert (key,damage,neg_n,t[target-1],answer)==('PK1',0,-13,'O-TE-JA',1)
t[target]='[MASK]'
write('test.json',dict(
    note='Conventional index transcription. The symbol / indicates an indexed newline. It need not be a physical line ending. One amount has been masked.',
    transcription=' '.join('/' if x=='\n' else x for x in t)
))
write('outcome.json',dict(
    masked_file_sha256=digest(Path('test.json')),
    identity='PK 1, Palaikastro, HM 86',
    archived_record=key, source='corpus/discovery_snapshot.json', snapshot_sha256=digest(path),
    selection='Non-HT Tablet records except KH105 and excluded KN objects. Require at least three ASCII decimal tokens followed by an indexed newline, Aegean divider or record end. Sort by fewest transliterated tokens with lacuna 𐝫, square bracket, question mark or three periods, then most eligible numerals, then lexical ID. Amounts were replaced by a placeholder in the displayed ranking. Pick the middle numeral by position, the later middle in case of a tie.',
    eligible_records=len(pool), no_index_flags=sum(1 for q in pool if q[0]==0),
    ranked_eligible=[[key,d,-n] for d,n,key,pos in pool],
    slot_one_based=positions.index(target)+1, total_slots=len(positions),
    answer=answer, beside=t[target-1], physical_line=5,
    other_visible_amounts=dict(Counter(t[i] for i in positions if i!=target)),
    context='Younger places the tablet at House beta, room thirteen, LM I context. This is a reported attribution. The administrative function of the entries, including any identification as people, remains open.',
    sources=[
       dict(publication='Godart and Olivier, GORILA I, printed pp. 280–281, PDF pp. 316–317',
            url='https://lineara.xyz/papers/GORILA-Vol1.pdf#page=316',
            sha256='89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4',
            observed='Inspected printed photograph, drawing, normalized copy, table and apparatus. The facsimile on p. 280 shows a single vertical after the group isolated on line 5. The copy on p. 281 gives a single vertical and the tabulation gives 1 without a point of uncertainty on the numeral. Signs TE and JA are qualified. Line 3 continues over the right edge and onto 4. The printed table qualifies the preceding entry’s 1 and other readings, so a perfect index transcription cannot be assumed.'),
       dict(publication='Godart and Olivier, GORILA V, printed p. 75, PDF p. 128',
            url='https://lineara.xyz/papers/GORILA-Vol5.pdf#page=128',
            sha256='fbddb2d2edf7ac11f94c72b7b0031132b394b5e04d63b6cf00488ff36e1bcb90',
            observed='PK 1 corrections cover lines 1, 6 and 8. There is no change to line 5 here.'),
       dict(publication='John G. Younger, Miscellaneous texts, PK 1',
            archive='iterations/047/source/younger_misc.html, lines 4682–4744',
            sha256='6e81b4be7d7c23bc0b41f51f2d20c6a76eb26a1a608d25be66f6603e1e877cf5',
            observed='O-TE-JA, underlining TE and JA, followed by 1. The opening divider is a reading problem. The isolated entry and the ruling between groups are relevant to the physical layout.'),
    ],
    limits='One exposed corpus, one modern mask and one object. The earlier full-index analysis did have access to this tablet. The selection and target position were fixed for this trial before reviewing the unmasked candidate or its pages, but no reader can be certified blind to prior exposure. The indexed damage flag is only a ranking proxy. The majority baseline already predicts 1 on 11 of 12 other visible slots. A hit provides little independent evidence for a rule and none by itself for a translation.'
))
