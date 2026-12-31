"""Check the complementary A types with a Knossos transfer source."""
import json
import numpy as np
import test as t
def go():
    trained=set(t.K+t.P)
    corpus=[w for w in t.A if w not in trained]
    prev=json.loads((t.ROOT/'recheck.json').read_text())['sample']['A']
    known=list(map(t.code,prev))
    hold=[w for w in corpus if w not in known]
    assert len(corpus)==250 and len(hold)==148 and not set(known)&set(hold)
    p,x,y=t.events(hold);local=t.model(known)[p,x,y]
    t.B=9999
    keys=t.perms(corpus,True,t.rng(111))
    kk=np.pad(keys,((0,0),(0,1)),constant_values=t.N)
    def predict(src):
        s=t.model(src)[p,kk[:,x],kk[:,y]]
        return (np.log2(.75*local[None,:]+.25*s)-np.log2(local[None,:])).mean(axis=1)
    kn=predict(t.K);py=predict(t.P)
    z={'n':len(hold),'signs':len(p),'lengths':t.hist(hold),'target_bits':-np.log2(local).mean(),
       'pylos':{'observed':float(py[0]),'expected':py[1:].mean()}}
    for q,values in [('knossos',kn),('contrast',kn-py)]:
        z[q]=t.summary(values,2)
        z[q]['charge36']=min(1.,z[q]['frac']*36)
    print(z)
    (t.ROOT/'heldout.json').write_text(json.dumps(z,indent=2)+'\n')
if __name__=='__main__':go()
