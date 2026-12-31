(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const g Real)
(declare-const d Real)
; HT118
(assert (= (+ d (* 15 r)) 0))
; HT100
(assert (= (+ g (* 2 r)) 6))
; options
(assert (or (= d 5) (= d 6)))
; gap
(assert (and (>= g 4) (< g 5)))
(check-sat)
