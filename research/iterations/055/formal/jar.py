"""Use the longer jar hypothesis while refusing to use the nodule or either proposed PA-I-TO tablet."""
import csv,json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'names/model'))
from core import build,allrows,base,Model,se,it,da,ki,su,pa,summary,forced,show,fmt,mapped,name,syll
omit={'HT97','HT120','PHWa32','PHZb4'}
D=build(r for r in allrows if base(r['id']) not in omit)
known=[se,it,da,ki]
unit=su[:3];tail=('I','JA')
def classify(m,word,mode):
 pref,post=map(lambda l:mapped(m,l),[unit,tail])
 return word.startswith(pref) and ((mode=='any' and len(word)>=5) or
  (mode=='six' and len(word)==6) or
  (mode=='tail' and len(word)>=5 and word.endswith(post)) or
  (mode=='six_tail' and len(word)==6 and word.endswith(post)))
def test(mode,idx=D,labels=known):
 solutions=Model(idx).solve(labels);out=[]
 for m in solutions:
  for word in sorted(idx):
   if len(word)<5:continue
   d=m|dict(zip(unit,word[:3]))
   if any(k in m and m[k]!=v for k,v in d.items()) or len(d)!=len(set(d.values())):continue
   if classify(d,word,mode):out.append((d,word))
 return out
for mode in ['any','six','tail','six_tail']:
 sols=test(mode);print(mode,len(sols),summary([s for s,w in sols]),sorted(set(fmt(w) for s,w in sols)))
 if mode=='six_tail':
  for s,w in sols:
   print('4-sign query',fmt(mapped(s,su)),'3-sign query',fmt(mapped(s,tail)+w[3]),'witness',fmt(w))
   print('candidates',[(r['id'],r['signs']) for r in allrows if r['glyphs'] in [mapped(s,su),mapped(s,tail)+w[3]]])
  print('remove jar',len(test(mode,idx=build(r for r in allrows if base(r['id']) not in omit|{'HTZb158'}))))
for omitone in known:
 # Keep the two symbols from I-JA represented among the selected targets.
 print('minus','-'.join(omitone))
 labs=[a for a in known if a!=omitone]
 sols=test('six_tail',labels=labs)
 print(len(sols),summary([s for s,w in sols]))
for omit_set,labels in [(omit|{'PRZa1'},[da,it,ki]),(omit|{'PRZa1','HT117'},[da,it])]:
 alt=build(r for r in allrows if base(r['id']) not in omit_set)
 for mode in ['tail','six_tail']:
  sols=test(mode,idx=alt,labels=labels)
  print('full objects out',sorted(omit_set),[list(t) for t in labels],mode,len(sols),summary([s for s,w in sols]))
  print('outputs',[(fmt(mapped(s,su)),fmt(w)) for s,w in sols][:6])
