(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const G Real)
; HT18
(assert (= A 20))
; HT27b
(assert (= B 4))
; HT93a
(assert (= C 20))
; HT27b_wine_first
(assert (= G 0))
; opposite
(assert (not (= A B)))
(check-sat)
(get-value (A B C G))
