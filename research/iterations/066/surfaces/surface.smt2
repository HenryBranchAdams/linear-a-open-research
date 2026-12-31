; stone_surface_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; stone_surface_strict
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; APZa1
(assert (= present 1))
; IOZa16
(assert (= absent 1))
; IOZa2
(assert (= present 1))
; IOZa6
(assert (= present 1))
; KYZa2
(assert (= absent 0))
; PKZa11
(assert (= present 1))
; PKZa27
(assert (= absent 0))
; PKZa8
(assert (= absent 0))
; PSZa2
(assert (= present 0))
; SYZa10
(assert (= absent 0))
; SYZa2
(assert (= present 0))
; SYZa4
(assert (= present 1))
; SYZa6
(assert (= absent 1))
; SYZa9
(assert (= absent 1))
; TLZa1
(assert (= present 0))
; VRYZa1
(assert (= absent 0))
(check-sat)
(reset)
; stone_surface_minimum
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1)) 6))
(check-sat)
(get-value (absent present))
(reset)
; stone_surface_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; better
(assert (< (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1)) 6))
(check-sat)
(reset)
; stone_surface_registered_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1)) 6))
; claim
(assert (and (= absent 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; stone_surface_registered_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1)) 6))
; claim
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(reset)
; stone_surface_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1)) 6))
; exclude_1
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(reset)
; stone_form_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; stone_form_strict
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; APZa1
(assert (= present 1))
; IOZa12
(assert (= absent 1))
; IOZa16
(assert (= absent 1))
; IOZa2
(assert (= present 1))
; IOZa3
(assert (= present 1))
; IOZa6
(assert (= present 0))
; IOZa7
(assert (= present 1))
; KNZa10
(assert (= absent 1))
; KYZa2
(assert (= absent 0))
; PKZa10
(assert (= absent 1))
; PKZa11
(assert (= present 1))
; PKZa12
(assert (= present 1))
; PKZa18
(assert (= absent 1))
; PKZa27
(assert (= absent 1))
; PKZa8
(assert (= absent 1))
; PRZa1
(assert (= absent 0))
; PSZa2
(assert (= present 1))
; SYZa10
(assert (= absent 1))
; SYZa2
(assert (= present 1))
; SYZa4
(assert (= present 1))
; SYZa6
(assert (= absent 1))
; SYZa9
(assert (= absent 1))
; TLZa1
(assert (= present 0))
; VRYZa1
(assert (= absent 1))
(check-sat)
(reset)
; stone_form_minimum
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1)) 4))
(check-sat)
(get-value (absent present))
(reset)
; stone_form_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; better
(assert (< (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1)) 4))
(check-sat)
(reset)
; stone_form_registered_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1)) 4))
; claim
(assert (and (= absent 0) (= present 1)))
(check-sat)
(reset)
; stone_form_registered_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1)) 4))
; claim
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(get-value (absent present))
(reset)
; stone_form_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1)) 4))
; exclude_1
(assert (not (and (= absent 1) (= present 1))))
(check-sat)
(reset)
; field_surface_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; field_surface_strict
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; APZa1
(assert (= present 1))
; IOZa16
(assert (= absent 1))
; IOZa2
(assert (= present 1))
; IOZa6
(assert (= present 1))
; KNZa10
(assert (= absent 1))
; KYZa2
(assert (= absent 0))
; PKZa11
(assert (= present 1))
; PKZa12
(assert (= present 1))
; PKZa27
(assert (= absent 0))
; PKZa8
(assert (= absent 0))
; PRZa1
(assert (= absent 1))
; PSZa2
(assert (= present 0))
; SYZa10
(assert (= absent 0))
; SYZa2
(assert (= present 0))
; SYZa4
(assert (= present 1))
; SYZa6
(assert (= absent 1))
; SYZa9
(assert (= absent 1))
; TLZa1
(assert (= present 0))
; TYZb4
(assert (= absent 1))
; VRYZa1
(assert (= absent 0))
; ZAZb3
(assert (= present 1))
(check-sat)
(reset)
; field_surface_minimum
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
(check-sat)
(get-value (absent present))
(reset)
; field_surface_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; better
(assert (< (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
(check-sat)
(reset)
; field_surface_registered_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; claim
(assert (and (= absent 0) (= present 1)))
(check-sat)
(reset)
; field_surface_registered_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; claim
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(get-value (absent present))
(reset)
; field_surface_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; exclude_1
(assert (not (and (= absent 1) (= present 1))))
(check-sat)
(reset)
; field_sign_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; field_sign_strict
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; APZa1
(assert (= present 1))
; IOZa16
(assert (= absent 1))
; IOZa2
(assert (= present 1))
; IOZa6
(assert (= present 1))
; KNZa10
(assert (= absent 1))
; KYZa2
(assert (= absent 0))
; PKZa11
(assert (= present 1))
; PKZa12
(assert (= present 1))
; PKZa27
(assert (= absent 0))
; PKZa8
(assert (= absent 0))
; PRZa1
(assert (= absent 1))
; PSZa2
(assert (= present 0))
; SYZa10
(assert (= absent 0))
; SYZa2
(assert (= present 0))
; SYZa4
(assert (= present 1))
; SYZa6
(assert (= absent 1))
; SYZa9
(assert (= absent 1))
; TLZa1
(assert (= present 0))
; TYZb4
(assert (= present 1))
; VRYZa1
(assert (= absent 0))
; ZAZb3
(assert (= present 1))
(check-sat)
(reset)
; field_sign_minimum
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
(check-sat)
(get-value (absent present))
(reset)
; field_sign_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; better
(assert (< (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
(check-sat)
(reset)
; field_sign_registered_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; claim
(assert (and (= absent 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; field_sign_registered_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; claim
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(get-value (absent present))
(reset)
; field_sign_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; exclude_1
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(get-value (absent present))
(reset)
; field_sign_block_2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= present 1) 0 1)) 8))
; exclude_1
(assert (not (and (= absent 0) (= present 1))))
; exclude_2
(assert (not (and (= absent 1) (= present 1))))
(check-sat)
(reset)
; field_open_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
(check-sat)
(get-value (absent present))
(reset)
; field_open_strict
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; APZa1
(assert (= absent 1))
; IOZa16
(assert (= absent 1))
; IOZa2
(assert (= present 1))
; IOZa6
(assert (= absent 1))
; KNZa10
(assert (= absent 1))
; KYZa2
(assert (= absent 0))
; PKZa11
(assert (= absent 1))
; PKZa12
(assert (= present 1))
; PKZa27
(assert (= absent 0))
; PKZa8
(assert (= absent 0))
; PRZa1
(assert (= absent 1))
; PSZa2
(assert (= absent 0))
; SYZa10
(assert (= absent 0))
; SYZa2
(assert (= present 0))
; SYZa4
(assert (= present 1))
; SYZa6
(assert (= absent 1))
; SYZa9
(assert (= absent 1))
; TLZa1
(assert (= present 0))
; TYZb4
(assert (= absent 1))
; VRYZa1
(assert (= absent 0))
; ZAZb3
(assert (= absent 1))
(check-sat)
(reset)
; field_open_minimum
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1)) 8))
(check-sat)
(get-value (absent present))
(reset)
; field_open_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; better
(assert (< (+ (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1)) 8))
(check-sat)
(reset)
; field_open_registered_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1)) 8))
; claim
(assert (and (= absent 0) (= present 1)))
(check-sat)
(reset)
; field_open_registered_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1)) 8))
; claim
(assert (not (and (= absent 0) (= present 1))))
(check-sat)
(get-value (absent present))
(reset)
; field_open_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const absent Real)
(declare-const present Real)
; D_absent
(assert (or (= absent 0) (= absent 1)))
; D_present
(assert (or (= present 0) (= present 1)))
; minimum
(assert (<= (+ (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= present 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 0) 0 1) (ite (= present 0) 0 1) (ite (= present 1) 0 1) (ite (= absent 1) 0 1) (ite (= absent 1) 0 1) (ite (= present 0) 0 1) (ite (= absent 1) 0 1) (ite (= absent 0) 0 1) (ite (= absent 1) 0 1)) 8))
; exclude_1
(assert (not (and (= absent 1) (= present 1))))
(check-sat)
(reset)
; single_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5) (= slot 6)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7)))
(check-sat)
(get-value (slot sequence))
(reset)
; single_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5) (= slot 6)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7)))
; form_1
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 4))))
; form_2
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_3
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_4
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1)) (and (= slot 6) (= sequence 3))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7))))
(check-sat)
(get-value (slot sequence))
(reset)
; single_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5) (= slot 6)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7)))
; form_1
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 4))))
; form_2
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_3
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_4
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1)) (and (= slot 6) (= sequence 3))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7))))
; exclude_1
(assert (not (and (= slot 3) (= sequence 2))))
(check-sat)
(get-value (slot sequence))
(reset)
; single_block_2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5) (= slot 6)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7)))
; form_1
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 4))))
; form_2
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_3
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 5))))
; form_4
(assert (or (and (= slot 2) (= sequence 6)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7)) (and (= slot 5) (= sequence 1)) (and (= slot 6) (= sequence 3))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 7))))
; exclude_1
(assert (not (and (= slot 3) (= sequence 2))))
; exclude_2
(assert (not (and (= slot 4) (= sequence 7))))
(check-sat)
(reset)
; double_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
(check-sat)
(get-value (slot sequence))
(reset)
; double_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_4
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
(check-sat)
(get-value (slot sequence))
(reset)
; double_pair_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_4
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; claim
(assert (and (= slot 3) (= sequence 2)))
(check-sat)
(get-value (slot sequence))
(reset)
; double_pair_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_4
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; claim
(assert (not (and (= slot 3) (= sequence 2))))
(check-sat)
(reset)
; double_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_4
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; exclude_1
(assert (not (and (= slot 3) (= sequence 2))))
(check-sat)
(reset)
; triple_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5)))
(check-sat)
(get-value (slot sequence))
(reset)
; triple_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5)))
; form_1
(assert (or (and (= slot 2) (= sequence 4)) (and (= slot 3) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 4)) (and (= slot 3) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 4)) (and (= slot 3) (= sequence 3))))
; form_4
(assert (or (and (= slot 2) (= sequence 4)) (and (= slot 3) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 5))))
; form_6
(assert (and (= slot 2) (= sequence 0)))
(check-sat)
(reset)
; without_common_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
(check-sat)
(get-value (slot sequence))
(reset)
; without_common_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_4
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
(check-sat)
(get-value (slot sequence))
(reset)
; without_common_pair_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_4
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; claim
(assert (and (= slot 3) (= sequence 2)))
(check-sat)
(get-value (slot sequence))
(reset)
; without_common_pair_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_4
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; claim
(assert (not (and (= slot 3) (= sequence 2))))
(check-sat)
(reset)
; without_common_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6)))
; form_1
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 5))))
; form_2
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 6))))
; form_3
(assert (or (and (= slot 2) (= sequence 3)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4))))
; form_4
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2)) (and (= slot 4) (= sequence 4)) (and (= slot 5) (= sequence 1))))
; form_5
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 2))))
; exclude_1
(assert (not (and (= slot 3) (= sequence 2))))
(check-sat)
(reset)
; left_edge_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4)))
(check-sat)
(get-value (slot sequence))
(reset)
; left_edge_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4)))
; form_1
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 3))))
; form_2
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 4))))
; form_3
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 1))))
(check-sat)
(get-value (slot sequence))
(reset)
; left_edge_pair_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4)))
; form_1
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 3))))
; form_2
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 4))))
; form_3
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 1))))
; claim
(assert (and (= slot 3) (= sequence 1)))
(check-sat)
(get-value (slot sequence))
(reset)
; left_edge_pair_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4)))
; form_1
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 3))))
; form_2
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 4))))
; form_3
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 1))))
; claim
(assert (not (and (= slot 3) (= sequence 1))))
(check-sat)
(reset)
; left_edge_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4)))
; form_1
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 3))))
; form_2
(assert (or (and (= slot 2) (= sequence 2)) (and (= slot 3) (= sequence 1)) (and (= slot 4) (= sequence 4))))
; form_3
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 1))))
; exclude_1
(assert (not (and (= slot 3) (= sequence 1))))
(check-sat)
(reset)
; ATA_only_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
(check-sat)
(get-value (slot sequence))
(reset)
; ATA_only_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
(check-sat)
(get-value (slot sequence))
(reset)
; ATA_only_pair_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; claim
(assert (and (= slot 3) (= sequence 0)))
(check-sat)
(get-value (slot sequence))
(reset)
; ATA_only_pair_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; claim
(assert (not (and (= slot 3) (= sequence 0))))
(check-sat)
(get-value (slot sequence))
(reset)
; ATA_only_block_1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; exclude_1
(assert (not (and (= slot 2) (= sequence 1))))
(check-sat)
(get-value (slot sequence))
(reset)
; ATA_only_block_2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 2))))
; form_2
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; form_3
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 0)) (and (= slot 4) (= sequence 3))))
; exclude_1
(assert (not (and (= slot 2) (= sequence 1))))
; exclude_2
(assert (not (and (= slot 3) (= sequence 0))))
(check-sat)
(reset)
; TI_variant_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7) (= sequence 8)))
(check-sat)
(get-value (slot sequence))
(reset)
; TI_variant_common
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7) (= sequence 8)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 4)) (and (= slot 4) (= sequence 8))))
; form_2
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 7))))
; form_3
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_4
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_5
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6)) (and (= slot 5) (= sequence 2))))
; form_7
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3))))
(check-sat)
(reset)
; TI_variant_pair_yes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7) (= sequence 8)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 4)) (and (= slot 4) (= sequence 8))))
; form_2
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 7))))
; form_3
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_4
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_5
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6)) (and (= slot 5) (= sequence 2))))
; form_7
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3))))
; claim
(assert (and (= slot 3) (= sequence 3)))
(check-sat)
(reset)
; TI_variant_pair_no
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const slot Real)
(declare-const sequence Real)
; D_slot
(assert (or (= slot 2) (= slot 3) (= slot 4) (= slot 5)))
; D_sequence
(assert (or (= sequence 0) (= sequence 1) (= sequence 2) (= sequence 3) (= sequence 4) (= sequence 5) (= sequence 6) (= sequence 7) (= sequence 8)))
; form_1
(assert (or (and (= slot 2) (= sequence 1)) (and (= slot 3) (= sequence 4)) (and (= slot 4) (= sequence 8))))
; form_2
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 7))))
; form_3
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_4
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 8))))
; form_5
(assert (or (and (= slot 2) (= sequence 5)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6))))
; form_6
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3)) (and (= slot 4) (= sequence 6)) (and (= slot 5) (= sequence 2))))
; form_7
(assert (or (and (= slot 2) (= sequence 0)) (and (= slot 3) (= sequence 3))))
; claim
(assert (not (and (= slot 3) (= sequence 3))))
(check-sat)
(reset)
