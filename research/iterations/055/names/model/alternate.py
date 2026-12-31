"""Read word-layer segmentation of Navarre-AI/linear-a from the project's 045 backup."""
import unicodedata,json,csv,hashlib,re,sys
from pathlib import Path
# Reuse the model without launching the challenge suite.
from core import Model, chosen, ROOT, syll, glyph, summary, fmt, mapped
src=Path(sys.argv[1])
print('sha256',hashlib.sha256(src.read_bytes()).hexdigest())
words=json.loads(src.read_text())
nextglyph={}
for k,v in glyph.items():nextglyph[unicodedata.normalize('NFKC',k)]=v
nextglyph['PA3']=nextglyph['*56']
def encode(w):
    fields=unicodedata.normalize('NFKC',w.upper()).split('-')
    if len(fields) not in (3,4) or not all(re.fullmatch(r'\*?[A-Z0-9]+',s) for s in fields):return
    return ''.join(nextglyph.setdefault(s,chr(0xe000+len(nextglyph))) for s in fields)
for mode in ['sigla','all']:
    D={}
    for k,v in words.items():
        if mode!='all' and v.get('word_source')!=mode:continue
        for word in v.get('words',[]):
            g=encode(word)
            if g:D.setdefault(g,[]).append(k)
    s=Model(D).solve(chosen)
    print(mode,len(D),summary(s))
    for d in s[:5]:print([(fmt(mapped(d,t)),D[mapped(d,t)]) for t in chosen])
