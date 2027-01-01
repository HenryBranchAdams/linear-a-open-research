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
; ht41
(assert (= A (+ 2 K)))
; DD
(assert (> K 0))
; ht8
(assert (= B (+ 1 F)))
; positive_F
(assert (> F 0))
; ht88
(assert (= C 1))
; ht29_pj
(assert (> P 0))
; za10
(assert (= R 1))
; transfer
(assert (= P R))
(check-sat)
(get-value (A B C U W D N F J E K P R T S X Y Z))
