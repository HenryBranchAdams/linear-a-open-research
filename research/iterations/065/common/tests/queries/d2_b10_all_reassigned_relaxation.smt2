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
; positive_rate
(assert (> r 0))
; proper_J
(assert (and (> J 0) (< J 1)))
; proper_F
(assert (and (> F 0) (< F 1)))
; proper_H
(assert (and (> H 0) (< H 1)))
; scaled_proper_JE
(assert (and (> z 0) (< z r)))
; W
(assert (and (> w 0) (< w 1)))
; full_A
(assert (<= (+ 165 H) (+ 159 (* 3 J) F w H g)))
; extra_bound
(assert (or (and (<= r 1) (<= g 0)) (and (> r 1) (<= g (* 165 (- r 1))))))
; rate
(assert (> r 0))
; p_nonnegative
(assert (>= p 0))
; total
(assert (= b 10))
; best_case
(assert (or (and (>= r 1) (= (+ 1004 (* 66 r) p) (+ 1060 b))) (and (< r 1) (= (+ 976 (* 94 r) p) (+ 1060 b)))))
(check-sat)
