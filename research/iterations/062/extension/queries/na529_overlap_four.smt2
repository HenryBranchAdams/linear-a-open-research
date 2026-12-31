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
; na529_upper
(assert (= U 5))
; na529_lower
(assert (= V 17))
; joint
(assert (= E (- (+ U V) X)))
; overlap_nonnegative
(assert (>= X 0))
; upper_cap
(assert (<= X U))
; lower_cap
(assert (<= X V))
; gross
(assert (= Q (+ P E B)))
; na529_active
(assert (= Q 18))
; threshold
(assert (= X 4))
(check-sat)
(get-value (A Q P E B D U V X))
