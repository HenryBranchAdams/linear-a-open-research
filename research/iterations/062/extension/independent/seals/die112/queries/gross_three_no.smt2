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
; hidden_nonnegative
(assert (and (>= E 0) (>= F 0) (>= G 0) (>= H 0)))
; Levi20
(assert (= E 1))
; Levi47
(assert (= F 1))
; CMS21
(assert (= (+ 1 G) 2))
; CMS115
(assert (= H 1))
; minimal_added
(assert (= X (+ E F G H)))
; bar_gross
(assert (= V (+ 3 G H)))
; opposite
(assert (not (= V 3)))
(check-sat)
(get-value (A B C D E F G X Y Z J K L H Q N V W U))
