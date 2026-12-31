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
; T_two
(assert (= E 2))
; R_five
(assert (= F 5))
; H_initial
(assert (= G 7))
; H_covered
(assert (= H 1))
; H_written
(assert (= W 6))
; visible
(assert (= V (- G H)))
; opposite
(assert (not (= W (+ E F))))
(check-sat)
(get-value (A B C D E F G X Y Z J K L H Q N V W U))
