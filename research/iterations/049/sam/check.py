"""Print the inherited labels, codepoints and sign names without altering the index."""
import hashlib
import json
from pathlib import Path
import sys
import unicodedata

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != '9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b':
    raise ValueError("Expected the campaign discovery snapshot.")
row = json.loads(raw)['SAMWa1']
if row['transliteratedWords'] != ['JA-SA','SA-RA','TE','10','¹⁄₁₆'] or row['words'] != ['𐘱𐘞','𐘞𐘴','𐘃','𐄐','𐝇']:
    raise ValueError('Different SAMWa1 record')
for label,word in zip(row['transliteratedWords'],row['words']):
    print(label, ' + '.join('U+%04X %s'%(ord(c),unicodedata.name(c)) for c in word), sep='\t')
