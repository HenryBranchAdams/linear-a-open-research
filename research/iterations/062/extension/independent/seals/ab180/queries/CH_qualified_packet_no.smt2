(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; Q_domain
(assert (or (= Q 1) (= Q 2) (= Q 3) (= Q 4) (= Q 5) (= Q 6) (= Q 7) (= Q 8) (= Q 9)))
; opposite
(assert (not (or (= Q 15) (= Q 30) (= Q 45) (= Q 60) (= Q 75) (= Q 90) (= Q 105))))
(check-sat)
(get-value (Q X Y))
