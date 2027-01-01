(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const S Real)
(declare-const L Real)
(declare-const W Real)
(declare-const X Real)
(declare-const F Real)
(declare-const I Real)
(declare-const U Real)
(declare-const D Real)
(declare-const K Real)
(declare-const Z Real)
(declare-const V Real)
(declare-const N Real)
; upper
(assert (= A 9))
; outer
(assert (= B 4))
; other
(assert (= D 1))
; additional
(assert (>= U 0))
; total
(assert (= L (- (+ A B U) D)))
; hypothesis
(assert (= (* 10 L) 240))
; test
(assert (= U 12))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
