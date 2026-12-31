(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const N Real)
(declare-const F Real)
(declare-const W Real)
(declare-const H Real)
(declare-const L Real)
(declare-const M Real)
(declare-const D Real)
(declare-const K Real)
(declare-const X Real)
(declare-const U Real)
(declare-const T Real)
; observed_written
(assert (= W 6))
; initial
(assert (= N 7))
; visible
(assert (= F 6))
; covered
(assert (= L 1))
; layer
(assert (= M 1))
; cover_count
(assert (= F (- N L)))
; simple_pressure_no_material
(assert (=> (= H 1) (= M 0)))
; binary
(assert (and (or (= H 0) (= H 1)) (or (= M 0) (= M 1)) (or (= D 0) (= D 1)) (or (= T 1) (= T 0))))
; inventory_before
(assert (= X 6))
; inventory_after
(assert (= U (+ X K)))
; receipt_issue_or_static
(assert (or (= K W) (= K (- W)) (= K 0)))
; opposite
(assert (not (= U 12)))
(check-sat)
(get-value (N F W H L M D K X U T))
