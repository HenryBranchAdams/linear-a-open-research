(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const k Real)
(declare-const l Real)
(declare-const d Real)
(declare-const x Real)
(declare-const y Real)
(declare-const p Real)
(declare-const q Real)
; four_plain
(assert (= (* 4 x) b))
; one_marked
(assert (= y (+ k l)))
; fractions
(assert (and (> b 0) (<= (* 4 b) 1) (> l 0) (< l k) (< (* 8 k) 1)))
; marked74
(assert (and (> a 0) (< (* 5 a) 2) (= (* 74 (- 1 k l)) (+ 62 (/ 1 2) a))))
; marked60
(assert (= (* 60 (- 1 b)) 48))
; directions
(assert (and (or (= p 1) (= p (- 1))) (or (= q 1) (= q (- 1)))))
; example
(assert (and (= (* 20 a) 1) (= (* 20 l) 1)))
; reverse
(assert (and (= p 1) (= q (- 1))))
(check-sat)
(get-value (a b k l d x y p q))
