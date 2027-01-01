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
; test
(assert (and (>= N (/ 1447407 27200)) (<= N (/ 1805193 27200))))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
