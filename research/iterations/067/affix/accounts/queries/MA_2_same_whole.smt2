(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const U Real)
(declare-const W Real)
(declare-const D Real)
(declare-const N Real)
(declare-const F Real)
(declare-const J Real)
(declare-const E Real)
(declare-const K Real)
(declare-const P Real)
(declare-const R Real)
(declare-const T Real)
(declare-const S Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
; za5b
(assert (or (= T 2) (= T 3)))
; za8
(assert (= S (+ 2 X)))
; pk1
(assert (= N 1))
; proper
(assert (and (> X 0) (< X 1)))
; choose
(assert (= T 2))
; floor
(assert (and (<= T S) (< S (+ T 1))))
(check-sat)
(get-value (A B C U W D N F J E K P R T S X Y Z))
