"""Stress tests of nominal geometry, placement and the diagnostic slot."""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction as Q
import sys
import json
import geometry
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'056'))
from cases import Study


def formal(out):
    g=geometry.run()
    # Weak necessary inequalities for all samples, rounding outwards.
    assert Q(g['exact_bound_low'])>Q(123,2)
    assert g['all']['gaps']['23'][0]>16 and g['all']['gaps']['38'][0]>37
    assert g['all']['ranges']['third_drift'][0]>4
    s=Study(out,'X W L R E B M H U V C N D A J T P K S Y')
    def test(k,obs,ok=True):
        s.test(k,obs,'sat' if ok else 'unsat',core=not ok)

    # Left origin x=0. X is the upper-left extremity of KH 16.
    # L and R are offsets of the two holes. The latter lies at the left
    # break in 16. E gives additional tolerance for the minimum displacement.
    holes=dict(left='(and (>= L 46) (<= L 50))',right='(and (>= R 47) (<= R 51))',
               placement='(= W (+ X R))',clearance='(>= (* 2 (+ X E)) 123)',
               uncertainty='(and (>= E 0) (<= E 3))')
    test('H_base',holes)
    test('H_same_hole',holes|dict(common='(= X L)'),False)
    test('H_two_holes',holes|dict(two='(> X L)'))
    test('H_cluster_8',holes|dict(span='(<= (- X L) 8)'),False)
    test('H_centered_left',holes|dict(center='(= W (* 2 L))'),False)
    test('H_centered_right',holes|dict(center='(= W (* 2 R))'),False)
    test('H_small_under_105',holes|dict(narrow='(< W 105)'),False)
    test('H_11_width',holes|dict(narrow='(= W 82)'),False)
    # Original clearance lower bounds are necessary, not sufficient.
    # This near-117 mm placement uses nominal 6 px/mm and zero rotation.
    test('H_nominal_wide',holes|dict(noerror='(= E 0)',place='(= X 68)',
         exact='(and (= L 48) (= R 49))',width='(= W 117)'))
    relaxed=holes|dict(uncertainty='(and (>= E 0) (<= E 14))')
    test('H_same_very_loose',relaxed|dict(common='(= X L)'))
    test('H_cluster_looser',holes|dict(span='(<= (- X L) 10)'))
    # At the minimum non-overlap translation, contact cannot last the height.
    for level,minimum in [(23,16),(38,37)]:
        obs=dict(gap=f'(>= B {minimum})',additional='(>= M 0)',trace='(and (>= E 0) (<= E 6))',
                 join='(<= (+ B M) (+ E 2))')
        test('G_continuous_'+str(level),obs,False)
        test('G_missing_'+str(level),obs|dict(join='(> (+ B M) (+ E 2))'))
    # Median line span differs by >4 mm on all sampled placements.
    # Require that both row offsets be inside a given band.
    for width in [1,2,3,5]:
        test('G_centres_'+str(width),dict(drift='(> (- V U) 4)',
                 top=f'(and (>= U (- {width})) (<= U {width}))',
                 third=f'(and (>= V (- {width})) (<= V {width}))'),width>2)

    # U-TA could be written on the previous line of an independent KH 9.
    # M = right extent of MI measured from left at 6 px/mm, 390-83.
    # H = additional required width for the two signs, including a 2 mm
    # leading separation and 1 mm edge, at the same nominal scale.
    carry=dict(size='(>= W 68)',mi='(= (* 6 M) 307)',two='(= (* 6 H) 104)',
               can='(>= W (+ M H))')
    test('U_room_open',carry)
    test('U_just_visible',carry|dict(minimum='(= W 68)'),False)
    test('U_just_visible_tighter',carry|dict(minimum='(= W 68)',two='(= (* 6 H) 96)'))
    test('U_central',carry|dict(center='(= W 96)'))
    test('U_as_little_as_69',carry|dict(width='(= W 69)'))

    # C=combined tablet with top rows aligned, N=ordinary immediate
    # quantity required, D=room to tuck it into KH 16.2. A=quantity
    # starts before I on KH 9.3, J=assign the .3 J on KH 16 to A624.
    domain={f'flag_{v}':f'(or (= {v} 0) (= {v} 1))' for v in 'CNDAJTPKSY'}
    common=domain|dict(right_margin='(= D 0)',left_margin='(= A 0)',
                       immediate='(=> (and (= C 1) (= N 1)) (or (= D 1) (= A 1)))',
                       different_rows='(=> (= C 1) (= J 0))')
    test('R_base',common)
    for join in (0,1):
        for norm in (0,1):
            test(f'R_joint_{join}_ordinary_{norm}',common|dict(join=f'(= C {join})',
                     norm=f'(= N {norm})'),not(join and norm))
    test('R_joint_normal_relax_space',common|dict(join='(= C 1)',norm='(= N 1)',right_margin='(= D 1)'))
    test('R_joint_normal_relax_alignment',common|dict(join='(= C 1)',norm='(= N 1)',left_margin='(= A 1)'))
    # On separate tablets, a product reconstructed before J blocks that
    # attachment. Its absence alone does not prove attachment.
    solo=common|dict(separate='(= C 0)',near='(=> (= T 1) (= J 0))')
    for intervenes in (0,1):
        for attach in (0,1):
            test(f'R_new_product_{intervenes}_attach_{attach}',solo|dict(
                 reconstructed=f'(= T {intervenes})',choice=f'(= J {attach})'),
                 not(intervenes and attach))

    # T=KH 51 final SI taken as a separate sign, P=all groups with I-SI
    # ending require A624. Its direct 3 contradicts the rule only under
    # single-word treatment. K=all A624 labels require J as first component,
    # S=J and B are distinct signs; preserve a no-rule alternative.
    slots=domain|dict(three='(=> (= T 0) (= P 0))',distinct='(= S 1)',
                      KH7a_B='(=> (= K 1) (= S 0))')
    test('S_base',slots)
    for t in (0,1):
        for p in (0,1):
            test(f'S_51_split_{t}_required_{p}',slots|dict(split=f'(= T {t})',required=f'(= P {p})'),
                 t==1 or p==0)
    test('S_always_J',slots|dict(always='(= K 1)'),False)
    test('S_other_amount',slots|dict(varies='(= K 0)'))
    test('S_other_names',slots|dict(names='(= Y 0)'))
    test('S_same_name',slots|dict(names='(= Y 1)'))
    s.save()


def verify():
    with TemporaryDirectory() as d:
        path=Path(d)/'proof'
        formal(path)
        stored=HERE/'proof'
        assert {p.name:p.read_bytes() for p in (path/'queries').glob('*')}=={
               p.name:p.read_bytes() for p in (stored/'queries').glob('*')}
        assert json.loads((path/'results.json').read_text())==json.loads((stored/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']: formal(HERE/'proof')
    else:
        assert len(sys.argv)==1
        verify()
