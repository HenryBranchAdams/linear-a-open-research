"""Compare a matched-edge scan in the previously curated 50-sign subset of DĀMOS.
The previous project file is optional: run python b_control.py /path/to/comparison/index.json
"""
import collections
import hashlib
import itertools
import json
from pathlib import Path
import sys
file = Path(sys.argv[1]) if len(sys.argv)>1 else Path('b/iterations/049/comparison/index.json')
raw = file.read_bytes()
index = json.loads(raw)
print('Input digest',hashlib.sha256(raw).hexdigest())
print(index['attribution']['attribution'],index['attribution']['license'])
data = index['data']
for code in ('KN','PY','pooled'):
    source = (data['KN'] | data['PY']) if code=='pooled' else data[code]
    strings = sorted(tuple(t.split('-')) for t in source)
    windows = collections.defaultdict(list)
    for t in strings:
        for i in range(2,len(t)-3):
            windows[t[i:i+2]].append(t)
    print(code,'types',len(strings),'at least six',sum(len(w)>=6 for w in strings),
          'windows',sum(map(len,windows.values())),'highest recurrence',max(map(len,windows.values())))
    for t,u in itertools.combinations(strings,2):
        if min(len(t),len(u))>=5 and t[:2]==u[:2] and t[-2:]==u[-2:]:
            print('-'.join(t),'-'.join(u))
