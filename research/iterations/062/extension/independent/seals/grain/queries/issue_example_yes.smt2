(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const P Real)
(declare-const V Real)
(declare-const A Real)
(declare-const R Real)
(declare-const S Real)
(declare-const T Real)
(declare-const U Real)
(declare-const D Real)
(declare-const E Real)
; HT95a2
(assert (= Q 10))
; candidate_actions
(assert (or (and (= A 1) (= R 0) (= V 0) (= P 0)) (and (= A 0) (= R 1) (= V 0) (= P 0)) (and (= A 0) (= R (- 1)) (= V 0) (= P 0)) (and (= A 0) (= R 0) (= V 1) (= P 0)) (and (= A 0) (= R 1) (= V 0) (= P 1)) (and (= A 0) (= R 0) (= V 0) (= P 0))))
; state_domain
(assert (and (>= S 0) (>= T 0) (>= D 0) (>= E 0)))
; stock_update
(assert (= T (+ S (ite (= R 1) Q (ite (= R (- 1)) (- Q) 0)) U)))
; other_flows_absent
(assert (= U 0))
; obligation_update
(assert (= E (+ D (ite (= A 1) Q 0) (ite (= P 1) (- Q) 0))))
; measured_inventory
(assert (=> (= V 1) (= S Q)))
; fix_action
(assert (or (and (= A 0) (= R (- 1)) (= V 0) (= P 0))))
; opening_stock
(assert (= S 10))
; opening_debt
(assert (= D 10))
; hypothesis
(assert (and (= T 0) (= E 10)))
(check-sat)
(get-value (Q P V A R S T U D E))
