"""C049. stdlib. With no argument regenerates reader outputs. Pass ID for one witness."""
from pathlib import Path
from collections import defaultdict,Counter
import re,json,sys,csv,random,statistics,unicodedata as ud
here=Path(__file__).resolve().parent
snapshot=here.parents[2]/'campaigns/iterations/047/analysis/overlays/working_discovery_snapshot.json'
d=json.loads(snapshot.read_bytes())
# Public derivative. Site, hand, locator, two presence flags and local matches only.
fields=json.loads((here/'metadata.json').read_bytes())
assert d.keys()==fields.keys()
def meta(k,t):
 return fields[k][('site','scribe','imageRightsURL','copy_AB28_A301','copy_A520','copy_hits').index(t)]
def dump(a,b): (here/a).write_text(json.dumps(b,ensure_ascii=False,indent=1)+'\n')
def table(a,b):
 with (here/a).open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(b[0]));w.writeheader();w.writerows(b)
def sign(x):return all(0x10600<=ord(c)<=0x1073f for c in x) and bool(x)
def whole(x):return all(0x10107<=ord(c)<=0x10133 for c in x) and bool(x)
def frac(x):return any(0x10740<=ord(c)<=0x1075f for c in x)
def num(x):return sum(int(ud.numeric(c)) for c in x)
def gap(x):return '𐝫' in x
def sep(x):return x in ('𐄁','\n')
def kind(x):
 if sep(x):return 'delimiter'
 if gap(x):return 'qualified_or_gap'
 if whole(x):return 'integer'
 if frac(x):return 'fraction_group'
 if x in icons:return 'pictogram_proxy'
 if x in templates:return 'formula_proxy'
 if x in labels:return 'operator_candidate'
 if sign(x):return 'other_sign_group'
 return 'other_edition_mark'
K='𐙂𐘁'
labels={K:'aggregate cue?', '𐘸𐘁':'separate field or list heading?'}
icons={'𐙉':'grain?', '𐙋':'olives?', '𐙖':'oil family?', '𐙍':'wine?', '𐙇':'person?'}
templates=['𐘉𐘅𐘾𐘅𐘤','𐘉𐘅𐘘𐘾𐘅𐘤','𐘇𐘳𐘚𐙕𐘮𐘱']
notes={
'KH6':'III 26–27. *334 1 *303+D J. Test against KH7a.1 only with the reading qualifications.',
'KH14':'III 44–45. *336 2 *303 K[. Extent unknown.',
'KH76':'III 92–93. ]SI 4[ and a separate interrupted line. No secure continuous group.',
'KH7a':'III 28–29, V 78, 294. GORILA groups .3–5 under A571. Continuous index differs at .4. The right vertical is absent or uncertain on .5. Amount may continue. Keep .6 separate as an alternative. See analysis/KHANIA.md.',
'KH11':'III 38–39 and V 78. A626 3 AB30 1 is final text across .4–5 with erased material nearby. SU 3 and *306 4 have different environments from A571. Last SI and *303 may begin a new entry.',
'KH4':'III 24–25. Fragmentary parallel to KH11.3. B survives at the right break. Full extent unknown.',
'KH22':'III 54–55. SU 7 *303+E and ]SI 4 *303. Both quantities after *303 are lost or unknown.',
'KH24':'III 56–57, V 78. Right edge after 12 broken. Following line cannot establish a rate.',
'KH63':'III 84–85. Count breaks after ten. Do not equate the following line with the missing amount.',
'HT27a':'GORILA I 48–49 and Montecchi 2019 p.175. Damaged total 355? vs 335 in index. Alternative rates in ELEVEN.md.',
'HT12':'I 24–25, V 71, 286. Final A626 3 AB30 1. A cast. Sequence diverges after this from KH11.',
'KH20':'III 52–53, KH 20+48. A626 J AB30 E, order as HT 12, different amounts.',
'KH34':'III 64–65. Amount following AB30 not preserved.',
'KH103':'Do not rely on AB30 or a continuous group here. The SigLA drawing leaves critical signs unresolved.',
'HT94a':'I 150–151, V 73, 194, 286, 294, 317, 320. V revises .5 to ]11 *303? J? AB30 D[. Preserve the original index only in the raw layer. A571 18. Sum of five quantities 111 vs closing 110. Do not harmonize.',
'HT100':'I 164–165, V 294. A570 before 16, a separate class from A571 on HT94a.',
'SAMWa1':'Do not join the formula. Seal CH 042–019 and separate incisions, possible 10, A708, AB04 on SA We 3. See sam/REPORT.md.',
'HT8a':'GORILA I 16–17 and V 70. Separate PA3 from adjacent group on V branch. PA 3J may replace earlier 4.',
'HT8b':'5 before PA3. Possible extra vertical. Marginal J at b.5 may repeat at b.6. See further/REPORT.md.',
'HT9a':'The closing units stroke follows JE per GORILA I 19. 30 JE before that addition is an inference.',
'HTZd157+156':'Progression is a hypothesis limited to the groups on 156 alone. Do not require a physical join with 157.',
'PKZa28':'Unresolved sign after divider, index ligature not established. See analysis/FORMS.md.',
'PLZf1':'GORILA IV 161. Final ME in JA-SA-SA-RA-[ME] is supplied. See analysis/FORMS.md.',
'PKZa11':'GORILA IV 32–34. End b A followed on c by SA-SA-RA-ME without visible divider. Retain both segmentations.',
'PKZa14':'GORILA IV 40. Read ]TU-ME / I · JA-SA-SA[ with ME qualified. Compare PK Za 8.',
'PKZa8':'For the sequence before TU-ME-I, see Del Freo et al. 2022 pp. 130–131. NA vs DI and DU vs alternate readings matter.',
'POZc1':'Poros PO Zg 1 in original publication. Initial RI uncertain. No divider between TI and A. See analysis/FORMS.md.',
'PEZb7':'Hallager 2012 figs. 4–5 and Del Freo §2.2.1.4. Lighter 08 apparently after firing. PI is qualified and final mark unidentified.',
'PEZb8':'AB 08 before firing per Del Freo. The isolated mark need not be writing.',
'KNZf31':'GORILA IV 154–155, A-WA-PI between dividers. No established identity with PE Zb 7b.', 
'HT94b':'GORILA I 153 gives 5[. The exact P08 hit is only in the discovery index.',
'HT49a':'GORILA V 72 qualifies the SU-KI comparison. See vessel/.',
'HTWa1845+1733':'Physical join. Do not add an independent example to 1733.',
'HT116a':'Use a.3 A622 5 on the microscope branch. Older 6 remains in raw index. a.5 A302 adjunct unclear. See pairs/NOTES.md.',
'HT116b':'100[ is a floor. 109 is a conditional inference. A304 15 qualified, A302 17. See pairs/NOTES.md.',
'HT93a':'KI-DI-NI 5 J H. One group in GORILA I 147. No guarantee that addition or identical units apply.',
'HT123+124a':'Use transfer/NOTES.md, not the numeric aliases. Two KU-RO cues. Closing KI-RO 6[ assessed separately. See analysis/CHAIN.md.',
'HT123+124b':'b.3 disputed ten or divider. V 74, Schrijver §2.3.3. Gap on b.4. KI-RO 5[. See analysis/REVERSE.md.',
'HT89':'C048 critical alternatives include the tens. Index classification of first item disputed. Closed first block reads 87.',
'HT10a':'U-*325-ZA second quantity 10 in C048 final layer, 14 is an earlier or combined reading.',
'HT9b':'A-SI or A-RU, GORILA I 19.',
'HT118':'Last KI reads 15[. Keep 30 distinct. No zero supplied.',
'PK1':'GORILA I 280–1. Qualified TE and JA at .5, following unit unqualified. Group across edge. See trial/.',
'PKZa12':'Only the sequence through KA is used here. GORILA IV 36–38. No firm tail restoration.',
'IOZa2':'Do not infer visible U-NA-KA from this index. See pi/strict.py.',
'HTWa1845':'Physical join with 1733. No independent proof.',
'HTWa1733':'Joined with 1845. See GORILA V 76–77.'}
# Named overlays adjust the minimal layer. Index words and plate copy never mutated.
def annotate(k):
 v=d[k];w=v['words'];r=v['transliteratedWords'];a=[]; loc=meta(k,'imageRightsURL')
 if k in ['HT123+124a','HT123+124b']:loc='papers/GORILA-Vol1.pdf#page='+('246' if k.endswith('a') else '248')
 g4={'PLZf1':204,'PKZa11':75,'PKZa14':83,'KNZf31':197}
 if k in g4:loc='papers/GORILA-Vol4.pdf#page='+str(g4[k])
 if k=='POZc1':loc='https://doi.org/10.3406/bch.1993.4657'
 if k in ['PEZb7','PEZb8']:loc='https://tidsskrift.dk/MoDIA/article/download/127204/173518#page=272'
 if k=='SAMWa1':loc='https://www.ancientportsantiques.com/wp-content/uploads/Documents/PLACES/GreeceIslands/MinoanTrade-Matsas1995.pdf#page=17'
 if k=='HTZd157+156':loc='papers/GORILA-Vol4.pdf#page=175'
 if k in ['HT8a','HT8b']:loc='papers/GORILA-Vol1.pdf#page=52'
 g3={'KH20':77,'KH34':89,'KH9':59,'KH76':117,'KH8':57,'KH14':69,'KH7a':53,'KH11':63,'KH4':49,'KH22':79,'KH24':81,'KH63':109,'KH6':51}
 if k in g3:loc='papers/GORILA-Vol3.pdf#page='+str(g3[k])
 g1={'HT94a':186,'HT27a':84,'HT12':60,'HT121':240,'HT28a':88,'HT28b':88,'HT89':176,'HT114a':222,'HT30':92,'HT91':180,'HT130':260,'HT100':200,'HT93a':182,'HT127b':254}
 if k in g1:loc='papers/GORILA-Vol1.pdf#page='+str(g1[k])
 if loc.startswith('papers/'): loc='https://lineara.xyz/'+loc
 for n,x in enumerate(w):
  t=r[n] if len(r)==len(w) else None
  y=kind(x); g=str(num(x)) if y=='integer' else labels.get(x,icons.get(x,'?'))
  if y=='delimiter':g=x
  if y=='fraction_group':g='[fraction?]'
  if y=='qualified_or_gap':g='[uncertain]'
  if k=='HT116a' and n and w[n-1]=='𐜗' and g=='6':g='5 [reported microscopy, index 6]'
  if k=='HT10a' and n==21:g='10 [final layer]'
  if k=='HT116b' and x=='𐄙𐝫':g='100['
  if k=='HT116b' and g=='15':g='15?'
  if k=='HT94b' and g=='5':g='5['
  if k=='HT118' and n==len(w)-1:g='15['
  if k=='HT123+124a' and n==len(w)-1:g='6[ (5[ variant)'
  if k=='HT123+124a' and x=='𐝫𐄑𐄋':g='[2]5'
  if k=='PEZb7' and n==3:g='[unidentified, damaged]'
  if k=='PLZf1' and n==6:g='? [final ME restored]'
  if k=='POZc1' and n==0:g='? [initial sign uncertain]'
  if k=='SAMWa1':g=['seal motif [042-019]','[expansion excluded]','AB04? [separate face, order disputed]','10? [dot]','A708?'][n]
  if k=='HT8b' and n==24:g='[J, possible edge repeat]'
  if k=='HT123+124b' and g=='10':g='[divider or 10]'
  if k=='HT123+124b' and g=='5':g='5['
  if k=='KH7a':g={3:'*334?',7:'[damaged upright, numeral or fraction?]',15:'A571',18:'A624',19:'J',27:'A571 [edition]',30:'A624',31:'B',39:'A571?',40:'[18 / 28 / 38]',42:'A624',44:'JE L2[',46:']B L6'}.get(n,g)
  if k=='KH11':g={9:'*303+E',10:'K L2',15:'*306',18:'*303',19:'B',38:'*306',41:'SI · *303?',42:'K L2'}.get(n,g)
  if k=='KH22':g={5:'*303+E[',10:'*303['}.get(n,g)
  if k=='KH4':g={2:']*306',5:'*303',6:'B['}.get(n,g)
  if k=='HT94a' and n==10:g='A571'
  if k=='HT100' and n==15:g='A570'
  if k=='HT94a':g={20:'*303',23:'AB30 [figs?]',25:'H',27:']2? [preceding sign lost]',29:'*318-*306',32:'*303',33:'DD',35:'AB30 [figs?]',36:'DD',38:']11 · *303? [V 73, replaces damaged 14]',39:'J?',41:'AB30 [figs?]',42:'D['}.get(n,g)
  if k=='HT27a' and g=='335':g='355? [335 in index]'
  if k=='KH11':g={25:'A626',28:'AB30 [figs?]',31:'AB131 [wine?]'}.get(n,g)
  if k=='HT12':g={21:'A626',24:'AB30 [figs?]'}.get(n,g)
  a.append([n,x,t,y,g])
 return {'id':k,'site':meta(k,'site'),'genre':v['support'],'lacuna_proxy':any(map(gap,w)),'source':loc or 'C047 LinearAInscriptions.js '+k,'copy_AB28_A301':meta(k,'copy_AB28_A301'),'copy_A520':meta(k,'copy_A520'),'copy_hits':meta(k,'copy_hits'),'hand_index':meta(k,'scribe'),'tokens':a,'override_notes':notes.get(k),'action':None,'role':None,'name':None,'alternative':'Unoriented record. Receipt, issue and stock readings require independent links.' if v['support']=='Tablet' else 'No directed transaction inferred.'}
def closure():
 rows=[];kut=[]; pool={}
 for k,v in d.items():
  w=v['words']; idx=[j for j,x in enumerate(w) if not sep(x)]
  if v['support']!='Tablet':continue
  ns=[j for j in idx if whole(w[j])]
  types=[j for j in idx if sign(w[j]) and len(w[j])>=2]
  pool[k]=([num(w[j])for j in ns],[w[j]for j in types])
  for ii,j in enumerate(idx):
   a=w[j]
   if j not in types and v['transliteratedWords'][j:j+1]!=['KU-RO']:continue
   t=idx[ii+1] if ii+1<len(idx)else None
   after=idx[ii+2] if ii+2<len(idx)else None
   miss=[]
   if j not in types:miss.append('unclear_label')
   if t not in ns:miss.append('no_immediate_clear_integer')
   if after!=None and (frac(w[after]) or w[after]=='≈'):miss.append('fraction_tail')
   if sum(h<j for h in ns)<2:miss.append('under_two_prior_integers')
   if any(gap(u)for u in w[:j]):miss.append('prior_gap')
   if any(frac(u)for u in w[:j]):miss.append('prior_fraction')
   if any(not(sep(u)or sign(u)or whole(u)or gap(u)or frac(u))for u in w[:j]):miss.append('other_boundary_or_mark')
   row=dict(id=k,site=meta(k,'site'),i=j,raw=a,label=v['transliteratedWords'][j],reason='|'.join(miss),slot='',multi_slot='',obs='',pred='',exact='',last='',previous='',maximum='',median='')
   if not miss:
    amounts=pool[k][0]; z=ns.index(t); b=amounts[:z];obs=amounts[z]
    row.update(slot=z,multi_slot=types.index(j),obs=obs,pred=sum(b),exact=int(sum(b)==obs),last=int(t==ns[-1]),previous=int(b[-1]==obs),maximum=int(max(b)==obs),median=int(statistics.median(b)==obs))
    rows.append(row)
   if a==K or row['label']=='KU-RO':kut.append(row)
 table('aggregate_positions.csv',rows);table('KU-RO.csv',kut)
 hit=Counter(x['raw']for x in rows if x['exact']); total=Counter(x['raw']for x in rows)
 rng=random.Random(4908); N=4999; null=[]
 groups=defaultdict(list)
 for r in rows:groups[r['id']].append((r['slot'],r['multi_slot']))
 for perm in ('amount','label'):
  h=[]
  for it in range(N):
   c=Counter()
   for k,test in groups.items():
    numbers,words=map(list,pool[k])
    rng.shuffle(numbers if perm=='amount' else words)
    for q,m in test:
     if numbers[q]==sum(numbers[:q]):c[words[m]]+=1
   h.append((c[K],max(c.values(),default=0)))
  null.append(dict(shuffle=perm,runs=N,at_least_KURO=(1+sum(a>=hit[K]for a,b in h))/(1+N),at_least_KURO_after_search=(1+sum(b>=hit[K]for a,b in h))/(1+N)))
 results={}
 for group,pred in [('all',lambda x:True),('KU-RO',lambda x:x['raw']==K),('non_KU-RO',lambda x:x['raw']!=K),('final',lambda x:x['last']),('final_non_KU-RO',lambda x:x['last'] and x['raw']!=K)]:
  t=[x for x in rows if pred(x)]
  results[group]=dict(n=len(t),faces=len({x['id']for x in t}),**{x:sum(v[x]for v in t) for x in ['exact','previous','maximum','median']})
 out=dict(ku_ro_all=len(kut),tested_types=len(total),hits=hit,by_group=results,null=null,ku_ro_pass=[x['id']for x in kut if x['exact']],ku_ro_miss=[x['id']for x in kut if x['exact']==0])
 dump('closure.json',out);return out
def generate():
 tt=defaultdict(list); glyphs=Counter(); words=defaultdict(Counter)
 with (here/'annotated.jsonl').open('w')as f:
  for k in d:
   v=annotate(k); f.write(json.dumps(v,ensure_ascii=False)+'\n')
   for key in [('ALL','ALL','ALL'),(v['site'],'ALL','ALL'),('ALL',v['genre'],'ALL'),('ALL','ALL',str(v['lacuna_proxy'])),(v['site'],v['genre'],str(v['lacuna_proxy']))]:tt[key].append(v)
   for j,x,t,y,g in v['tokens']:
    glyphs.update(x);words[x][t or '?']+=1
 tab=[]
 for key,z in tt.items():
  count=defaultdict(Counter)
  for v in z:
   for j,x,t,y,g in v['tokens']:
    count[y][x]+=1
  for y,c in count.items():tab.append(dict(site=key[0],genre=key[1],lacuna_proxy=key[2],indexed_records=len(z),category=y,occurrences=sum(c.values()),types=len(c),new_lexical_meanings=0,roles=0))
 table('coverage.csv',tab)
 dump('signary.json',{c:[f'U+{ord(c):05X}',ud.name(c,'unassigned or special'),n,words[c]] for c,n in sorted(glyphs.items())})
 dump('lexicon_grammar.json',dict(version='049.5',conventional_icon_proxies=icons,structural=labels,exact_formula_proxies=templates,new_sound_values={},new_content_words={},roles={},secure_names={},rule='See PRE08. Structural evaluation uses original C047 index. No imputation inside a gap.',columns=['zero-based position','indexed Unicode','index alias (including speculative values)','class','minimal interpretation or ?']))
 print(json.dumps(closure(),ensure_ascii=False))
if __name__=='__main__':
 if len(sys.argv)>1:print(json.dumps(annotate(sys.argv[1]),ensure_ascii=False,indent=1))
 else:generate()
