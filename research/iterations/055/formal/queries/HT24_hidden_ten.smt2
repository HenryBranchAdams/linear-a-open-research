(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const t Real)
(declare-const j Real)
; ten
(assert (and (>= t 10) (< t 20)))
; proper
(assert (and (> j 0) (< j 1)))
; choose_a
(assert (or (= a 1) (= a (- 1))))
; choose_b
(assert (or (= b 1) (= b (- 1))))
; choose_c
(assert (or (= c 1) (= c (- 1))))
; equal
(assert (= (+ 16 (ite (= a 1) t (- t)) (ite (= b 1) (+ 9 j) (- (+ 9 j))) (* 6 c)) 0))
(check-sat)
(get-value (a b c t j))
