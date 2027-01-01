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
; KN
(assert (and (>= K 17) (<= K 68)))
; ZA
(assert (and (>= Z (/ 12371 25)) (<= Z (/ 15429 25))))
; unit
(assert (> U 0))
; exact_za
(assert (= Z (* 32 U)))
; opposite
(assert (not (>= K (* 117 U))))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
