(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const L Real)
(declare-const T Real)
(declare-const B Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const N Real)
(declare-const V Real)
(declare-const O Real)
(declare-const R Real)
(declare-const A Real)
(declare-const D Real)
(declare-const I Real)
(declare-const W Real)
(declare-const U Real)
(declare-const G Real)
(declare-const M Real)
(declare-const H Real)
(declare-const P Real)
(declare-const K Real)
(declare-const S Real)
; grain
(assert (= G 161))
; u
(assert (or (= U 10) (= U 11)))
; e
(assert (= W (+ 3 T)))
; A304
(assert (= R (+ 7 J)))
; t
(assert (and (> T 0) (< T 1)))
; j
(assert (and (> J 0) (< J 1)))
; claim
(assert (= G (* 5 (+ U W))))
(check-sat)
