"""Compare independently counted impressions with the actual Malia entries."""
from pathlib import Path
from kh import R,csvtext
from za import sigla
from stampcheck import Tests,replay

# Separately transcribed columns. Last field is a conservative numerical lower
# bound if the identified quantity is attached to this sign. It is not a
# restoration. Brackets preserve erosion or erasure in the source text.
# See MALIA.md, GORILA I pp.272–277 and V pp.75,280.
EDITIONS={
    ('MA4a',0):('TA A602','15','15',15),
    ('MA4a',3):('A603','120','120',120),
    ('MA4a',6):('A601','53','53',53),
    ('MA4a',9):('A600','30','30',30),
    ('MA4b',1):('AB180','[[137?]]','[[137?]]',100),
    ('MA6a',0):('A599','941?','941?',100),
    ('MA6a',3):('A602','35','45',45),
    ('MA6b',0):('AB180','620[','620[',600),
    ('MA6c',0):('A602','4[ ]','4[ ]',4),
    ('MA6c',3):('A599','87[','87[',80),
    ('MA6c',6):('A599','233[','233[',200),
    ('MA6d',0):('AB180','200[','200[',200),
    ('MAWc7',0):('AB180','','',None)}
PLAIN={'MA4b':100,'MA6b':600,'MA6d':200}


def inventory(out):
    docs=sigla()
    wc=next(d for d in docs if d['document_face']=='MA Wc 7')
    assert 'Seal impressions: 6' in wc['metadata_text']
    assert 'no. 170' in wc['metadata_text']
    assert R['MAWc7']['tokens'][0][1]=='𐙒'
    seen=set()
    rows=[]
    for k,r in R.items():
        ts=r['tokens']
        for i,t,y,c,n in ts:
            if not (set(t)&set('𐙒𐜃𐜄𐜅𐜆') or 'HIDE' in str(y)):
                continue
            following=ts[i+1] if i+1<len(ts) else ('','','','','')
            if (k,i) in EDITIONS:
                label,vol1,revision,bound=EDITIONS[k,i]
                seen.add((k,i))
            else:
                assert k in ('PH10','PH12a','PH13a','PH15b'),(k,i)
                label='Phaistos in-group'
                vol1=revision=''
                bound=None
            rows.append([k,i,t,y,following[2],following[3],label,vol1,revision,
                         '' if bound is None else bound])
            if label=='AB180' and k!='MAWc7':
                assert bound==PLAIN[k]
    assert seen==set(EDITIONS)
    assert len(rows)==17
    assert R['MA4b']['tokens'][2][2]=='123' and R['MA4b']['tokens'][4][2]=='160'
    assert R['MA6a']['tokens'][4][2]=='35'
    (out/'edition.csv').write_text(csvtext(('face','offset','reader_sign','reader_label',
        'next_token','next_class','class_V','volume_I','after_V','conditional_minimum'),rows))
    calls=[]
    for k,low in PLAIN.items():
        for theory,n in [('effective',6),('separate_dies',1),('secondary_count',5)]:
            calls.append([k,theory,n,low,'excluded' if n<low else 'open',
                          low-n,'erased' if k=='MA4b' else 'incomplete'])
    (out/'calls.csv').write_text(csvtext(('face','hypothesis','predicted','at_least',
        'given_link','minimum_other_units','preservation'),calls))


def run(out):
    s=Tests(out,'Q N D J R F P')
    inventory(out)
    base={'six_impressions':'(= N 6)','one_matrix':'(= D 1)','five_variant':'(= F 5)',
          'positive_quantity':'(> Q 0)'}
    s.check('base',base)
    for site,bound in PLAIN.items():
        obs=base|{site+'_high_place':f'(>= Q {bound})'}
        s.check(site,obs)
        for label,var in [('units','N'),('dies','D'),('alternative','F')]:
            s.pair(site+'_'+label,obs,f'(= Q {var})',False,True)
        # An explicitly economical distinction: one line equals one record,
        # or an additional unspecified amount is also included on that line.
        # R is the remainder unrelated to the named roundel, not zero by fiat.
        model=obs|{'presence':'(or (= J 0) (= J 1))','other':'(>= R 0)',
                   'aggregate':'(= Q (+ R (ite (= J 1) N 0)))'}
        s.check(site+'_sum',model)
        s.pair(site+'_included',model,'(= J 1)')
        s.pair(site+'_other_bound',model,f'(>= R {bound-6})',True,False)
        s.pair(site+'_bound_attainable',model,f'(= R {bound-6})')
    s.pair('no_binding_high_place',base,'(= Q N)')
    # Wc 12 is incomplete, but four surviving impressions suffice to test
    # the strong universal demand for a numeral on every multi-stamp object
    # only if neither writing face has been lost or carried an erased count.
    w12={'preserved_impressions':'(>= N 4)','no_visible_numeral':'(= P 0)'}
    s.check('MA12',w12)
    s.pair('MA12_visible_count',w12,'(=> (> N 1) (= P 1))',False,True)
    s.save()


if __name__=='__main__':
    replay('malia',run)
