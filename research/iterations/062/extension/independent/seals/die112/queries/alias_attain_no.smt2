(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const K Real)
(declare-const L Real)
(declare-const H Real)
(declare-const Q Real)
(declare-const N Real)
(declare-const V Real)
(declare-const W Real)
(declare-const U Real)
; to_J
(assert (or (= J 1) (= J 2) (= J 3)))
; to_K
(assert (or (= K 1) (= K 2) (= K 3)))
; to_L
(assert (or (= L 1) (= L 2) (= L 3)))
; one_per_target
(assert (and (not (= J K)) (not (= J L)) (not (= K L))))
; T1_retained
(assert (= E (ite (= J 1) 1 0)))
; T2_retained
(assert (= F (ite (= K 1) 1 0)))
; changes
(assert (= H (- 3 (+ E F G))))
; S_to_L20
(assert (= G (ite (= L 2) 1 0)))
; opposite
(assert (not (= H 1)))
(check-sat)
(get-value (A B C D E F G X Y Z J K L H Q N V W U))
