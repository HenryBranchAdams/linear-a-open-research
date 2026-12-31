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
; role_preserved
(assert (= b a))
; place_in_A
(assert (= a 1))
; PH_required
(assert (= p 1))
; outside_projection
(assert (not (or (and (= p 1) (= b 1) (= a 1)))))
(check-sat)
