"""Run the registered HT and Zakros checks from the stored measurement tables."""
from pathlib import Path
from hashlib import sha256
import json
import alignment
import grain
import limbs
import marks
import pi
import signs
import zakros

HERE=Path(__file__).resolve().parent


def check():
    assert __debug__
    for name,output in [
        ('alignment',alignment.run()),
        ('limb_scores',list(limbs.run())),
        ('shape_scores',marks.score()),
        ('sign_scores',list(signs.score())),
        ('pi_results',pi.run())
    ]:
        assert json.loads(json.dumps(output))==json.loads((HERE/(name+'.json')).read_text())
    rows=json.loads((HERE/'mask_loss.json').read_text())
    assert [(x['k'],x['n'],len(x['absent']),x['hits'],len(x['correct_pi']),
             len(x['false_pi']),x['target'],x['ranking'][1][1]) for x in rows]==[
             (1,268,17,12,1,4,'TA','PI'), (2,268,17,20,0,6,'TA','PI')]
    assert sha256((HERE/'references.json').read_bytes()).hexdigest()=='0caf8f846cc2e43a55af19e8d790b4c20a3cb65c2f4ae29f837e773de15652c4'
    d=json.loads((HERE/'limbs.json').read_text())
    m=json.loads((HERE/'distances.json').read_text())
    assert [v['sha256'] for v in m]==[v['sha256'] for v in d[:22]]
    assert min((v['symmetric'][16],v['id']) for v in d[22:])[1]=='ZA 21a#2'
    assert m[15]['symmetric'][16]>min(v['symmetric'][16] for v in d[22:])
    print('HT drawings, order, 30 non-HT controls and 321 ZA sign controls verified')
    grain.verify()
    zakros.verify()


if __name__=='__main__':
    check()
