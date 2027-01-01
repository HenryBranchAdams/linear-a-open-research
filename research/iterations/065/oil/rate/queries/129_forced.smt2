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
(assert (= G (+ 40 J)))
; J_proper
(assert (and (> J 0) (< J 1)))
; KI
(assert (= K 6))
; DI_floor
(assert (>= D 1))
; rule2
(assert (= G (* 5 (+ D K))))
; rule
(assert (= (* 5 (- D 2)) J))
(check-sat)
(get-value (G M D J L K U X A Q R H S))
