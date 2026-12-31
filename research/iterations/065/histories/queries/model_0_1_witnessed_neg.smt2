(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const S Real)
(declare-const U Real)
(declare-const T Real)
(declare-const W Real)
(declare-const a0 Real)
(declare-const da0 Real)
(declare-const a1 Real)
(declare-const da1 Real)
(declare-const a2 Real)
(declare-const da2 Real)
(declare-const a3 Real)
(declare-const da3 Real)
(declare-const a4 Real)
(declare-const da4 Real)
(declare-const a5 Real)
(declare-const da5 Real)
(declare-const b0 Real)
(declare-const db0 Real)
(declare-const b1 Real)
(declare-const db1 Real)
(declare-const b2 Real)
(declare-const db2 Real)
(declare-const b3 Real)
(declare-const db3 Real)
(declare-const b4 Real)
(declare-const db4 Real)
(declare-const b5 Real)
(declare-const db5 Real)
(declare-const c0 Real)
(declare-const dc0 Real)
(declare-const c1 Real)
(declare-const dc1 Real)
(declare-const c2 Real)
(declare-const dc2 Real)
(declare-const c3 Real)
(declare-const dc3 Real)
(declare-const c4 Real)
(declare-const dc4 Real)
(declare-const c5 Real)
(declare-const dc5 Real)
; a0_written
(assert (= a0 10))
; a1_written
(assert (= a1 10))
; a2_written
(assert (= a2 20))
; a3_written
(assert (= a3 10))
; a4_written
(assert (= a4 10))
; a5_written
(assert (= a5 7))
; b0_written
(assert (= b0 10))
; b1_written
(assert (= b1 10))
; b2_written
(assert (= b2 10))
; b3_written
(assert (= b3 10))
; b4_written
(assert (= b4 10))
; b5_written
(assert (= b5 10))
; c0_written
(assert (= c0 20))
; c1_written
(assert (= c1 20))
; c2_written
(assert (= c2 20))
; c3_written
(assert (= c3 10))
; c4_written
(assert (= c4 20))
; c5_written
(assert (= c5 20))
; direction
(assert (or (= S 0) (= S 1) (= S (- 1))))
; event
(assert (or (= U 1) (= U 0)))
; include
(assert (or (= T 1) (= T 0)))
; a0_delta
(assert (= da0 (ite (and (= 1 1) (= S 1)) a0 (ite (and (= 1 1) (= S (- 1))) (- a0) 0))))
; a1_delta
(assert (= da1 (ite (and (= 1 1) (= S 1)) a1 (ite (and (= 1 1) (= S (- 1))) (- a1) 0))))
; a2_delta
(assert (= da2 (ite (and (= 1 1) (= S 1)) a2 (ite (and (= 1 1) (= S (- 1))) (- a2) 0))))
; a3_delta
(assert (= da3 (ite (and (= 1 1) (= S 1)) a3 (ite (and (= 1 1) (= S (- 1))) (- a3) 0))))
; a4_delta
(assert (= da4 (ite (and (= 1 1) (= S 1)) a4 (ite (and (= 1 1) (= S (- 1))) (- a4) 0))))
; a5_delta
(assert (= da5 (ite (and (= 1 1) (= S 1)) a5 (ite (and (= 1 1) (= S (- 1))) (- a5) 0))))
; b0_delta
(assert (= db0 (ite (and (= 1 1) (= S 1)) b0 (ite (and (= 1 1) (= S (- 1))) (- b0) 0))))
; b1_delta
(assert (= db1 (ite (and (= 1 1) (= S 1)) b1 (ite (and (= 1 1) (= S (- 1))) (- b1) 0))))
; b2_delta
(assert (= db2 (ite (and (= 1 1) (= S 1)) b2 (ite (and (= 1 1) (= S (- 1))) (- b2) 0))))
; b3_delta
(assert (= db3 (ite (and (= 1 1) (= S 1)) b3 (ite (and (= 1 1) (= S (- 1))) (- b3) 0))))
; b4_delta
(assert (= db4 (ite (and (= 1 1) (= S 1)) b4 (ite (and (= 1 1) (= S (- 1))) (- b4) 0))))
; b5_delta
(assert (= db5 (ite (and (= 1 1) (= S 1)) b5 (ite (and (= 1 1) (= S (- 1))) (- b5) 0))))
; c0_delta
(assert (= dc0 (ite (and (= U 0) (= S 1)) c0 (ite (and (= U 0) (= S (- 1))) (- c0) 0))))
; c1_delta
(assert (= dc1 (ite (and (= U 0) (= S 1)) c1 (ite (and (= U 0) (= S (- 1))) (- c1) 0))))
; c2_delta
(assert (= dc2 (ite (and (= U 0) (= S 1)) c2 (ite (and (= U 0) (= S (- 1))) (- c2) 0))))
; c3_delta
(assert (= dc3 (ite (and (= U 0) (= S 1)) c3 (ite (and (= U 0) (= S (- 1))) (- c3) 0))))
; c4_delta
(assert (= dc4 (ite (and (= U 0) (= S 1)) c4 (ite (and (= U 0) (= S (- 1))) (- c4) 0))))
; c5_delta
(assert (= dc5 (ite (and (= U 0) (= S 1)) c5 (ite (and (= U 0) (= S (- 1))) (- c5) 0))))
; balanced_0
(assert (=> (= U 1) (= c4 (+ a0 b1))))
; balanced_1
(assert (=> (= U 1) (= c5 (+ a1 b2))))
; SA_scope
(assert (=> (= U 1) (= c1 (+ a2 (ite (= T 1) b0 0) W))))
; balanced_3
(assert (=> (= U 1) (= c0 (+ a3 b3))))
; balanced_4
(assert (=> (= U 1) (= c2 (+ a4 b4))))
; independent
(assert (=> (= U 0) (and (= W 0) (= T 1))))
; model
(assert (= U 0))
; scope
(assert (= T 1))
; documented_arrival
(assert (> da0 0))
; denial
(assert (not (= S 1)))
(check-sat)
