(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const K Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const R Real)
(declare-const T Real)
(declare-const M Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const W Real)
(declare-const H Real)
; rate
(assert (> R 0))
; close
(assert (>= T 1060))
; first
(assert (= X 33))
; top
(assert (<= T (+ 976 (* 33 R) Z M (ite (> R 1) (* 28 R) 28))))
; extras
(assert (<= (* 31 M) 186))
; continuation
(assert (and (>= Z 0) (< Z R)))
; positive_tails
(assert (=> (>= R 1) (< (+ 126 (* 31 R)) 165)))
(check-sat)
