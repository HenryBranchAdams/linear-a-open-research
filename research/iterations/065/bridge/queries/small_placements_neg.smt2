(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const K Real)
(declare-const L Real)
(declare-const J Real)
(declare-const A Real)
(declare-const B Real)
(declare-const E Real)
(declare-const u Real)
(declare-const v Real)
(declare-const p Real)
(declare-const q Real)
(declare-const r Real)
(declare-const s Real)
(declare-const t Real)
(declare-const n Real)
(declare-const c Real)
(declare-const T Real)
(declare-const d Real)
; values
(assert (and (> A 0) (< (+ J A) 1) (> L 0) (< L K) (< K (/ 1 8))))
; fractions
(assert (and (= J (/ 1 2)) (= E (/ 1 4))))
; DA_ME
(assert (= (- 74 (* 74 (+ K L))) (+ 62 J A)))
; KI_RE_TA_NA
(assert (= (- 60 (* 60 B)) 48))
; difference
(assert (= d (- (+ K L) (/ 3 20))))
; shares
(assert (and (> u 0) (< u v)))
; KH7_ten
(assert (or (and (= p 0) (= (+ (* 10 u) (* 0 v)) J)) (and (= p 1) (= (+ (* 9 u) (* 1 v)) J)) (and (= p 2) (= (+ (* 8 u) (* 2 v)) J)) (and (= p 3) (= (+ (* 7 u) (* 3 v)) J)) (and (= p 4) (= (+ (* 6 u) (* 4 v)) J)) (and (= p 5) (= (+ (* 5 u) (* 5 v)) J)) (and (= p 6) (= (+ (* 4 u) (* 6 v)) J)) (and (= p 7) (= (+ (* 3 u) (* 7 v)) J)) (and (= p 8) (= (+ (* 2 u) (* 8 v)) J)) (and (= p 9) (= (+ (* 1 u) (* 9 v)) J)) (and (= p 10) (= (+ (* 0 u) (* 10 v)) J))))
; KH7_four
(assert (or (and (= q 0) (= (+ (* 4 u) (* 0 v)) B)) (and (= q 1) (= (+ (* 3 u) (* 1 v)) B)) (and (= q 2) (= (+ (* 2 u) (* 2 v)) B)) (and (= q 3) (= (+ (* 1 u) (* 3 v)) B)) (and (= q 4) (= (+ (* 0 u) (* 4 v)) B))))
; tail
(assert (>= c 0))
; KH11_three
(assert (or (and (= s 0) (= (+ (* 3 u) (* 0 v)) (+ K L))) (and (= s 1) (= (+ (* 2 u) (* 1 v)) (+ K L))) (and (= s 2) (= (+ (* 1 u) (* 2 v)) (+ K L))) (and (= s 3) (= (+ (* 0 u) (* 3 v)) (+ K L)))))
; small
(assert (< A (/ 2 5)))
; denial
(assert (not (or (and (= p 0) (= q 0) (>= s 1)) (and (= p 5) (= q 2) (>= s 2)))))
(check-sat)
