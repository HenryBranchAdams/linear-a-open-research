(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const H Real)
; D_slot
(assert (or (= A 0) (= A 1) (= A 2)))
; U_role
(assert (or (= B 0) (= B 1) (= B 2)))
; same_referent
(assert (or (= C 0) (= C 1)))
; direction
(assert (or (= H 0) (= H 1)))
; transfer_left_rule
(assert (= A 0))
; personal_U
(assert (not (= B 1)))
; same
(assert (= C 1))
; same_role
(assert (= A B))
; opposite
(assert (not (= H 1)))
(check-sat)
(get-value (A B C H))
