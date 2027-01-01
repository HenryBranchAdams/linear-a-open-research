(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const K Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const R Real)
(declare-const T Real)
(declare-const M Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const W Real)
(declare-const H Real)
; population
(assert (= K 66))
; one
(assert (= X 33))
; two
(assert (= Y 33))
; per_head
(assert (and (= (* 66 U) X) (= (* 66 U) Y)))
; counting
(assert (or (= M 0) (= M 10) (= M 20)))
; visible
(assert (or (= T 1060) (= T 1070)))
; fraction
(assert (and (>= H 0) (< H 1)))
; at_par
(assert (= (+ 976 X Y M 3 5) (+ T H)))
(check-sat)
(get-value (A B C D E F G K U V X Y R T M Z J W H))
