"""Look for an explicit cross-reference on the local tablet."""
from pathlib import Path
import sys
from kh import R,HERE,csvtext
from za import S,GAP,sigla


def data():
    found=[]
    for k in ('ZA1a','ZA1b'):
        for i,t,y,c,n in R[k]['tokens']:
            if c=='delimiter':
                continue
            hits=[s for s in ('A-TI-KA','A-DU','KO','A-DU-KO') if s==y]
            common=[S[j:j+2] for j in range(len(S)-1) if S[j:j+2] in t]
            two=c=='integer' and str(y)=='2'
            # The alternative stamp count and doubtful terminal kept distinct.
            four=c=='integer' and str(y)=='4'
            mark='fraction' if c=='fraction_group' else y
            found.append([k,i,mark,c,' '.join(hits),' '.join(common),int(two),int(four)])
    assert [str(y) for _,_,y,c,*_ in found if c=='integer']==['42','5','47']
    assert all(not any(h[4:]) for h in found)
    other=[s['form'] for d in sigla() if d['document_face'] in ('ZA 1a','ZA 1b')
           for s in d['sequences']]
    assert other==['KI-RE-ZA','E-MI-[?]',']RO']
    return csvtext(('face','index','reading','class','exact','pair','two','four'),found)


if __name__=='__main__':
    assert __debug__
    p=HERE/'counterpart.csv'
    if sys.argv[1:]==['--regenerate']:
        p.write_text(data())
    else:
        assert not sys.argv[1:] and data()==p.read_text()
        print('ZA 1 and ZA Wc 2 explicit-pair test verified.')
