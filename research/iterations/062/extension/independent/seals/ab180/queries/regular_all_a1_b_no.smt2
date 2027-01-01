(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; X_domain
(assert (or (= X 1) (= X 2) (= X 3) (= X 4) (= X 5) (= X 6) (= X 7) (= X 8) (= X 9)))
; Y_domain
(assert (or (= Y 1) (= Y 2) (= Y 3) (= Y 4) (= Y 5) (= Y 6) (= Y 7) (= Y 8) (= Y 9)))
; opposite
(assert (not (< X Y)))
(check-sat)
(get-value (Q X Y))
