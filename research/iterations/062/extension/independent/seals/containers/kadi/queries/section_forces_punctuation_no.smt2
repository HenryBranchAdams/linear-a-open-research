(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const D Real)
(declare-const X Real)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const K Real)
(declare-const G Real)
(declare-const U Real)
(declare-const V Real)
; tail
(assert (and (>= J 0) (< J 1)))
; exact
(assert (or (= (+ 57 (* 0 J)) 78) (= (+ 67 (* 0 J)) 78) (= (+ 70 (* 0 J)) 78) (= (+ 76 (* 0 J)) 78) (= (+ 78 (* 1 J)) 78) (= (+ 83 (* 1 J)) 78) (= (+ 87 (* 1 J)) 78) (= (+ 92 (* 1 J)) 78) (= (+ 95 (* 1 J)) 78) (= (+ 10 (* 0 J)) 78) (= (+ 13 (* 0 J)) 78) (= (+ 19 (* 0 J)) 78) (= (+ 21 (* 1 J)) 78) (= (+ 26 (* 1 J)) 78) (= (+ 30 (* 1 J)) 78) (= (+ 35 (* 1 J)) 78) (= (+ 38 (* 1 J)) 78) (= (+ 3 (* 0 J)) 78) (= (+ 9 (* 0 J)) 78) (= (+ 11 (* 1 J)) 78) (= (+ 16 (* 1 J)) 78) (= (+ 20 (* 1 J)) 78) (= (+ 25 (* 1 J)) 78) (= (+ 28 (* 1 J)) 78) (= (+ 6 (* 0 J)) 78) (= (+ 8 (* 1 J)) 78) (= (+ 13 (* 1 J)) 78) (= (+ 17 (* 1 J)) 78) (= (+ 22 (* 1 J)) 78) (= (+ 25 (* 1 J)) 78) (= (+ 2 (* 1 J)) 78) (= (+ 7 (* 1 J)) 78) (= (+ 11 (* 1 J)) 78) (= (+ 16 (* 1 J)) 78) (= (+ 19 (* 1 J)) 78) (= (+ 5 (* 0 J)) 78) (= (+ 9 (* 0 J)) 78) (= (+ 14 (* 0 J)) 78) (= (+ 17 (* 0 J)) 78) (= (+ 4 (* 0 J)) 78) (= (+ 9 (* 0 J)) 78) (= (+ 12 (* 0 J)) 78) (= (+ 5 (* 0 J)) 78) (= (+ 8 (* 0 J)) 78) (= (+ 3 (* 0 J)) 78)))
; opposite
(assert (not (= J 0)))
(check-sat)
