"""A matrix is distinct from a person and from an application of a stamp."""
from collections import Counter,defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import json
import re
from kh import R,csvtext
from za import sigla
from stampcheck import Tests,replay

# Each numerical-looking matrix ID is a label. No subtraction of labels.
# Names prefixed L refer to Levi inventory numbers, the others CMS II,6.
CARRIERS={
    'S':('HTWeWc3020','630',('115',),'*188-DU'),
    'T':('HTWc3016','630',('21','21'),'KA-KU-PA'),
    'B':('HTWa1021bis','631',('21','L20','L47'),''),
    'R':('HTWc3017','625',('21',)*5,'QA-KU-RE DI-*306'),
    'H':('HTWc3024','21F',('21',)*6,'A-RA-TU-ME')}
A629='𐜝'
A624='𐜙'


def catalogue(out):
    objs={}
    for d in sigla():
        raw=d['document_face']
        if not raw.startswith(('HT Wa ','HT Wc ')):
            continue
        k=re.sub(r'-latus|[abαβγδ]$','',re.sub(r'[ <>]','',raw))
        k=k.replace('HTWc3020','HTWeWc3020').replace('HTWc3022','HTWc3022(?)')
        m=re.search(r'CMS II,6 no\. (\d+)',d['metadata_text'])
        n=re.search(r'Seal impressions: (\d+)',d['metadata_text'])
        rec=(m[1] if m else '',n[1] if n else '')
        assert k in R
        assert objs.setdefault(k,rec)==rec
    assert len(objs)==151
    ledger=[]
    for k,(m,n) in sorted(objs.items()):
        r=R[k]
        seq=' '.join(str(s) for _,_,s,c,_ in r['tokens'] if c!='delimiter')
        ledger.append([k,m,n,r['genre'],r['hand_index'],seq])
    (out/'catalogue.csv').write_text(csvtext(
        ('object','sigla_CMS_II6','sigla_impressions','reader_genre','reader_hand','indexed'),ledger))
    assert objs['HTWa1147']==('142','1')
    assert 'HTWc3024' not in objs and 'HTWa1947' not in R
    for tag,(k,_,dies,_) in CARRIERS.items():
        if tag!='H':
            assert objs[k]==(dies[0],str(len(dies)))
    assert [s for _,t,s,c,n in R['HTWc3024']['tokens'] if c!='delimiter']==['A-RA-TU-ME','*21F','6']
    # Distinguish assignments by site and graphic token. Handle all gaps as such.
    pair_ids={}
    rows=[]
    for k,r in R.items():
        ts=[t for t in r['tokens'] if t[3]!='delimiter']
        for j,(i,t,s,c,n) in enumerate(ts):
            if '𐝫' not in t and t in (A629,A624) and j+1<len(ts):
                v=ts[j+1][1]
                if {v,t}=={A629,A624}:
                    assert k not in pair_ids
                    pair_ids[k]='forward' if t==A629 else 'reverse'
            if A629 in t or A624 in t or '*316' in str(s):
                rows.append([k,i,t,s,c,' '.join(str(u[2]) for u in ts[j+1:j+3])])
    assert pair_ids=={v[0]:('reverse' if t=='R' else 'forward') for t,v in CARRIERS.items() if t!='H'}
    (out/'components.csv').write_text(csvtext(('record','index','encoded','reading','kind','next'),rows))
    summary=[]
    for m in sorted(set(x[1] for x in ledger)):
        pool=[x for x in ledger if x[1]==m]
        q=[x for x in pool if x[3]=='Roundel']
        z=[x for x in pool if x[3]!='Roundel']
        common={s for x in q for s in x[5].split()}&{s for x in z for s in x[5].split()}
        summary.append([m,len(z),len(q),len({x[5] for x in z}),len({x[5] for x in q}),
                        ' '.join(sorted(common))])
    (out/'matrices.csv').write_text(csvtext(
        ('CMS_II6','other_objects','roundels','other_strings','roundel_strings','intersection'),summary))


def predictions(out):
    # "0" below means omission of a written figure. It is never a shipment size.
    ledger=[]
    for t,b in product((0,2),(0,3)):
        face={'S':0,'T':t,'B':b,'R':0,'H':6}
        for scope,pool in [('ordered','ST'),('merged','STB'),('both_orders','STBR'),
                           ('measured_control','H')]:
            for model in ('effective','distinct','different_dies_only','bar_only','always','silent'):
                for code in pool:
                    k,sign,dies,label=CARRIERS[code]
                    f=len(dies)
                    d=len(set(dies))
                    pred={'effective':f if f>1 else 0,'distinct':d if d>1 else 0,
                          'different_dies_only':f if d>1 else 0,'bar_only':f if code=='B' else 0,
                          'always':f,'silent':0}[model]
                    ledger.append([t,b,scope,model,k,sign,label,' '.join(dies),f,d,
                                   face[code],pred,int(face[code]==pred)])
    (out/'calls.csv').write_text(csvtext(('T_strokes','B_strokes','scope','rule','object','whole_form',
        'opposite_group','dies','impressions','different_dies','face','predicted','match'),ledger))
    score=defaultdict(list)
    for t,b,scope,model,*tail in ledger:
        score[t,b,scope,model].append(tail[-1])
    (out/'scores.csv').write_text(csvtext(('T','B','scope','rule','matches','n'),
        ([*key,sum(vals),len(vals)] for key,vals in score.items())))
    assert sum(score[2,3,'merged','effective'])==3
    assert sum(score[2,3,'both_orders','effective'])==3
    assert sum(score[0,3,'merged','bar_only'])==3


def assignments(out):
    rows=[]
    for hidden in (0,1):
        stamps={tag:dies+('21',)*hidden if tag=='H' else dies
                for tag,(key,sg,dies,label) in CARRIERS.items()}
        for target in CARRIERS:
            others=[t for t in CARRIERS if t!=target]
            for size in range(2,len(others)+1):
                for part in combinations(others,size):
                    a=Counter(d for t in part for d in stamps[t])
                    b=Counter(stamps[target])
                    equal=a.total()==b.total()
                    tags=set(part)|{target}
                    subjects={CARRIERS[t][1] for t in tags}
                    same_mark=len(subjects)==1
                    merged=len(subjects-{'630','631'})==0 or same_mark
                    relaxed='H' not in tags
                    # At equal size each matching stamp can stay and the others
                    # must move, so the lower bound equals the attainable cost.
                    substitutions=(a-b).total() if equal else ''
                    rows.append([hidden,target,''.join(part),a.total(),b.total(),int(equal),
                        int(same_mark),int(merged),int(relaxed),int(set(a)<=set(b)),
                        int(set(a)==set(b)),int(a==b),substitutions])
    assert len(rows)==110
    (out/'sums.csv').write_text(csvtext(('H_covered_included','target','components','source_total',
        'target_total','equal','exact_subject','merge_630_631','also_reverse','all_source_dies',
        'same_die_set','same_multiplicity','fewest_substitutions'),rows))
    # Attribution from the excavation group alone. The bar is assigned
    # to the 57a soil group. The occurrence of a shared seal is not an
    # independent reason to place the two roundels there.
    candidates=[3001,3003,3004,3006,3008,3011,3012,3013,3014,3015,3016,3017]
    contexts=[]
    for a,b in combinations(candidates,2):
        group={a,b}
        contexts.append([a,b,int(3016 in group),int(3017 in group)])
    assert Counter(x+y for _,_,x,y in contexts)=={0:45,1:20,2:1}
    (out/'contexts.csv').write_text(csvtext(('57a_first','57a_second','T_in_57a','R_in_57a'),contexts))
    # In a three-to-three pairing, all six permutations are genuine event
    # assignments even when two impressions issue from the same matrix.
    source=CARRIERS['T'][2]+CARRIERS['S'][2]
    target=CARRIERS['B'][2]
    assignments=[]
    for perm in permutations(range(3)):
        cost=sum(source[i]!=target[perm[i]] for i in range(3))
        assignments.append([' '.join(str(x+1) for x in perm),cost])
    assert Counter(z for _,z in assignments)=={2:4,3:2}
    (out/'events.csv').write_text(csvtext(('target_for_each_TTS','changed_applications'),assignments))
    # People are latent, so enumerate equality patterns instead of names.
    # A,B,C,D are handlers of CMS 21, CMS 115, Levi 20 and Levi 47.
    roles=[]
    for actors in product(range(1,5),repeat=4):
        if any(x>1+max(actors[:i],default=0) for i,x in enumerate(actors)):
            continue
        a,b,c,d=actors
        before=[a,a,b]
        after=[a,c,d]
        roles.append([a,b,c,d,len(set(actors)),int(set(before)<=set(after)),
                      int(set(before)==set(after)),int(Counter(before)==Counter(after))])
    assert len(roles)==15
    (out/'holders.csv').write_text(csvtext(('CMS21','CMS115','Levi20','Levi47',
            'distinct_people','inputs_retained','same_people','same_multiplicity'),roles))


def run(out):
    s=Tests(out,'A B C D E F G X Y Z J K L H Q N V W U')
    catalogue(out)
    predictions(out)
    assignments(out)
    # Q is a sign merger, N a permission to read the inverse as equivalent.
    # Y and Z denote independent acceptance of the ambiguous strokes.
    tf=lambda v:f'(or (= {v} 0) (= {v} 1))'
    flags={'binary_'+v:tf(v) for v in 'QNYZ'}
    flags.update({'stamp_single':'(= E 1)','stamp_double':'(= F 2)','stamp_bar':'(= G 3)'})
    s.check('triplet',flags)
    s.pair('additive_stamps',flags,'(= G (+ E F))',True,False)
    s.pair('same_form_after_merger',flags,'(= Q 1)')
    s.pair('double_numeral',flags,'(= Y 1)')
    s.pair('bar_numeral',flags,'(= Z 1)')
    # One observed written count is masked, testing the content of the proposed
    # law. No human count of stroke groups enters the stamp fields.
    model=flags|{'pair_writes_count_at_two':'(= (* 2 Y) F)',
                 'bar_writes_if_merged':'(=> (= Q 1) (= (* 3 Z) G))',
                 'reversed_stamp_count':'(= U 5)',
                 'reversed_no_count':'(= V 0)',
                 'reversed_in_scope':'(=> (= N 1) (= V U))'}
    s.check('rule',model)
    s.pair('need_T',model,'(= Y 1)',True,False)
    s.pair('require_B_if_merged',model,'(=> (= Q 1) (= Z 1))',True,False)
    s.pair('may_omit_B_if_distinct',model,'(= Z 0)')
    s.pair('reverse',model,'(= N 1)',False,True)
    # A permutation to target applications in positions 1=CMS21, 2=L20, 3=L47.
    # Only T1,T2 can stay on the original die. S has CMS115, absent in target.
    assign={'to_'+v:f'(or (= {v} 1) (= {v} 2) (= {v} 3))' for v in 'JKL'}
    assign.update({'one_per_target':'(and (not (= J K)) (not (= J L)) (not (= K L)))',
                   'T1_retained':'(= E (ite (= J 1) 1 0))',
                   'T2_retained':'(= F (ite (= K 1) 1 0))',
                   'S_absent':'(= G 0)','changes':'(= H (- 3 (+ E F G)))'})
    s.check('stamp_assignment',assign)
    s.pair('exact_stamps',assign,'(= H 0)',False,True)
    s.pair('minimum',assign,'(>= H 2)',True,False)
    s.pair('attain_minimum',assign,'(= H 2)')
    # Relax one observation. If the singleton's matrix actually equals L20,
    # one replacement is still required under the two known CMS21 impressions.
    alias={k:v for k,v in assign.items() if k!='S_absent'}|{'S_to_L20':'(= G (ite (= L 2) 1 0))'}
    s.check('alias',alias)
    s.pair('alias_minimum',alias,'(>= H 1)',True,False)
    s.pair('alias_attain',alias,'(= H 1)')
    # Hidden applications required to conserve each matrix exactly. E,F
    # are missing L20,L47 on the inputs. G,H are missing 21,115 on the bar.
    # Matching additions to both sides can be dropped when minimizing.
    hidden={'hidden_nonnegative':'(and (>= E 0) (>= F 0) (>= G 0) (>= H 0))',
        'Levi20':'(= E 1)','Levi47':'(= F 1)','CMS21':'(= (+ 1 G) 2)','CMS115':'(= H 1)',
        'minimal_added':'(= X (+ E F G H))','bar_gross':'(= V (+ 3 G H))'}
    s.check('hidden',hidden)
    s.pair('four_hidden',hidden,'(= X 4)',True,False)
    s.pair('gross_three',hidden,'(= V 3)',False,True)
    domain={f'actor_{v}':f'(or (= {v} 1) (= {v} 2) (= {v} 3) (= {v} 4))' for v in 'ABCD'}
    # Same multiset of handlers after cancelling one common CMS21 occurrence.
    matched='(or (and (= A C) (= B D)) (and (= A D) (= B C)))'
    exclusive='(and '+' '.join(f'(not (= {v} {w}))' for v,w in combinations('ABCD',2))+')'
    s.check('actors',domain)
    s.pair('same_people',domain,matched)
    unique=domain|{'exclusive_die':exclusive}
    s.check('exclusive',unique)
    s.pair('same_if_exclusive',unique,matched,False,True)
    same=domain|{'same_handlers':matched}
    s.check('same',same)
    s.pair('existing_handlers_only',same,
           '(and (or (= C A) (= C B)) (or (= D A) (= D B)))',True,False)
    s.pair('one_handler',same,'(= A B)')
    s.pair('new_third',same,'(and (not (= C A)) (not (= C B)))',False,True)
    # Signed histories for the putative bar. X opening, U closing, W flow.
    ledger=same|{'input_1':'(= E 1)','input_2':'(= F 2)','rollup':'(= G (+ E F))',
        'stock_before':'(= X 3)','physical_control':'(= V 3)','concordant':'(= G V)',
        'one_way':'(or (= W 0) (= W G) (= W (- G)))','change':'(= U (+ X W))'}
    s.check('ledger',ledger)
    for val in (0,3,6):
        s.pair('closing_'+str(val),ledger,f'(= U {val})')
    # Same stamp and gross count do not meet the independent subject
    # and effective-number requirements for a proposed 3016+3017 -> 3024.
    count={'T_two':'(= E 2)','R_five':'(= F 5)','H_initial':'(= G 7)',
           'H_covered':'(= H 1)','H_written':'(= W 6)','visible':'(= V (- G H))'}
    s.check('same_matrix',count)
    s.pair('gross_comparison',count,'(= G (+ E F))',True,False)
    s.pair('written_comparison',count,'(= W (+ E F))',False,True)
    s.pair('visible_comparison',count,'(= V (+ E F))',False,True)
    s.pair('after_deduction',count,'(= V (- (+ E F) H))',True,False)
    # Strong continuity of source *types*, irrespective of multiplicity.
    # The observed subjects below are categorical identities. Projection to
    # a shared underlying item may be tested by removing distinctness.
    labels={'unmerged':'(not (= A B))','ordered_S_and_T':'(= E A)','bar_B':'(= F B)'}
    s.check('labels',labels)
    s.pair('item_identity',labels,'(= E F)',False,True)
    s.pair('item_if_relaxed',{k:v for k,v in labels.items() if k!='unmerged'},'(= E F)')
    s.save()


if __name__=='__main__':
    replay('die112',run)
