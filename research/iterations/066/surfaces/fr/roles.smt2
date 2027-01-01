; every_free_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(reset)
; every_free_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (not (= p1206 1)))
(check-sat)
(reset)
; every_free_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_posedaone_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_posedaone_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (not (= p1219 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_free_complete
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; block_all
(assert (and (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 1) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 2) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 1) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 2) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 1) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 2) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 1) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 2) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 2) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 2) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 1) (= p1232 2) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 1) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 2) (= p1232 2) (= p1236 4)))))
(check-sat)
(reset)
; one_extra_without_name
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; relax
(assert (= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 8))
; omit_name
(assert (not (= p1206 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; unranked_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; unranked_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; unranked_posedaone_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; claim
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; unranked_posedaone_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; claim
(assert (not (= p1219 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_product_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_product_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_product_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(reset)
; every_correction_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_correction_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; every_correction_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(reset)
; keyed_free_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(reset)
; keyed_free_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (not (= p1206 1)))
(check-sat)
(reset)
; keyed_free_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_posedaone_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_posedaone_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; claim
(assert (not (= p1219 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_free_complete
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
; block_all
(assert (and (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 0) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 0) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 0) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 0) (= p1232 3) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 1) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 1) (= p1221 0) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 0) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 1) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 1) (= p1221 0) (= p1224 1) (= p1225 3) (= p1226 4) (= p1228 0) (= p1232 3) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 1) (= p1228 0) (= p1232 0) (= p1236 4))) (not (and (= p1204 2) (= p1206 1) (= p1216 2) (= p1219 2) (= p1221 0) (= p1224 5) (= p1225 3) (= p1226 3) (= p1228 0) (= p1232 0) (= p1236 4)))))
(check-sat)
(reset)
; keyed_product_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_product_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_product_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; product
(assert (not (= p1224 1)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(reset)
; keyed_correction_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_correction_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; keyed_correction_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 5))
(check-sat)
(reset)
; optional_free_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_free_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_free_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
(check-sat)
(reset)
; optional_free_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (= p1206 1))
(check-sat)
(reset)
; optional_free_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (not (= p1206 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_free_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (= p1224 1))
(check-sat)
(reset)
; optional_free_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_free_posedaone_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (= p1219 2))
(check-sat)
(reset)
; optional_free_posedaone_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; claim
(assert (not (= p1219 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_free_complete
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 0))
; block_all
(assert (not (and (= p1204 0) (= p1206 0) (= p1216 0) (= p1219 0) (= p1221 0) (= p1224 0) (= p1225 0) (= p1226 0) (= p1228 0) (= p1232 0) (= p1236 0))))
(check-sat)
(reset)
; optional_correction_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_correction_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; optional_correction_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 0) (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 0) (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 0) (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 0) (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 0) (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 0) (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 0) (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 0) (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 0) (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 0) (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 0) (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; same_22
(assert (= (= p1226 2) (= p1236 2)))
; correction
(assert (= p1219 2))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 1))
(check-sat)
(reset)
; without_1206_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1206_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1206_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
(check-sat)
(reset)
; without_1206_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (= p1225 3))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1206_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (not (= p1225 3)))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1206_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1206_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_6
(assert (= (= p1219 2) (= p1224 5)))
; same_7
(assert (= (= p1221 1) (= p1232 2)))
; same_9
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_14
(assert (= (= p1225 2) (= p1236 3)))
; same_15
(assert (= (= p1225 3) (= p1236 4)))
; same_19
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 3) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 7))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1216 p1219 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1219_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1219_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
(check-sat)
(get-value (p1204 p1206 p1216 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1219_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
(check-sat)
(reset)
; without_1219_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1219_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (not (= p1206 1)))
(check-sat)
(reset)
; without_1219_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1221 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1219_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_9
(assert (= (= p1221 1) (= p1232 2)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_17
(assert (= (= p1225 2) (= p1236 3)))
; same_21
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1224 5) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (not (= p1224 1)))
(check-sat)
(reset)
; without_1221_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1221_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1221_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
(check-sat)
(reset)
; without_1221_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1221_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (not (= p1206 1)))
(check-sat)
(reset)
; without_1221_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1224 p1225 p1226 p1228 p1232 p1236))
(reset)
; without_1221_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_16
(assert (= (= p1225 2) (= p1236 3)))
; same_20
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1232 2) 1 0) (ite (= p1236 1) 1 0)) 6))
; claim
(assert (not (= p1224 1)))
(check-sat)
(reset)
; without_1225_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1225_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1225_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
(check-sat)
(reset)
; without_1225_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1225_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
; claim
(assert (not (= p1206 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1225_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
; claim
(assert (= p1224 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1225_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1226 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1226
(assert (or (= p1226 1) (= p1226 2) (= p1226 3) (= p1226 4)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (= (= p1206 1) (= p1236 4)))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (and (= (= p1224 1) (= p1226 4)) (= (= p1224 1) (= p1232 3))))
; same_18
(assert (= (= p1226 2) (= p1236 2)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1226 1) 1 0) (ite (= p1226 2) 1 0) (ite (= p1226 3) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 3) 1 0)) 7))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1226 p1228 p1232 p1236))
(reset)
; without_1226_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1228 p1232 p1236))
(reset)
; without_1226_opt
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1228 p1232 p1236))
(reset)
; without_1226_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; lower
(assert (< (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
(check-sat)
(reset)
; without_1226_potinija_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
; claim
(assert (= p1206 1))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1228 p1232 p1236))
(reset)
; without_1226_potinija_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
; claim
(assert (not (= p1206 1)))
(check-sat)
(reset)
; without_1226_pakowe_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
; claim
(assert (= p1224 1))
(check-sat)
(reset)
; without_1226_pakowe_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p1204 Real)
(declare-const p1206 Real)
(declare-const p1216 Real)
(declare-const p1219 Real)
(declare-const p1221 Real)
(declare-const p1224 Real)
(declare-const p1225 Real)
(declare-const p1228 Real)
(declare-const p1232 Real)
(declare-const p1236 Real)
; range_1204
(assert (or (= p1204 1) (= p1204 2)))
; range_1206
(assert (or (= p1206 1) (= p1206 2) (= p1206 3) (= p1206 4)))
; range_1216
(assert (or (= p1216 1) (= p1216 2)))
; range_1219
(assert (or (= p1219 1) (= p1219 2)))
; range_1221
(assert (or (= p1221 1) (= p1221 2)))
; range_1224
(assert (or (= p1224 1) (= p1224 2) (= p1224 3) (= p1224 4) (= p1224 5)))
; range_1225
(assert (or (= p1225 1) (= p1225 2) (= p1225 3) (= p1225 4) (= p1225 5)))
; range_1228
(assert (or (= p1228 1) (= p1228 2)))
; range_1232
(assert (or (= p1232 1) (= p1232 2) (= p1232 3)))
; range_1236
(assert (or (= p1236 1) (= p1236 2) (= p1236 3) (= p1236 4)))
; same_3
(assert (and (= (= p1206 1) (= p1225 3)) (= (= p1206 1) (= p1236 4))))
; same_10
(assert (= (= p1219 2) (= p1224 5)))
; same_11
(assert (= (= p1221 1) (= p1232 2)))
; same_13
(assert (= (= p1224 1) (= p1232 3)))
; same_18
(assert (= (= p1225 2) (= p1236 3)))
; limit
(assert (<= (+ (ite (= p1204 1) 1 0) (ite (= p1204 2) 1 0) (ite (= p1206 1) 1 0) (ite (= p1206 2) 1 0) (ite (= p1206 3) 1 0) (ite (= p1206 4) 1 0) (ite (= p1216 1) 1 0) (ite (= p1216 2) 1 0) (ite (= p1219 1) 1 0) (ite (= p1219 2) 1 0) (ite (= p1221 1) 1 0) (ite (= p1221 2) 1 0) (ite (= p1224 1) 1 0) (ite (= p1224 2) 1 0) (ite (= p1224 3) 1 0) (ite (= p1224 4) 1 0) (ite (= p1225 1) 1 0) (ite (= p1225 2) 1 0) (ite (= p1225 4) 1 0) (ite (= p1225 5) 1 0) (ite (= p1228 1) 1 0) (ite (= p1228 2) 1 0) (ite (= p1232 1) 1 0) (ite (= p1236 1) 1 0) (ite (= p1236 2) 1 0)) 6))
; claim
(assert (not (= p1224 1)))
(check-sat)
(get-value (p1204 p1206 p1216 p1219 p1221 p1224 p1225 p1228 p1232 p1236))
(reset)
