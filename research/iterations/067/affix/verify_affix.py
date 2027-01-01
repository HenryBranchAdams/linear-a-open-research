"""C067 terminal and accounting tests. No network or untracked source needed."""
import json
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import screen
import endings
import links
import substitute
import accounts
import kh
HERE=Path(__file__).resolve().parent


def verify():
    def check(filename,func):
        obj=json.loads((HERE/(filename+'.json')).read_text())
        assert obj==json.loads(json.dumps(func()))
        return obj
    x=check('screen',screen.study)
    independent=[r for r in x['matches'] if not r['face'].startswith('ZA10')]
    assert [len(independent),sum(r['broad'] for r in independent),sum(r['narrow'] for r in independent)]==[14,11,4]
    assert [sum(r['compared']['same_length'][i] for r in independent) for i in range(3)]==[25,22,6]
    y=check('endings',endings.run)
    # Independently multiply all-success probabilities of the three length pools.
    p=Q(1,21)*Q(4,18)*Q(2,6)*Q(1,5)
    assert Q(y['zakros']['ranked'][endings.TARGET]['p'])==p==Q(2,2835)
    assert Q(y['zakros']['family_upper_4'])==2*p
    z=check('links',links.run)
    assert [len(z['direct']),len(z['one_item'])]==[5,8]
    assert [len(z['raw']['hits']),z['raw']['tests'],z['raw']['hits_20'],z['raw']['at_20']]==[27,588,2,5]
    w=check('substitute',substitute.run)
    assert [len(w['changes']),sum(r['length']>=4 for r in w['changes'])]==[39,5]
    assert [w[k]['hits'] for k in ('sigla','sigla_with_damage')]==[4,4]
    assert Q(w['sigla']['tail'])==Q(1,1530)
    assert sum(len(r['seen']) for r in w['site_tablets']['sites'].values())==1
    h=check("kh",kh.run)
    assert len(h["changes"])==1
    assert h["controls"]["4_including_left_loss"]["matching"]==["KH16"]
    assert h["controls"]["4_intact"]["hits"]==0
    accounts.verify()
    print('C067 SE audit passed. 14 transfer rows, 39 final substitutions, paired scope and any-site controls.')


if __name__=='__main__':
    verify()
