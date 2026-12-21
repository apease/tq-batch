# TQ batch report 20261212-170049

Started 2026-12-12 17:00, finished 2026-12-12 17:32; budget 4h00m, used 31m21s.  62 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver.

Stopped because: a contradiction was found (contradiction.md).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 62 | 44 | 36 | 0 | 26 | 0 | 0 | 0 |
| E | 62 | 36 | 28 | 0 | 34 | 0 | 0 | 0 |
| SUPr | 62 | 33 | 25 | 25 | 37 | 0 | 0 | 0 |
| cvc5 | 62 | 35 | 27 | 0 | 34 | 0 | 1 | 0 |
| iProver | 62 | 40 | 32 | 0 | 29 | 0 | 1 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees |
|---|---:|---:|---:|---:|---:|---:|
| spatial | 11 | 11 | 11 | 10 | 11 | 11 |
| sumo | 22 | 19 | 11 | 17 | 10 | 16 |
| temporal | 17 | 2 | 2 | 1 | 2 | 2 |
| winograd | 12 | 12 | 12 | 5 | 12 | 11 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

25 TQs were proved by no prover, and 1 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 6 | 6 | 5 | 5 | 5 | 6 |
| proof steps | 11–25 | 21 | 21 | 16 | 17 | 16 | 20 |
| proof steps | 26–50 | 8 | 8 | 7 | 2 | 6 | 5 |
| proof steps | 51–100 | 1 | 1 | 0 | 0 | 0 | 1 |
| symbols | 1–5 | 7 | 7 | 6 | 5 | 6 | 7 |
| symbols | 6–10 | 18 | 18 | 14 | 14 | 14 | 17 |
| symbols | 11–20 | 9 | 9 | 7 | 4 | 6 | 6 |
| symbols | 21–40 | 1 | 1 | 0 | 0 | 0 | 1 |
| symbols | unknown | 1 | 1 | 1 | 1 | 1 | 1 |
| higher-order relations | no | 36 | 36 | 28 | 24 | 27 | 32 |
| numbers | yes | 2 | 2 | 2 | 1 | 2 | 2 |
| numbers | no | 34 | 34 | 26 | 23 | 25 | 30 |
| arithmetic | no | 36 | 36 | 28 | 24 | 27 | 32 |
| all axioms Horn | yes | 26 | 26 | 19 | 21 | 18 | 24 |
| all axioms Horn | no | 10 | 10 | 9 | 3 | 9 | 8 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 36 | 24 | 9 | 0 | 2 | 0 | 27 |
| E | 28 | 17 | 8 | 0 | 2 | 0 | 19 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 27 | - | 8 | 0 | 2 | 0 | 20 |
| iProver | 32 | 17 | 8 | 0 | 2 | 0 | 24 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–1000 | 7 | 6 | 2 | 5 | 2 | 4 |
| 1001–10000 | 11 | 9 | 5 | 9 | 5 | 9 |
| 10001–20000 | 38 | 23 | 23 | 15 | 23 | 22 |
| 20001–50000 | 2 | 2 | 2 | 1 | 2 | 2 |
| > 50000 | 4 | 4 | 4 | 3 | 3 | 3 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–500 | 7 | 6 | 2 | 5 | 2 | 4 |
| 501–2000 | 11 | 9 | 5 | 9 | 5 | 9 |
| 2001–5000 | 40 | 25 | 25 | 16 | 25 | 24 |
| > 10000 | 4 | 4 | 4 | 3 | 3 | 3 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ZoneRepairPolicy.kif | 15 | 16 | 1 | 1 | 0 | 0 | 0 | 1 |
| NetworkRelations.kif | 23 | 15 | 1 | 1 | 0 | 1 | 0 | 1 |
| COLREG.kif | 616 | 202 | 5 | 4 | 2 | 4 | 2 | 2 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 11 | 9 | 5 | 9 | 5 | 9 |
| Merge + MILO | 15910 | 3753 | 6 | 6 | 6 | 6 | 6 | 6 |
| Merge + MILO + background.kif | 15932 | 3753 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 11 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 6 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 17409 | 4137 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 3 | 3 | 3 | 0 | 3 | 2 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 19112 | 4244 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 19199 | 4263 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 19587 | 4381 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 1 | 1 | 1 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 4 | 4 | 4 | 3 | 3 | 3 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkRelations.kif | 15 | 23 | 1 | 1 | 0 | 1 | 0 | 1 |
| ZoneRepairPolicy.kif | 16 | 15 | 1 | 1 | 0 | 0 | 0 | 1 |
| COLREG.kif | 202 | 616 | 5 | 4 | 2 | 4 | 2 | 2 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 11 | 9 | 5 | 9 | 5 | 9 |
| Merge + MILO | 3753 | 15910 | 6 | 6 | 6 | 6 | 6 | 6 |
| Merge + MILO + background.kif | 3753 | 15932 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 11 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 6 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 4137 | 17409 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 3 | 3 | 3 | 0 | 3 | 2 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 4244 | 19112 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 4263 | 19199 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 4381 | 19587 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 1 | 1 | 1 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 4 | 4 | 4 | 3 | 3 | 3 |

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---|---|---|---|---|---|
| spatial | H1_scene_consistent | no | T/O | T/O | GaveUp | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 1.8s | Thm 5.2s | Thm* 1.0s | Thm 1.4s | Thm 3.1s |
| spatial | SP011_vase_on_shelf_above_desk | yes | Thm 1.0s | Thm 1.0s | Thm* 1.1s | Thm 0.8s | Thm 1.4s |
| spatial | SP013_shower_above_floor | yes | Thm 1.1s | Thm 1.0s | Thm* 0.9s | Thm 0.6s | Thm 1.1s |
| spatial | SP023_right_of_and_left_of | yes | Thm 1.0s | Thm 1.0s | Thm* 1.1s | Thm 0.7s | Thm 1.2s |
| spatial | SP026_north_and_south | yes | Thm 1.1s | Thm 0.9s | Thm* 0.9s | Thm 0.6s | Thm 1.1s |
| spatial | SP041_painting_on_fridge | yes | Thm 2.1s | Thm 1.1s | GaveUp | Thm 3.0s | Thm 1.9s |
| spatial | SP045_island_neighbor_not_land | yes | Thm 1.0s | Thm 0.9s | Thm* 0.8s | Thm 0.3s | Thm 0.4s |
| spatial | SP052_truck_box_pencil_size | yes | Thm 1.2s | Thm 1.3s | Thm* 1.1s | Thm 1.7s | Thm 1.6s |
| spatial | SP055_cow_outside_paddock | yes | Thm 1.0s | Thm 1.1s | Thm* 1.0s | Thm 1.1s | Thm 2.1s |
| spatial | SP061_hole_connected_to_host | yes | Thm 0.9s | Thm 0.9s | Thm* 0.9s | Thm 0.3s | Thm 0.5s |
| sumo | COLREG_Deontic_2_prohibition_does_not_pass_to_other_classes_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | COLREG_Rule15_3_circumstances_not_stated_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | COLREG_S1_1_LINK6_obligatoryNextAction_LKC_MCB_MaintainCourseAndSpeed | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Unknown |
| sumo | COLREG_S1_3_CQ2_showingPortAspect_LKC_MCB | yes | T/O | GaveUp | CSat | GaveUp | Unknown |
| sumo | COLREG_S2_5_CQ1_not_overtakingSituation_LKC_MCB | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Unknown |
| sumo | NET03_asymmetric_subnetwork | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.0s |
| sumo | ROE107n_series63b_recorded_gives_no_prohibition_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE131_series60_fcr_warning_prohibited_by_63a | yes | CSat | GaveUp | Thm* 0.6s | GaveUp | CSat |
| sumo | ROE142_series93_restrictive_default | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.3s |
| sumo | ROE21_series60_lex_specialis | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.3s |
| sumo | ROE35_purpose_and_means | yes | Thm 0.7s | GaveUp | CSat | GaveUp | Thm 1.1s |
| sumo | ROE52_incidental_effect_not_target | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.2s |
| sumo | ROE57b_content_is_not_approval_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE64b_confining_may_be_unbounded | no | CSat | GaveUp | CSat | GaveUp | Sat |
| sumo | ROE71n_series62b_other_unit_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE98n_series52_measure_not_in_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE07_class_derivation | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | SP03 | yes | Thm 3.4s | Thm 3.5s | Thm* 3.2s | Thm 1.2s | Thm 1.2s |
| sumo | TQG19 | yes | Thm 3.2s | Thm 3.3s | Thm* 2.8s | Thm 0.0s | Thm 0.0s |
| sumo | TQG2 | yes | Thm 3.5s | Thm 3.8s | Thm* 3.4s | CONTRA | CONTRA |
| sumo | TQG37 | yes | Thm 3.9s | Thm 4.0s | GaveUp | Thm 2.3s | Thm 0.5s |
| sumo | ZRP04_closed_role_requirements_satisfied | yes | Thm 0.5s | GaveUp | GaveUp | GaveUp | Thm 0.1s |
| temporal | test_accel_decade_r | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_leap_def_2024 | yes | Thm 1.0s | Thm 1.0s | Thm* 1.0s | Thm 0.4s | Thm 0.3s |
| temporal | test_sub_5 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_wk_2032_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | q6_feb2000_is_29 | yes | Thm 0.9s | Thm 0.9s | GaveUp | Thm 0.3s | Thm 0.3s |
| temporal | q8_fifth_thursday_feb2024_unique | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | WP038_drive_arrival | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP080_dst_end_day_length | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP088_paydays_january_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP021_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP025_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP084_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP011_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP030_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP064_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP094_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP096_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| winograd | WSC002_councilmen_advocated_violence | yes | Thm 2.5s | Thm 8.8s | GaveUp | Thm 4.7s | T/O |
| winograd | WSC004_suitcase_too_small | yes | Thm 1.0s | Thm 1.0s | GaveUp | Thm 0.6s | Thm 5.0s |
| winograd | WSC006_susan_gave_help | yes | Thm 1.2s | Thm 3.7s | GaveUp | Thm 0.9s | Thm 14.0s |
| winograd | WSC010_witness_reluctant_to_answer | yes | Thm 1.0s | Thm 1.9s | Thm* 1.1s | Thm 0.7s | Thm 4.3s |
| winograd | WSC011_truck_going_fast | yes | Thm 1.2s | Thm 1.3s | Thm* 1.5s | Thm 0.6s | Thm 1.7s |
| winograd | WSC015_man_so_weak | yes | Thm 1.8s | Thm 1.5s | Thm* 1.0s | Thm 0.9s | Thm 1.7s |
| winograd | WSC019_john_so_short | yes | Thm 1.7s | Thm 1.8s | Thm* 1.8s | Thm 1.4s | Thm 2.2s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 1.0s | Thm 1.1s | GaveUp | Thm 1.2s | Thm 1.2s |
| winograd | WSC054_oak_right_of_house | yes | Thm 1.3s | Thm 1.6s | GaveUp | Thm 2.8s | Thm 8.8s |
| winograd | WSC065_concert_continued_but | yes | Thm 1.2s | Thm 1.3s | GaveUp | Thm 0.6s | Thm 0.4s |
| winograd | WSC068_knife_in_drawer | yes | Thm 3.5s | Thm 1.5s | GaveUp | Thm 0.9s | Thm 1.5s |
| winograd | WSC072_backpack_lighter | yes | Thm 1.4s | Thm 1.2s | Thm* 1.4s | Thm 0.9s | Thm 1.3s |
