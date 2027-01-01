(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const G Real)
; KU_PA
(assert (= A 1))
; KU_PA_JA
(assert (= B 0))
; A_SE
(assert (= C 0))
; A_SE_JA_uncertain
(assert (or (= G 1) (= G 0)))
; opposite
(assert (not (and (= A 0) (= B 1) (= C 0) (= G 1))))
(check-sat)
(get-value (A B C G))
