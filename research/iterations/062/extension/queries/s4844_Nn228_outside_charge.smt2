(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const Q Real)
(declare-const P Real)
(declare-const E Real)
(declare-const B Real)
(declare-const D Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
; A_nonnegative
(assert (>= A 0))
; Q_nonnegative
(assert (>= Q 0))
; P_nonnegative
(assert (>= P 0))
; E_nonnegative
(assert (>= E 0))
; B_nonnegative
(assert (>= B 0))
; 4844_schedule_reading
(assert (= Q 20))
; 4844_distinct_excluded_terms
(assert (= E 50))
; Nn228_same_stage_and_account
(assert (= B 35))
; same_scope
(assert (= A Q))
; outside_charge
(assert (not (= (+ A E) (+ P B))))
(check-sat)
(get-value (A Q P E B D U V X))
