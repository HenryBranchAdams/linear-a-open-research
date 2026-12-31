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
; KH7_lost
(assert (or (and (= n 18) (or (and (= r 0) (= (+ (* 18 u) (* 0 v)) (+ 1 J E L c))) (and (= r 1) (= (+ (* 17 u) (* 1 v)) (+ 1 J E L c))) (and (= r 2) (= (+ (* 16 u) (* 2 v)) (+ 1 J E L c))) (and (= r 3) (= (+ (* 15 u) (* 3 v)) (+ 1 J E L c))) (and (= r 4) (= (+ (* 14 u) (* 4 v)) (+ 1 J E L c))) (and (= r 5) (= (+ (* 13 u) (* 5 v)) (+ 1 J E L c))) (and (= r 6) (= (+ (* 12 u) (* 6 v)) (+ 1 J E L c))) (and (= r 7) (= (+ (* 11 u) (* 7 v)) (+ 1 J E L c))) (and (= r 8) (= (+ (* 10 u) (* 8 v)) (+ 1 J E L c))) (and (= r 9) (= (+ (* 9 u) (* 9 v)) (+ 1 J E L c))) (and (= r 10) (= (+ (* 8 u) (* 10 v)) (+ 1 J E L c))) (and (= r 11) (= (+ (* 7 u) (* 11 v)) (+ 1 J E L c))) (and (= r 12) (= (+ (* 6 u) (* 12 v)) (+ 1 J E L c))) (and (= r 13) (= (+ (* 5 u) (* 13 v)) (+ 1 J E L c))) (and (= r 14) (= (+ (* 4 u) (* 14 v)) (+ 1 J E L c))) (and (= r 15) (= (+ (* 3 u) (* 15 v)) (+ 1 J E L c))) (and (= r 16) (= (+ (* 2 u) (* 16 v)) (+ 1 J E L c))) (and (= r 17) (= (+ (* 1 u) (* 17 v)) (+ 1 J E L c))) (and (= r 18) (= (+ (* 0 u) (* 18 v)) (+ 1 J E L c))))) (and (= n 28) (or (and (= r 0) (= (+ (* 28 u) (* 0 v)) (+ 1 J E L c))) (and (= r 1) (= (+ (* 27 u) (* 1 v)) (+ 1 J E L c))) (and (= r 2) (= (+ (* 26 u) (* 2 v)) (+ 1 J E L c))) (and (= r 3) (= (+ (* 25 u) (* 3 v)) (+ 1 J E L c))) (and (= r 4) (= (+ (* 24 u) (* 4 v)) (+ 1 J E L c))) (and (= r 5) (= (+ (* 23 u) (* 5 v)) (+ 1 J E L c))) (and (= r 6) (= (+ (* 22 u) (* 6 v)) (+ 1 J E L c))) (and (= r 7) (= (+ (* 21 u) (* 7 v)) (+ 1 J E L c))) (and (= r 8) (= (+ (* 20 u) (* 8 v)) (+ 1 J E L c))) (and (= r 9) (= (+ (* 19 u) (* 9 v)) (+ 1 J E L c))) (and (= r 10) (= (+ (* 18 u) (* 10 v)) (+ 1 J E L c))) (and (= r 11) (= (+ (* 17 u) (* 11 v)) (+ 1 J E L c))) (and (= r 12) (= (+ (* 16 u) (* 12 v)) (+ 1 J E L c))) (and (= r 13) (= (+ (* 15 u) (* 13 v)) (+ 1 J E L c))) (and (= r 14) (= (+ (* 14 u) (* 14 v)) (+ 1 J E L c))) (and (= r 15) (= (+ (* 13 u) (* 15 v)) (+ 1 J E L c))) (and (= r 16) (= (+ (* 12 u) (* 16 v)) (+ 1 J E L c))) (and (= r 17) (= (+ (* 11 u) (* 17 v)) (+ 1 J E L c))) (and (= r 18) (= (+ (* 10 u) (* 18 v)) (+ 1 J E L c))) (and (= r 19) (= (+ (* 9 u) (* 19 v)) (+ 1 J E L c))) (and (= r 20) (= (+ (* 8 u) (* 20 v)) (+ 1 J E L c))) (and (= r 21) (= (+ (* 7 u) (* 21 v)) (+ 1 J E L c))) (and (= r 22) (= (+ (* 6 u) (* 22 v)) (+ 1 J E L c))) (and (= r 23) (= (+ (* 5 u) (* 23 v)) (+ 1 J E L c))) (and (= r 24) (= (+ (* 4 u) (* 24 v)) (+ 1 J E L c))) (and (= r 25) (= (+ (* 3 u) (* 25 v)) (+ 1 J E L c))) (and (= r 26) (= (+ (* 2 u) (* 26 v)) (+ 1 J E L c))) (and (= r 27) (= (+ (* 1 u) (* 27 v)) (+ 1 J E L c))) (and (= r 28) (= (+ (* 0 u) (* 28 v)) (+ 1 J E L c))))) (and (= n 38) (or (and (= r 0) (= (+ (* 38 u) (* 0 v)) (+ 1 J E L c))) (and (= r 1) (= (+ (* 37 u) (* 1 v)) (+ 1 J E L c))) (and (= r 2) (= (+ (* 36 u) (* 2 v)) (+ 1 J E L c))) (and (= r 3) (= (+ (* 35 u) (* 3 v)) (+ 1 J E L c))) (and (= r 4) (= (+ (* 34 u) (* 4 v)) (+ 1 J E L c))) (and (= r 5) (= (+ (* 33 u) (* 5 v)) (+ 1 J E L c))) (and (= r 6) (= (+ (* 32 u) (* 6 v)) (+ 1 J E L c))) (and (= r 7) (= (+ (* 31 u) (* 7 v)) (+ 1 J E L c))) (and (= r 8) (= (+ (* 30 u) (* 8 v)) (+ 1 J E L c))) (and (= r 9) (= (+ (* 29 u) (* 9 v)) (+ 1 J E L c))) (and (= r 10) (= (+ (* 28 u) (* 10 v)) (+ 1 J E L c))) (and (= r 11) (= (+ (* 27 u) (* 11 v)) (+ 1 J E L c))) (and (= r 12) (= (+ (* 26 u) (* 12 v)) (+ 1 J E L c))) (and (= r 13) (= (+ (* 25 u) (* 13 v)) (+ 1 J E L c))) (and (= r 14) (= (+ (* 24 u) (* 14 v)) (+ 1 J E L c))) (and (= r 15) (= (+ (* 23 u) (* 15 v)) (+ 1 J E L c))) (and (= r 16) (= (+ (* 22 u) (* 16 v)) (+ 1 J E L c))) (and (= r 17) (= (+ (* 21 u) (* 17 v)) (+ 1 J E L c))) (and (= r 18) (= (+ (* 20 u) (* 18 v)) (+ 1 J E L c))) (and (= r 19) (= (+ (* 19 u) (* 19 v)) (+ 1 J E L c))) (and (= r 20) (= (+ (* 18 u) (* 20 v)) (+ 1 J E L c))) (and (= r 21) (= (+ (* 17 u) (* 21 v)) (+ 1 J E L c))) (and (= r 22) (= (+ (* 16 u) (* 22 v)) (+ 1 J E L c))) (and (= r 23) (= (+ (* 15 u) (* 23 v)) (+ 1 J E L c))) (and (= r 24) (= (+ (* 14 u) (* 24 v)) (+ 1 J E L c))) (and (= r 25) (= (+ (* 13 u) (* 25 v)) (+ 1 J E L c))) (and (= r 26) (= (+ (* 12 u) (* 26 v)) (+ 1 J E L c))) (and (= r 27) (= (+ (* 11 u) (* 27 v)) (+ 1 J E L c))) (and (= r 28) (= (+ (* 10 u) (* 28 v)) (+ 1 J E L c))) (and (= r 29) (= (+ (* 9 u) (* 29 v)) (+ 1 J E L c))) (and (= r 30) (= (+ (* 8 u) (* 30 v)) (+ 1 J E L c))) (and (= r 31) (= (+ (* 7 u) (* 31 v)) (+ 1 J E L c))) (and (= r 32) (= (+ (* 6 u) (* 32 v)) (+ 1 J E L c))) (and (= r 33) (= (+ (* 5 u) (* 33 v)) (+ 1 J E L c))) (and (= r 34) (= (+ (* 4 u) (* 34 v)) (+ 1 J E L c))) (and (= r 35) (= (+ (* 3 u) (* 35 v)) (+ 1 J E L c))) (and (= r 36) (= (+ (* 2 u) (* 36 v)) (+ 1 J E L c))) (and (= r 37) (= (+ (* 1 u) (* 37 v)) (+ 1 J E L c))) (and (= r 38) (= (+ (* 0 u) (* 38 v)) (+ 1 J E L c)))))))
; KH11_three
(assert (or (and (= s 0) (= (+ (* 3 u) (* 0 v)) (+ K L))) (and (= s 1) (= (+ (* 2 u) (* 1 v)) (+ K L))) (and (= s 2) (= (+ (* 1 u) (* 2 v)) (+ K L))) (and (= s 3) (= (+ (* 0 u) (* 3 v)) (+ K L)))))
; KH22_seven
(assert (or (and (= t 0) (= (+ (* 7 u) (* 0 v)) T)) (and (= t 1) (= (+ (* 6 u) (* 1 v)) T)) (and (= t 2) (= (+ (* 5 u) (* 2 v)) T)) (and (= t 3) (= (+ (* 4 u) (* 3 v)) T)) (and (= t 4) (= (+ (* 3 u) (* 4 v)) T)) (and (= t 5) (= (+ (* 2 u) (* 5 v)) T)) (and (= t 6) (= (+ (* 1 u) (* 6 v)) T)) (and (= t 7) (= (+ (* 0 u) (* 7 v)) T))))
; small
(assert (< A (/ 2 5)))
; complete
(assert (= c 0))
; denial
(assert (not (and (= p 5) (= q 2) (= s 2) (= u (- (/ 1 20) d)) (= v (+ (/ 1 20) d)))))
(check-sat)
