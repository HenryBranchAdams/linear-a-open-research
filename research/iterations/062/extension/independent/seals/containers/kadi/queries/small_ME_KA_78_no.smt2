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
; J
(assert (and (>= J 0) (< J 1)))
; source
(assert (= D (+ 28 (* 1 J))))
; needed
(assert (= (+ X 67 (* 0 J)) 78))
; opposite
(assert (not (and (and (> D 0) (> X 0)) (or (= X (* D (/ 1 12))) (= X (* D (/ 1 11))) (= X (* D (/ 1 10))) (= X (* D (/ 1 9))) (= X (* D (/ 1 8))) (= X (* D (/ 1 7))) (= X (* D (/ 1 6))) (= X (* D (/ 2 11))) (= X (* D (/ 1 5))) (= X (* D (/ 2 9))) (= X (* D (/ 1 4))) (= X (* D (/ 3 11))) (= X (* D (/ 2 7))) (= X (* D (/ 3 10))) (= X (* D (/ 1 3))) (= X (* D (/ 4 11))) (= X (* D (/ 3 8))) (= X (* D (/ 2 5))) (= X (* D (/ 5 12))) (= X (* D (/ 3 7))) (= X (* D (/ 4 9))) (= X (* D (/ 5 11))) (= X (* D (/ 1 2))) (= X (* D (/ 6 11))) (= X (* D (/ 5 9))) (= X (* D (/ 4 7))) (= X (* D (/ 7 12))) (= X (* D (/ 3 5))) (= X (* D (/ 5 8))) (= X (* D (/ 7 11))) (= X (* D (/ 2 3))) (= X (* D (/ 7 10))) (= X (* D (/ 5 7))) (= X (* D (/ 8 11))) (= X (* D (/ 3 4))) (= X (* D (/ 7 9))) (= X (* D (/ 4 5))) (= X (* D (/ 9 11))) (= X (* D (/ 5 6))) (= X (* D (/ 6 7))) (= X (* D (/ 7 8))) (= X (* D (/ 8 9))) (= X (* D (/ 9 10))) (= X (* D (/ 10 11))) (= X (* D (/ 11 12))) (= X (* D 1)) (= X (* D (/ 12 11))) (= X (* D (/ 11 10))) (= X (* D (/ 10 9))) (= X (* D (/ 9 8))) (= X (* D (/ 8 7))) (= X (* D (/ 7 6))) (= X (* D (/ 6 5))) (= X (* D (/ 11 9))) (= X (* D (/ 5 4))) (= X (* D (/ 9 7))) (= X (* D (/ 4 3))) (= X (* D (/ 11 8))) (= X (* D (/ 7 5))) (= X (* D (/ 10 7))) (= X (* D (/ 3 2))) (= X (* D (/ 11 7))) (= X (* D (/ 8 5))) (= X (* D (/ 5 3))) (= X (* D (/ 12 7))) (= X (* D (/ 7 4))) (= X (* D (/ 9 5))) (= X (* D (/ 11 6))) (= X (* D 2)) (= X (* D (/ 11 5))) (= X (* D (/ 9 4))) (= X (* D (/ 7 3))) (= X (* D (/ 12 5))) (= X (* D (/ 5 2))) (= X (* D (/ 8 3))) (= X (* D (/ 11 4))) (= X (* D 3)) (= X (* D (/ 10 3))) (= X (* D (/ 7 2))) (= X (* D (/ 11 3))) (= X (* D 4)) (= X (* D (/ 9 2))) (= X (* D 5)) (= X (* D (/ 11 2))) (= X (* D 6)) (= X (* D 7)) (= X (* D 8)) (= X (* D 9)) (= X (* D 10)) (= X (* D 11)) (= X (* D 12))))))
(check-sat)
(get-value (J D X A B C K G U V))
