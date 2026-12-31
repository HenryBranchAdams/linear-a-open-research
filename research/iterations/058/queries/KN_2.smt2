(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const z Real)
(declare-const f Real)
(declare-const g Real)
(declare-const h Real)
(declare-const i Real)
; four-type candidates
(assert (or (and (= x 3) (= y 45) (= a 1) (= b 11) (= c 6) (= d 43) (= e 34) (= z 10)) (and (= x 37) (= y 43) (= a 2) (= b 7) (= c 25) (= d 40) (= e 8) (= z 24))))
; short form
(assert (or (and (= f 1) (= g 5) (= h 26) (= d 43)) (and (= f 1) (= g 11) (= h 6) (= d 43)) (and (= f 1) (= g 12) (= h 46) (= d 40)) (and (= f 1) (= g 15) (= h 13) (= d 43)) (and (= f 1) (= g 19) (= h 7) (= d 40)) (and (= f 1) (= g 20) (= h 31) (= d 43)) (and (= f 1) (= g 21) (= h 8) (= d 43)) (and (= f 1) (= g 22) (= h 46) (= d 43)) (and (= f 1) (= g 25) (= h 2) (= d 40)) (and (= f 1) (= g 25) (= h 46) (= d 43)) (and (= f 1) (= g 32) (= h 40) (= d 43)) (and (= f 2) (= g 7) (= h 25) (= d 40)) (and (= f 2) (= g 7) (= h 49) (= d 43)) (and (= f 3) (= g 10) (= h 36) (= d 43)) (and (= f 6) (= g 17) (= h 8) (= d 40)) (and (= f 6) (= g 25) (= h 50) (= d 40)) (and (= f 6) (= g 32) (= h 24) (= d 40)) (and (= f 6) (= g 32) (= h 24) (= d 43)) (and (= f 6) (= g 33) (= h 36) (= d 40)) (and (= f 6) (= g 34) (= h 45) (= d 40)) (and (= f 6) (= g 41) (= h 32) (= d 40)) (and (= f 6) (= g 45) (= h 16) (= d 40)) (and (= f 7) (= g 2) (= h 31) (= d 40)) (and (= f 7) (= g 31) (= h 13) (= d 43)) (and (= f 10) (= g 2) (= h 7) (= d 43)) (and (= f 10) (= g 13) (= h 3) (= d 40)) (and (= f 10) (= g 17) (= h 21) (= d 43)) (and (= f 10) (= g 19) (= h 26) (= d 43)) (and (= f 10) (= g 20) (= h 45) (= d 40)) (and (= f 10) (= g 31) (= h 15) (= d 43)) (and (= f 10) (= g 31) (= h 19) (= d 40)) (and (= f 12) (= g 33) (= h 20) (= d 43)) (and (= f 12) (= g 40) (= h 20) (= d 43)) (and (= f 13) (= g 36) (= h 15) (= d 43)) (and (= f 14) (= g 33) (= h 36) (= d 43)) (and (= f 14) (= g 40) (= h 7) (= d 43)) (and (= f 16) (= g 33) (= h 46) (= d 40)) (and (= f 20) (= g 33) (= h 46) (= d 43)) (and (= f 23) (= g 36) (= h 26) (= d 43)) (and (= f 25) (= g 33) (= h 36) (= d 40)) (and (= f 25) (= g 34) (= h 7) (= d 40)) (and (= f 25) (= g 36) (= h 46) (= d 40)) (and (= f 26) (= g 35) (= h 10) (= d 43)) (and (= f 30) (= g 33) (= h 8) (= d 43)) (and (= f 32) (= g 45) (= h 10) (= d 40)) (and (= f 37) (= g 33) (= h 19) (= d 40)) (and (= f 38) (= g 8) (= h 15) (= d 43)) (and (= f 39) (= g 12) (= h 33) (= d 40)) (and (= f 39) (= g 12) (= h 33) (= d 43)) (and (= f 40) (= g 31) (= h 16) (= d 43)) (and (= f 40) (= g 46) (= h 13) (= d 43)) (and (= f 43) (= g 45) (= h 19) (= d 40)) (and (= f 44) (= g 15) (= h 7) (= d 40)) (and (= f 46) (= g 31) (= h 47) (= d 40)) (and (= f 47) (= g 5) (= h 35) (= d 40)) (and (= f 47) (= g 31) (= h 20) (= d 43))))
; linker
(assert (or (and (= g 10) (= a 1) (= i 19)) (and (= g 12) (= a 2) (= i 24)) (and (= g 12) (= a 2) (= i 34)) (and (= g 13) (= a 1) (= i 40)) (and (= g 28) (= a 2) (= i 34)) (and (= g 35) (= a 2) (= i 43)) (and (= g 44) (= a 2) (= i 31))))
; all signs different
(assert (and (not (= x y)) (not (= x a)) (not (= x b)) (not (= x c)) (not (= x d)) (not (= x e)) (not (= x z)) (not (= x f)) (not (= x g)) (not (= x h)) (not (= x i)) (not (= y a)) (not (= y b)) (not (= y c)) (not (= y d)) (not (= y e)) (not (= y z)) (not (= y f)) (not (= y g)) (not (= y h)) (not (= y i)) (not (= a b)) (not (= a c)) (not (= a d)) (not (= a e)) (not (= a z)) (not (= a f)) (not (= a g)) (not (= a h)) (not (= a i)) (not (= b c)) (not (= b d)) (not (= b e)) (not (= b z)) (not (= b f)) (not (= b g)) (not (= b h)) (not (= b i)) (not (= c d)) (not (= c e)) (not (= c z)) (not (= c f)) (not (= c g)) (not (= c h)) (not (= c i)) (not (= d e)) (not (= d z)) (not (= d f)) (not (= d g)) (not (= d h)) (not (= d i)) (not (= e z)) (not (= e f)) (not (= e g)) (not (= e h)) (not (= e i)) (not (= z f)) (not (= z g)) (not (= z h)) (not (= z i)) (not (= f g)) (not (= f h)) (not (= f i)) (not (= g h)) (not (= g i)) (not (= h i))))
; exclude assignment 1
(assert (not (and (= x 37) (= y 43) (= a 2) (= b 7) (= c 25) (= d 40) (= e 8) (= z 24) (= f 1) (= g 12) (= h 46) (= i 34))))
; exclude assignment 2
(assert (not (and (= x 37) (= y 43) (= a 2) (= b 7) (= c 25) (= d 40) (= e 8) (= z 24) (= f 39) (= g 12) (= h 33) (= i 34))))
(check-sat)
