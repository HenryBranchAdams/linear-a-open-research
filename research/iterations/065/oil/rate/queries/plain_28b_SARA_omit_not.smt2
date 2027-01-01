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
; grain
(assert (= G 20))
; M_open
(assert (>= M 0))
; D_obs
(assert (= D 5))
; omit
(assert (= M 0))
; other
(assert (not (= G (* 5 (+ M D)))))
(check-sat)
(get-value (G M D J L K U X A Q R H S))
