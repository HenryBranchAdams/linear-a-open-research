(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const b Real)
(declare-const a Real)
; p
(assert (or (= p 0) (= p 1)))
; b
(assert (or (= b 0) (= b 1)))
; a
(assert (or (= a 0) (= a 1)))
; outside_projection
(assert (not (or (and (= p 0) (= b 0) (= a 0)) (and (= p 0) (= b 0) (= a 1)) (and (= p 0) (= b 1) (= a 0)) (and (= p 0) (= b 1) (= a 1)) (and (= p 1) (= b 0) (= a 0)) (and (= p 1) (= b 0) (= a 1)) (and (= p 1) (= b 1) (= a 0)) (and (= p 1) (= b 1) (= a 1)))))
(check-sat)
