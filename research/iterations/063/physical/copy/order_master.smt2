; HT_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; HT_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; P_HT10a
(assert (and (< r3 r10) (< r10 r4)))
; P_HT10b
(assert (< r3 r8))
; P_HT122a
(assert (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)))
; P_HT13
(assert (and (< r9 r6) (< r6 r5)))
; P_HT7a
(assert (< r8 r3))
; P_HT85a
(assert (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)))
; P_HT9a
(assert (and (< r7 r1) (< r1 r2)))
; P_HT9b
(assert (and (< r7 r1) (< r1 r2)))
(check-sat)
(reset)
; HT_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; N
(assert (not (and (and (< r3 r10) (< r10 r4)) (< r3 r8) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)) (and (< r9 r6) (< r6 r5)) (< r8 r3) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)) (and (< r7 r1) (< r1 r2)) (and (< r7 r1) (< r1 r2)))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; HT_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; P_HT10a
(assert (or (and (< r3 r10) (< r10 r4)) (and (< r4 r10) (< r10 r3))))
; P_HT10b
(assert (or (< r3 r8) (< r8 r3)))
; P_HT122a
(assert (or (and (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4))))
; P_HT13
(assert (or (and (< r5 r6) (< r6 r9)) (and (< r9 r6) (< r6 r5))))
; P_HT7a
(assert (or (< r3 r8) (< r8 r3)))
; P_HT85a
(assert (or (and (< r3 r6) (< r6 r5) (< r5 r10) (< r10 r4)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3))))
; P_HT9a
(assert (or (and (< r2 r1) (< r1 r7)) (and (< r7 r1) (< r1 r2))))
; P_HT9b
(assert (or (and (< r2 r1) (< r1 r7)) (and (< r7 r1) (< r1 r2))))
(check-sat)
(reset)
; HT_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; N
(assert (not (and (or (and (< r3 r10) (< r10 r4)) (and (< r4 r10) (< r10 r3))) (or (< r3 r8) (< r8 r3)) (or (and (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4))) (or (and (< r5 r6) (< r6 r9)) (and (< r9 r6) (< r6 r5))) (or (< r3 r8) (< r8 r3)) (or (and (< r3 r6) (< r6 r5) (< r5 r10) (< r10 r4)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3))) (or (and (< r2 r1) (< r1 r7)) (and (< r7 r1) (< r1 r2))) (or (and (< r2 r1) (< r1 r7)) (and (< r7 r1) (< r1 r2))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; HT_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; P_HT10a
(assert (or (and (< r3 r10) (< r10 r4)) (and (< r4 r3) (< r3 r10)) (and (< r10 r4) (< r4 r3))))
; P_HT10b
(assert (or (< r3 r8) (< r8 r3)))
; P_HT122a
(assert (or (and (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9)) (and (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)) (and (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2)) (and (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5))))
; P_HT13
(assert (or (and (< r5 r9) (< r9 r6)) (and (< r6 r5) (< r5 r9)) (and (< r9 r6) (< r6 r5))))
; P_HT7a
(assert (or (< r3 r8) (< r8 r3)))
; P_HT85a
(assert (or (and (< r3 r4) (< r4 r10) (< r10 r5) (< r5 r6)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r10)) (and (< r6 r3) (< r3 r4) (< r4 r10) (< r10 r5)) (and (< r10 r5) (< r5 r6) (< r6 r3) (< r3 r4))))
; P_HT9a
(assert (or (and (< r1 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2))))
; P_HT9b
(assert (or (and (< r1 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2))))
(check-sat)
(reset)
; HT_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; N
(assert (not (and (or (and (< r3 r10) (< r10 r4)) (and (< r4 r3) (< r3 r10)) (and (< r10 r4) (< r4 r3))) (or (< r3 r8) (< r8 r3)) (or (and (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9)) (and (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)) (and (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2)) (and (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5))) (or (and (< r5 r9) (< r9 r6)) (and (< r6 r5) (< r5 r9)) (and (< r9 r6) (< r6 r5))) (or (< r3 r8) (< r8 r3)) (or (and (< r3 r4) (< r4 r10) (< r10 r5) (< r5 r6)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r10)) (and (< r6 r3) (< r3 r4) (< r4 r10) (< r10 r5)) (and (< r10 r5) (< r5 r6) (< r6 r3) (< r3 r4))) (or (and (< r1 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2))) (or (and (< r1 r2) (< r2 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; HT_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; P_HT10a
(assert (or (and (< r3 r4) (< r4 r10)) (and (< r3 r10) (< r10 r4)) (and (< r4 r3) (< r3 r10)) (and (< r4 r10) (< r10 r3)) (and (< r10 r3) (< r3 r4)) (and (< r10 r4) (< r4 r3))))
; P_HT10b
(assert (or (< r3 r8) (< r8 r3)))
; P_HT122a
(assert (or (and (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5) (< r5 r4)) (and (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9)) (and (< r2 r9) (< r9 r5) (< r5 r4) (< r4 r1) (< r1 r7)) (and (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5)) (and (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1)) (and (< r5 r4) (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)) (and (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2)) (and (< r7 r2) (< r2 r9) (< r9 r5) (< r5 r4) (< r4 r1)) (and (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5)) (and (< r9 r5) (< r5 r4) (< r4 r1) (< r1 r7) (< r7 r2))))
; P_HT13
(assert (or (and (< r5 r6) (< r6 r9)) (and (< r5 r9) (< r9 r6)) (and (< r6 r5) (< r5 r9)) (and (< r6 r9) (< r9 r5)) (and (< r9 r5) (< r5 r6)) (and (< r9 r6) (< r6 r5))))
; P_HT7a
(assert (or (< r3 r8) (< r8 r3)))
; P_HT85a
(assert (or (and (< r3 r4) (< r4 r10) (< r10 r5) (< r5 r6)) (and (< r3 r6) (< r6 r5) (< r5 r10) (< r10 r4)) (and (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r10)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r10)) (and (< r5 r10) (< r10 r4) (< r4 r3) (< r3 r6)) (and (< r6 r3) (< r3 r4) (< r4 r10) (< r10 r5)) (and (< r6 r5) (< r5 r10) (< r10 r4) (< r4 r3)) (and (< r10 r4) (< r4 r3) (< r3 r6) (< r6 r5)) (and (< r10 r5) (< r5 r6) (< r6 r3) (< r3 r4))))
; P_HT9a
(assert (or (and (< r1 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2)) (and (< r2 r1) (< r1 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2)) (and (< r7 r2) (< r2 r1))))
; P_HT9b
(assert (or (and (< r1 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2)) (and (< r2 r1) (< r1 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2)) (and (< r7 r2) (< r2 r1))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; HT_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
(declare-const r7 Real)
(declare-const r8 Real)
(declare-const r9 Real)
(declare-const r10 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r1 r7)) (not (= r1 r8)) (not (= r1 r9)) (not (= r1 r10)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r2 r7)) (not (= r2 r8)) (not (= r2 r9)) (not (= r2 r10)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r3 r7)) (not (= r3 r8)) (not (= r3 r9)) (not (= r3 r10)) (not (= r4 r5)) (not (= r4 r6)) (not (= r4 r7)) (not (= r4 r8)) (not (= r4 r9)) (not (= r4 r10)) (not (= r5 r6)) (not (= r5 r7)) (not (= r5 r8)) (not (= r5 r9)) (not (= r5 r10)) (not (= r6 r7)) (not (= r6 r8)) (not (= r6 r9)) (not (= r6 r10)) (not (= r7 r8)) (not (= r7 r9)) (not (= r7 r10)) (not (= r8 r9)) (not (= r8 r10)) (not (= r9 r10))))
; N
(assert (not (and (or (and (< r3 r4) (< r4 r10)) (and (< r3 r10) (< r10 r4)) (and (< r4 r3) (< r3 r10)) (and (< r4 r10) (< r10 r3)) (and (< r10 r3) (< r3 r4)) (and (< r10 r4) (< r4 r3))) (or (< r3 r8) (< r8 r3)) (or (and (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5) (< r5 r4)) (and (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9)) (and (< r2 r9) (< r9 r5) (< r5 r4) (< r4 r1) (< r1 r7)) (and (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9) (< r9 r5)) (and (< r4 r5) (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1)) (and (< r5 r4) (< r4 r1) (< r1 r7) (< r7 r2) (< r2 r9)) (and (< r5 r9) (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4)) (and (< r7 r1) (< r1 r4) (< r4 r5) (< r5 r9) (< r9 r2)) (and (< r7 r2) (< r2 r9) (< r9 r5) (< r5 r4) (< r4 r1)) (and (< r9 r2) (< r2 r7) (< r7 r1) (< r1 r4) (< r4 r5)) (and (< r9 r5) (< r5 r4) (< r4 r1) (< r1 r7) (< r7 r2))) (or (and (< r5 r6) (< r6 r9)) (and (< r5 r9) (< r9 r6)) (and (< r6 r5) (< r5 r9)) (and (< r6 r9) (< r9 r5)) (and (< r9 r5) (< r5 r6)) (and (< r9 r6) (< r6 r5))) (or (< r3 r8) (< r8 r3)) (or (and (< r3 r4) (< r4 r10) (< r10 r5) (< r5 r6)) (and (< r3 r6) (< r6 r5) (< r5 r10) (< r10 r4)) (and (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r10)) (and (< r4 r10) (< r10 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r10)) (and (< r5 r10) (< r10 r4) (< r4 r3) (< r3 r6)) (and (< r6 r3) (< r3 r4) (< r4 r10) (< r10 r5)) (and (< r6 r5) (< r5 r10) (< r10 r4) (< r4 r3)) (and (< r10 r4) (< r4 r3) (< r3 r6) (< r6 r5)) (and (< r10 r5) (< r5 r6) (< r6 r3) (< r3 r4))) (or (and (< r1 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2)) (and (< r2 r1) (< r1 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2)) (and (< r7 r2) (< r2 r1))) (or (and (< r1 r2) (< r2 r7)) (and (< r1 r7) (< r7 r2)) (and (< r2 r1) (< r1 r7)) (and (< r2 r7) (< r7 r1)) (and (< r7 r1) (< r1 r2)) (and (< r7 r2) (< r2 r1))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6 r7 r8 r9 r10))
(reset)
; ZA_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (and (< r2 r1) (< r1 r3)))
; P_ZA4a
(assert (and (< r2 r1) (< r1 r3)))
; P_ZA5b
(assert (< r1 r3))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (and (< r2 r1) (< r1 r3)) (and (< r2 r1) (< r1 r3)) (< r1 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))))
; P_ZA4a
(assert (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))) (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))))
; P_ZA4a
(assert (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
; P_ZA4a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(reset)
; ZA_chain_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (< r2 r1))
; P_ZA4a
(assert (and (< r2 r1) (< r1 r3)))
; P_ZA5b
(assert (< r1 r3))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (< r2 r1) (and (< r2 r1) (< r1 r3)) (< r1 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (< r1 r2) (< r2 r1)))
; P_ZA4a
(assert (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (and (< r2 r1) (< r1 r3)) (and (< r3 r1) (< r1 r2))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (< r1 r2) (< r2 r1)))
; P_ZA4a
(assert (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_ZA15a
(assert (or (< r1 r2) (< r2 r1)))
; P_ZA4a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
; P_ZA5b
(assert (or (< r1 r3) (< r3 r1)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; ZA_chain_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))) (or (< r1 r3) (< r3 r1)))))
(check-sat)
(reset)
; triangle_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; P_HT122a
(assert (and (< r2 r4) (< r4 r1)))
; P_HT13
(assert (and (< r4 r3) (< r3 r2)))
; P_HT85a
(assert (and (< r1 r2) (< r2 r3)))
(check-sat)
(reset)
; triangle_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; N
(assert (not (and (and (< r2 r4) (< r4 r1)) (and (< r4 r3) (< r3 r2)) (and (< r1 r2) (< r2 r3)))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; P_HT122a
(assert (or (and (< r1 r4) (< r4 r2)) (and (< r2 r4) (< r4 r1))))
; P_HT13
(assert (or (and (< r2 r3) (< r3 r4)) (and (< r4 r3) (< r3 r2))))
; P_HT85a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(reset)
; triangle_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; N
(assert (not (and (or (and (< r1 r4) (< r4 r2)) (and (< r2 r4) (< r4 r1))) (or (and (< r2 r3) (< r3 r4)) (and (< r4 r3) (< r3 r2))) (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; P_HT122a
(assert (or (and (< r1 r2) (< r2 r4)) (and (< r2 r4) (< r4 r1)) (and (< r4 r1) (< r1 r2))))
; P_HT13
(assert (or (and (< r2 r4) (< r4 r3)) (and (< r3 r2) (< r2 r4)) (and (< r4 r3) (< r3 r2))))
; P_HT85a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r4)) (and (< r2 r4) (< r4 r1)) (and (< r4 r1) (< r1 r2))) (or (and (< r2 r4) (< r4 r3)) (and (< r3 r2) (< r2 r4)) (and (< r4 r3) (< r3 r2))) (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; P_HT122a
(assert (or (and (< r1 r2) (< r2 r4)) (and (< r1 r4) (< r4 r2)) (and (< r2 r1) (< r1 r4)) (and (< r2 r4) (< r4 r1)) (and (< r4 r1) (< r1 r2)) (and (< r4 r2) (< r2 r1))))
; P_HT13
(assert (or (and (< r2 r3) (< r3 r4)) (and (< r2 r4) (< r4 r3)) (and (< r3 r2) (< r2 r4)) (and (< r3 r4) (< r4 r2)) (and (< r4 r2) (< r2 r3)) (and (< r4 r3) (< r3 r2))))
; P_HT85a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(get-value (r1 r2 r3 r4))
(reset)
; triangle_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r2 r3)) (not (= r2 r4)) (not (= r3 r4))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r4)) (and (< r1 r4) (< r4 r2)) (and (< r2 r1) (< r1 r4)) (and (< r2 r4) (< r4 r1)) (and (< r4 r1) (< r1 r2)) (and (< r4 r2) (< r2 r1))) (or (and (< r2 r3) (< r3 r4)) (and (< r2 r4) (< r4 r3)) (and (< r3 r2) (< r2 r4)) (and (< r3 r4) (< r4 r2)) (and (< r4 r2) (< r2 r3)) (and (< r4 r3) (< r3 r2))) (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(reset)
; HT9_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6))
(reset)
; HT9_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; P_HT9a
(assert (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)))
; P_HT9b
(assert (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)))
(check-sat)
(reset)
; HT9_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; N
(assert (not (and (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6))
(reset)
; HT9_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; P_HT9a
(assert (or (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4))))
; P_HT9b
(assert (or (and (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3))))
(check-sat)
(reset)
; HT9_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; N
(assert (not (and (or (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4))) (or (and (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6))
(reset)
; HT9_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; P_HT9a
(assert (or (and (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4)) (and (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5)) (and (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1)) (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3)) (and (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2))))
; P_HT9b
(assert (or (and (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4)) (and (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1)) (and (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2)) (and (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5))))
(check-sat)
(reset)
; HT9_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; N
(assert (not (and (or (and (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4)) (and (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5)) (and (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1)) (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3)) (and (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2))) (or (and (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4)) (and (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1)) (and (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2)) (and (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6))
(reset)
; HT9_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; P_HT9a
(assert (or (and (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4)) (and (< r1 r4) (< r4 r6) (< r6 r2) (< r2 r5) (< r5 r3)) (and (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4) (< r4 r6)) (and (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5)) (and (< r3 r1) (< r1 r4) (< r4 r6) (< r6 r2) (< r2 r5)) (and (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1)) (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r4 r6) (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1)) (and (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3)) (and (< r5 r3) (< r3 r1) (< r1 r4) (< r4 r6) (< r6 r2)) (and (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4)) (and (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2))))
; P_HT9b
(assert (or (and (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4)) (and (< r1 r4) (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r2)) (and (< r2 r1) (< r1 r4) (< r4 r3) (< r3 r6) (< r6 r5)) (and (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1)) (and (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6)) (and (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)) (and (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1)) (and (< r5 r2) (< r2 r1) (< r1 r4) (< r4 r3) (< r3 r6)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2)) (and (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5)) (and (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4) (< r4 r3))))
(check-sat)
(reset)
; HT9_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
(declare-const r4 Real)
(declare-const r5 Real)
(declare-const r6 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r1 r4)) (not (= r1 r5)) (not (= r1 r6)) (not (= r2 r3)) (not (= r2 r4)) (not (= r2 r5)) (not (= r2 r6)) (not (= r3 r4)) (not (= r3 r5)) (not (= r3 r6)) (not (= r4 r5)) (not (= r4 r6)) (not (= r5 r6))))
; N
(assert (not (and (or (and (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4)) (and (< r1 r4) (< r4 r6) (< r6 r2) (< r2 r5) (< r5 r3)) (and (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4) (< r4 r6)) (and (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5)) (and (< r3 r1) (< r1 r4) (< r4 r6) (< r6 r2) (< r2 r5)) (and (< r3 r5) (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1)) (and (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2) (< r2 r6)) (and (< r4 r6) (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1)) (and (< r5 r2) (< r2 r6) (< r6 r4) (< r4 r1) (< r1 r3)) (and (< r5 r3) (< r3 r1) (< r1 r4) (< r4 r6) (< r6 r2)) (and (< r6 r2) (< r2 r5) (< r5 r3) (< r3 r1) (< r1 r4)) (and (< r6 r4) (< r4 r1) (< r1 r3) (< r3 r5) (< r5 r2))) (or (and (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4)) (and (< r1 r4) (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r2)) (and (< r2 r1) (< r1 r4) (< r4 r3) (< r3 r6) (< r6 r5)) (and (< r2 r5) (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1)) (and (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6)) (and (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4)) (and (< r4 r1) (< r1 r2) (< r2 r5) (< r5 r6) (< r6 r3)) (and (< r4 r3) (< r3 r6) (< r6 r5) (< r5 r2) (< r2 r1)) (and (< r5 r2) (< r2 r1) (< r1 r4) (< r4 r3) (< r3 r6)) (and (< r5 r6) (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2)) (and (< r6 r3) (< r3 r4) (< r4 r1) (< r1 r2) (< r2 r5)) (and (< r6 r5) (< r5 r2) (< r2 r1) (< r1 r4) (< r4 r3))))))
(check-sat)
(get-value (r1 r2 r3 r4 r5 r6))
(reset)
; HT28_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT28_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT28a
(assert (and (< r1 r2) (< r2 r3)))
; P_HT28b
(assert (and (< r1 r3) (< r3 r2)))
(check-sat)
(reset)
; HT28_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT28_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT28a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))
; P_HT28b
(assert (or (and (< r1 r3) (< r3 r2)) (and (< r2 r3) (< r3 r1))))
(check-sat)
(reset)
; HT28_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r3) (< r3 r2)) (and (< r2 r3) (< r3 r1))))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT28_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT28a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))
; P_HT28b
(assert (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(reset)
; HT28_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))) (or (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT28_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT28a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
; P_HT28b
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT28_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(reset)
; HT86_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT86a
(assert (and (< r1 r2) (< r2 r3)))
; P_HT86b
(assert (and (< r1 r2) (< r2 r3)))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (and (< r1 r2) (< r2 r3)) (and (< r1 r2) (< r2 r3)))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT86a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))
; P_HT86b
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r2) (< r2 r3)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT86a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))
; P_HT86b
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))) (or (and (< r1 r2) (< r2 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2))))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; P_HT86a
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
; P_HT86b
(assert (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))
(check-sat)
(get-value (r1 r2 r3))
(reset)
; HT86_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
(declare-const r3 Real)
; D
(assert (and (not (= r1 r2)) (not (= r1 r3)) (not (= r2 r3))))
; N
(assert (not (and (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))) (or (and (< r1 r2) (< r2 r3)) (and (< r1 r3) (< r3 r2)) (and (< r2 r1) (< r1 r3)) (and (< r2 r3) (< r3 r1)) (and (< r3 r1) (< r1 r2)) (and (< r3 r2) (< r2 r1))))))
(check-sat)
(reset)
; vessel_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; P_IOZa2
(assert (< r1 r2))
; P_KOZa1
(assert (< r1 r2))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_not_fixed
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; N
(assert (not (and (< r1 r2) (< r1 r2))))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; P_IOZa2
(assert (or (< r1 r2) (< r2 r1)))
; P_KOZa1
(assert (or (< r1 r2) (< r2 r1)))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_not_mirror
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (< r1 r2) (< r2 r1)))))
(check-sat)
(reset)
; vessel_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; P_IOZa2
(assert (or (< r1 r2) (< r2 r1)))
; P_KOZa1
(assert (or (< r1 r2) (< r2 r1)))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_not_circle
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (< r1 r2) (< r2 r1)))))
(check-sat)
(reset)
; vessel_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; P_IOZa2
(assert (or (< r1 r2) (< r2 r1)))
; P_KOZa1
(assert (or (< r1 r2) (< r2 r1)))
(check-sat)
(get-value (r1 r2))
(reset)
; vessel_not_both
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r1 Real)
(declare-const r2 Real)
; D
(assert (not (= r1 r2)))
; N
(assert (not (and (or (< r1 r2) (< r2 r1)) (or (< r1 r2) (< r2 r1)))))
(check-sat)
(reset)
