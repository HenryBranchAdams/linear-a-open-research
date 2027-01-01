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
; sa
(assert (= A (/ 1 9)))
; me
(assert (= B (/ 8 3)))
; raw_ka
(assert (= K 3))
; test
(assert (= (+ (* 67 A) (* (/ 76 3) B) K) 78))
(check-sat)
(get-value (J D X A B C K G U V))
