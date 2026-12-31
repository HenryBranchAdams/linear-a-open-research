"""Replay C061 challenge with no download or reader cache."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rates
import scope
import screen


def independent():
    raw = screen.screen()
    assert len(raw['cues']) == 37 and len(raw['kiro']) == 16
    assert sum(bool(r[-1]) for r in raw['cues']) == 20
    assert [r[0] for r in raw['repeats'] if len(r[3])>=2] == ['HT118','HT123+124a']
    assert [r[0] for r in raw['across'] if len(r[5])>=2] == ['HT116b','HT123+124b']
    assert raw['sign_template'] == ['HT34']
    assert raw['boundaries']['controls'] == [196,55,8,3,5]
    assert raw['drop_erased']['controls'] == [197,55,8,3,5]
    answers = dict(screen=raw, scopes=scope.complete(), comparisons=scope.comparisons(),
                   rates=rates.audit())
    return ''.join(json.dumps({k:v},ensure_ascii=False,default=str)+'\n'
                   for group, values in answers.items() for k,v in
                   ((group+'.'+label,part) for label,part in values.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    if len(sys.argv)>1:
        if sys.argv[1:] == ['--emit']:
            print(independent(), end='')
            raise SystemExit(0)
        raise SystemExit('Run without arguments to check or --emit to print arithmetic and screens.')
    assert independent() == (HERE/'results.jsonl').read_text()
    subprocess.run([sys.executable,'-B',str(HERE/'crossface.py')],check=True)
    print('C061 review passed. 1,721 records, 1,296 signed scope cases, four rate branches.')
