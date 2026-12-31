"""Create opaque KN document evidence from the pinned DĀMOS v2 extraction.

Derived evidence CC BY-NC-SA 4.0. No transcription is copied into the repo.
Reproduce with: python3 -B mask.py damos-corpus.json NEW_DIRECTORY
"""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

PIN = 'eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2'
SALT = 'kn062.flocks.v1.sort.84751'
CREDIT = ('Derived from DAMOS — Database of Mycenaean at Oslo (F. Aurora, University of Oslo), '
          'https://damos.hf.uio.no, pyaegean v2, 2026-06-11. Opaque token and register coding, '
          'metadata split and uncertainty flags added. CC BY-NC-SA 4.0 '
          'https://creativecommons.org/licenses/by-nc-sa/4.0/')
GROUPS = ('Da','Db','Dc','Dd','De','Df','Dg','Dk','Ak')
ITEMS = {'OVIS:m','OVIS:f','OVIS','OVIS:','OVIS:x','MUL','VIR','LANA','TA','DA'}
UNITS = {'M','T'}
SIGNS = {'word':'W', 'item':'I', 'unit':'U'}


def checksum(blob):
    return sha256(blob).hexdigest()


def order(key, x):
    return checksum((SALT+':'+key+':'+str(x)).encode())


def label(key, x):
    return key+order(key,x)[:8]


def group(row):
    return (row['series'] or '')+(row['subseries'] or '')


def selected(path):
    blob = path.read_bytes()
    assert checksum(blob)==PIN
    rows = [r for r in json.loads(blob)['documents'] if r['site']=='Knossos' and group(r) in GROUPS]
    assert len(rows)==583 and len({r['heading_short'] for r in rows})==len(rows)
    assert all(r['support']=='tablet' for r in rows)
    return rows


def split(rows):
    # All DĀMOS joins including tentative ones attach to the same registry head.
    # Fail closed on any repeated piece instead of sending its copies across folds.
    seen = {}
    groups = defaultdict(list)
    for r in rows:
        identity = r['id']
        parts = [r['heading_short'].split()[-1]]+re.findall(r'[0-9]{3,}', r['joins'] or '')
        coords = [('KN',p) for p in parts]
        if r['inventory']:
            coords.append(('museum',r['museum'],r['inventory']))
        if r['trismegistos']:
            coords.append(('TM',r['trismegistos']))
        for c in coords:
            assert seen.setdefault(c,identity)==identity, (identity,c)
        groups[group(r)].append(identity)
    dev = set()
    for g, ids in groups.items():
        dev.update(sorted(ids, key=lambda x:order('fold',x))[:(2*len(ids)+1)//3])
    return dev


def tokens(row, key, audit):
    """Keep ordinal x in masked output. Expanded text positions go only to audit."""
    erased, inserted = False, False
    lines = []
    for ln, line in enumerate((row['content'] or '').splitlines(),1):
        mark = re.match(r'^\s*(\.[ABCab0-9]+[ab]?|lat\. (?:inf|sup)\.|v\.[→↓]?)(?=\s|$)',line)
        name = mark.group(1) if mark else ''
        offset = mark.end() if mark else 0
        out = []
        lines.append(dict(line=name,tokens=out))
        for part in re.finditer(r'\S+',line[offset:]):
            orig = part.group()
            s = re.sub(r'</?em>', '', orig)
            x = part.start()+offset
            flags = set()
            if '̣' in s or '?' in s:
                flags.add('uncertain')
            if '⟦' in s:
                erased = True
            if erased:
                flags.add('erased')
            if inserted or "'" in s:
                flags.add('inserted')
            if s.count("'")%2:
                inserted = not inserted
            if '⟧' in s:
                erased = False
            if '<' in s or '>' in s or re.search(r'\[[^][]+\]',s):
                flags.add('restored')
            if any(c in s for c in '[]⌞⌟'):
                flags.add('broken')
            if '•' in s or '~' in s:
                flags.add('trace')
            u = re.sub("[̣?'⟦⟧<>⌞⌟]",'',s)
            val = u.replace('[','').replace(']','')
            if val in ('OVIS:x','OVIS:') or val.startswith('-') or val.endswith('-'):
                flags.add('uncertain')

            def add(kind, value):
                q = len(out)
                out.append(dict(t=kind,v=value,x=q,flags=sorted(flags)))
                audit.append([label('D',row['id']),ln,q,x])
            if not u:
                if '?' in s:
                    add('trace','?')
                elif '⌟' in s:
                    add('gap','edge')
                continue
            if not val:
                add('gap',u)
                continue
            if u.startswith((']', '[')):
                add('gap',u[0])
            if val.isdecimal():
                add('number',int(val))
            elif val in ('vac.','vacat'):
                add('vacat','blank')
            elif val in ('vest.','vestigia') or not val.strip('~•'):
                add('trace','trace')
            elif val in ('inf.','sup.','mut.'):
                if val=='mut.':
                    add('gap','margin')
            elif val in ('graffito','X'):
                add('mark',label('M',val))
            elif val in (',','/','//',',/'):
                for c in val:
                    add('divider',c)
            else:
                kind = 'unit' if val in UNITS else 'item' if val in ITEMS else 'word'
                code = label(SIGNS[kind],val)
                assert key.setdefault(code,val)==val
                assert not re.search('[A-Z]',val) or kind!='word', val
                add(kind,code)
            if u.endswith(('[',']')):
                add('gap',u[-1])
    assert not erased and not inserted, row['id']
    return lines


def write(dest, obj):
    dest.write_text(json.dumps(obj, ensure_ascii=False,separators=(',',':'))+'\n')


def prepare(rows):
    dev = split(rows)
    documents, refs, symbols, audit = [], {}, {}, []
    for r in sorted(rows,key=lambda r:order('mixed',r['id'])):
        rid = label('D',r['id'])
        assert rid not in refs
        fold = 'development' if r['id'] in dev else 'test'
        refs[rid] = dict(id=r['id'],heading=r['heading_short'],group=group(r),fold=fold)
        hand = label('H',r['scribe']) if r['scribe'] else None
        place = label('P',r['find_area']) if r['find_area'] else None
        documents.append(dict(id=rid,hand=hand,place=place,lines=tokens(r,symbols,audit)))
    files = {fold:dict(schema=1, attribution=CREDIT, documents=[
        doc for doc in documents if refs[doc['id']]['fold']==fold])
        for fold in ('development','test')}
    files['key'] = dict(attribution=CREDIT,documents=refs,symbols=symbols)
    files['positions'] = dict(attribution=CREDIT,positions=audit)
    return files


if __name__=='__main__':
    src, dest = map(Path,sys.argv[1:])
    files = prepare(selected(src))
    dest.mkdir(parents=True, exist_ok=False)
    for key, item in files.items():
        path = dest/(key+'.json')
        write(path,item)
        print(key, len(item.get('documents',[])), checksum(path.read_bytes()))
