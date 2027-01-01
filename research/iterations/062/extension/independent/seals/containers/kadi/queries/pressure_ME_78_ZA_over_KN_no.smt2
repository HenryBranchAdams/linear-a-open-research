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
(assert (= D (+ 25 (* 1 J))))
; needed
(assert (= (+ X 70 (* 0 J)) 78))
; opposite
(assert (not (and (and (> D 0) (> X 0)) (>= X (* D (/ 1447407 54400))) (<= X (* D (/ 1805193 13600))))))
(check-sat)
(get-value (J D X A B C K G U V))
