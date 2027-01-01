(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const e Real)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const n Real)
(declare-const k Real)
(declare-const h Real)
(declare-const j Real)
(declare-const a Real)
(declare-const f Real)
; J
(assert (> j 0))
; other
(assert (and (> h 0) (> a 0) (> f 0) (< f 1)))
; tails
(assert (and (< (+ j h) 1) (< (+ j a) 1)))
; account
(assert (= (+ 159 (* 4 j) a f h k) (+ 165 h)))
; valuation
(assert (and (= (* 2 j) 1) (= (* 4 a) 1) (= (* 8 f) 1)))
; missing
(assert (= (* 8 k) 29))
(check-sat)
(get-value (e x y z n k h j a f))
