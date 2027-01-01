(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const S Real)
(declare-const L Real)
(declare-const W Real)
(declare-const X Real)
(declare-const F Real)
(declare-const I Real)
(declare-const U Real)
(declare-const D Real)
(declare-const K Real)
(declare-const Z Real)
(declare-const V Real)
(declare-const N Real)
; unit
(assert (> U 0))
; ZA
(assert (and (>= Z (/ 12371 25)) (<= Z (/ 15429 25))))
; za_full
(assert (= Z (* 32 U)))
; kn_group
(assert (= (* 34 N) (* 117 U)))
; sixty
(assert (= N 60))
; origin
(assert (< A F))
; fired_transport
(assert (< F I))
; deposit
(assert (< I X))
; goods_direction
(assert (or (= D 1) (= D 0)))
; independent_gain
(assert (= (* 34 D) 34))
; test
(assert (= D 1))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
