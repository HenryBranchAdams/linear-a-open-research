(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const G Real)
(declare-const M Real)
(declare-const D Real)
(declare-const J Real)
(declare-const L Real)
(declare-const K Real)
(declare-const U Real)
(declare-const X Real)
(declare-const A Real)
(declare-const Q Real)
(declare-const R Real)
(declare-const H Real)
(declare-const S Real)
; G
(assert (= G 40))
; M
(assert (= M 8))
; U
(assert (= U 8))
; KI
(assert (= K 2))
; no_TU
(assert (= L 0))
; other
(assert (not (and (= G (* 10 M)) (= G (* 10 U)))))
(check-sat)
(get-value (G M D J L K U X A Q R H S))
