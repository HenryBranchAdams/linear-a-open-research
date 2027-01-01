(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const J Real)
(declare-const F Real)
(declare-const H Real)
(declare-const z Real)
(declare-const a Real)
(declare-const b Real)
(declare-const p Real)
(declare-const g Real)
(declare-const w Real)
; rate
(assert (> r 0))
; p_nonnegative
(assert (>= p 0))
; total
(assert (= b 10))
; best_case
(assert (or (and (>= r 1) (= (+ 1004 (* 66 r) p) (+ 1060 b))) (and (< r 1) (= (+ 976 (* 94 r) p) (+ 1060 b)))))
; denial
(assert (not (> r 1)))
(check-sat)
