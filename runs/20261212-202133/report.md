# TQ batch report 20261212-202133

Started 2026-12-12 20:21, finished 2026-12-12 20:59; budget 38m00s, used 37m27s.  73 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver.

Stopped because: the time budget was spent (37m27s used).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 73 | 47 | 41 | 0 | 32 | 0 | 0 | 0 |
| E | 73 | 41 | 35 | 0 | 38 | 0 | 0 | 0 |
| SUPr | 73 | 39 | 33 | 33 | 40 | 0 | 0 | 0 |
| cvc5 | 73 | 42 | 36 | 0 | 37 | 0 | 0 | 0 |
| iProver | 73 | 46 | 40 | 0 | 33 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees |
|---|---:|---:|---:|---:|---:|---:|
| spatial | 18 | 17 | 17 | 15 | 17 | 17 |
| sumo | 26 | 16 | 10 | 17 | 10 | 15 |
| temporal | 16 | 1 | 1 | 1 | 2 | 1 |
| winograd | 13 | 13 | 13 | 6 | 13 | 13 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

30 TQs were proved by no prover, and 1 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 8 | 8 | 7 | 8 | 7 | 8 |
| proof steps | 11–25 | 25 | 25 | 24 | 18 | 24 | 25 |
| proof steps | 26–50 | 7 | 7 | 4 | 4 | 4 | 7 |
| proof steps | 51–100 | 1 | 1 | 0 | 1 | 0 | 0 |
| proof steps | unknown (cvc5 core only) | 1 | 0 | 0 | 1 | 1 | 0 |
| symbols | 1–5 | 9 | 9 | 9 | 9 | 9 | 9 |
| symbols | 6–10 | 27 | 26 | 24 | 19 | 25 | 26 |
| symbols | 11–20 | 6 | 6 | 2 | 4 | 2 | 5 |
| higher-order relations | no | 42 | 41 | 35 | 32 | 36 | 40 |
| numbers | yes | 1 | 0 | 0 | 1 | 1 | 0 |
| numbers | no | 41 | 41 | 35 | 31 | 35 | 40 |
| arithmetic | no | 42 | 41 | 35 | 32 | 36 | 40 |
| all axioms Horn | yes | 29 | 28 | 23 | 27 | 24 | 28 |
| all axioms Horn | no | 13 | 13 | 12 | 5 | 12 | 12 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 41 | 25 | 8 | 0 | 1 | 0 | 27 |
| E | 35 | 17 | 8 | 0 | 0 | 0 | 22 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 36 | - | 8 | 0 | 2 | 1 | 25 |
| iProver | 40 | 17 | 8 | 0 | 1 | 1 | 27 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–1000 | 5 | 2 | 1 | 2 | 1 | 1 |
| 1001–10000 | 11 | 9 | 5 | 9 | 5 | 9 |
| 10001–20000 | 42 | 26 | 26 | 20 | 27 | 26 |
| 20001–50000 | 5 | 5 | 5 | 2 | 5 | 5 |
| > 50000 | 10 | 5 | 4 | 6 | 4 | 5 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–500 | 5 | 2 | 1 | 2 | 1 | 1 |
| 501–2000 | 11 | 9 | 5 | 9 | 5 | 9 |
| 2001–5000 | 46 | 30 | 30 | 22 | 31 | 30 |
| 5001–10000 | 1 | 1 | 1 | 0 | 1 | 1 |
| > 10000 | 10 | 5 | 4 | 6 | 4 | 5 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 5 | 9 | 2 | 0 | 0 | 0 | 0 | 0 |
| ZoneRepairPolicy.kif | 15 | 16 | 1 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 616 | 202 | 2 | 2 | 1 | 2 | 1 | 1 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 10 | 8 | 4 | 8 | 4 | 8 |
| Merge + ComputingBrands.kif + engineering.kif | 8590 | 1932 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 15910 | 3753 | 10 | 10 | 10 | 9 | 10 | 10 |
| Merge + MILO + background.kif | 15932 | 3753 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 11 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 4 | 0 | 0 | 1 | 1 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 5 | 5 | 5 | 2 | 5 | 5 |
| Merge + MILO + Objects.kif + Geography.kif | 19143 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 19165 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 22740 | 5562 | 1 | 1 | 1 | 0 | 1 | 1 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 10 | 5 | 4 | 6 | 4 | 5 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 9 | 5 | 2 | 0 | 0 | 0 | 0 | 0 |
| ZoneRepairPolicy.kif | 16 | 15 | 1 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 202 | 616 | 2 | 2 | 1 | 2 | 1 | 1 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 10 | 8 | 4 | 8 | 4 | 8 |
| Merge + ComputingBrands.kif + engineering.kif | 1932 | 8590 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 3753 | 15910 | 10 | 10 | 10 | 9 | 10 | 10 |
| Merge + MILO + background.kif | 3753 | 15932 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 11 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 4 | 0 | 0 | 1 | 1 | 0 |
| Merge + MILO + Food.kif | 4135 | 17230 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 5 | 5 | 5 | 2 | 5 | 5 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 1 | 1 | 1 | 0 | 1 | 1 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 4534 | 19143 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 4534 | 19165 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 5562 | 22740 | 1 | 1 | 1 | 0 | 1 | 1 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 10 | 5 | 4 | 6 | 4 | 5 |

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---|---|---|---|---|---|
| spatial | H4_cavity_untouched_from_outside | yes | Thm 1.8s | Thm 1.4s | GaveUp | Thm 1.1s | Thm 2.1s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O |
| spatial | SP004_dog_under_table | yes | Thm 1.5s | Thm 1.3s | Thm* 1.5s | Thm 0.9s | Thm 1.3s |
| spatial | SP013_shower_above_floor | yes | Thm 1.4s | Thm 1.6s | Thm* 1.7s | Thm 1.2s | Thm 1.8s |
| spatial | SP022_not_both_left_and_right | yes | Thm 1.4s | Thm 1.5s | Thm* 1.4s | Thm 1.1s | Thm 1.5s |
| spatial | SP026_north_and_south | yes | Thm 1.4s | Thm 1.5s | Thm* 1.7s | Thm 1.3s | Thm 1.5s |
| spatial | SP031_west_chain | yes | Thm 1.2s | Thm 1.1s | Thm* 1.2s | Thm 0.7s | Thm 1.5s |
| spatial | SP036_painting_meets_door | yes | Thm 1.2s | Thm 1.3s | Thm* 0.9s | Thm 0.9s | Thm 1.6s |
| spatial | SP038_meeting_is_not_overlapping | yes | Thm 1.2s | Thm 1.1s | Thm* 1.1s | Thm 0.3s | Thm 0.4s |
| spatial | SP040_bridge_connects_banks | yes | Thm 1.5s | Thm 2.6s | Thm* 1.4s | Thm 1.2s | Thm 2.7s |
| spatial | SP050_wheel_of_toy_in_box | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 12.7s | Thm 3.0s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 1.0s | Thm 1.0s | Thm* 0.9s | Thm 1.1s | Thm 1.7s |
| spatial | SP071_crater_has_host | yes | Thm 0.9s | Thm 0.9s | Thm* 0.9s | Thm 0.2s | Thm 0.4s |
| spatial | SP077_sand_is_not_corpuscular | yes | Thm 1.8s | Thm 1.8s | Thm* 1.5s | Thm 12.1s | Thm 6.5s |
| spatial | SP079_sand_bucket_size | yes | Thm 1.6s | Thm 1.8s | Thm* 1.3s | Thm 1.0s | Thm 2.4s |
| spatial | SP088_paint_part_of_surface | yes | Thm 1.9s | Thm 2.0s | Thm* 1.6s | Thm 0.9s | Thm 2.0s |
| spatial | SP093_lid_has_container | yes | Thm 0.9s | Thm 1.3s | Thm* 1.2s | Thm 0.8s | Thm 1.0s |
| spatial | SP100_tray_carries_glass | yes | Thm 1.6s | Thm 2.0s | Thm* 1.9s | Thm 1.0s | Thm 2.0s |
| sumo | Astronomy_2 | yes | T/O | T/O | CSat | CSat | CSat |
| sumo | Astronomy_4 | yes | CSat | CSat | CSat | T/O | T/O |
| sumo | COLREG_D7_CQ1_not_overtakingDuty_LKC_MCB | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Unknown |
| sumo | COLREG_Rule17_6_stand_on_may_act_not_obliged_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | Communications_2 | yes | T/O | T/O | GaveUp | T/O | T/O |
| sumo | ComputingBrands_1 | yes | Thm 0.8s | Thm 0.9s | Thm* 1.0s | Thm 9.8s | Thm 4.1s |
| sumo | NZ01_zone_has_containing_network | yes | CSat | CSat | CSat | CSat | CSat |
| sumo | NZ02_member_of_inner_is_member_of_outer | yes | CSat | CSat | CSat | CSat | CSat |
| sumo | PIP01_same_host | yes | CSat | CSat | CSat | T/O | T/O |
| sumo | ROE01_prohibition | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.3s |
| sumo | ROE132_series60_fcr_warning_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE29_selfdefense_default_overlap | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.7s |
| sumo | ROE32_means_closure_conflict | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE33n_means_measure_not_authority_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE36_measure_conflict | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.7s |
| sumo | ROE52c_targeted_civilian_damage_not_collateral_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE57c_denied_measure_not_approved_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE60_roe_is_proposition | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE61_military_of_nation_friendly | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.3s |
| sumo | TQG34 | yes | Thm 3.4s | Thm 3.5s | Thm* 3.0s | Thm 0.2s | Thm 0.1s |
| sumo | TQG36 | yes | T/O | T/O | Thm* 3.7s | T/O | T/O |
| sumo | TQG3_b | yes | Thm 3.4s | Thm 3.7s | Thm* 3.1s | Thm 0.8s | Thm 1.0s |
| sumo | TQG52 | no | Hang | GaveUp | GaveUp | GaveUp | T/O |
| sumo | TQG6 | yes | Thm 3.4s | Thm 3.6s | Thm* 3.0s | Thm 0.7s | Thm 1.0s |
| sumo | TQROW_withDomain | yes | Thm 5.4s | GaveUp | Thm* 4.9s | GaveUp | Thm 0.5s |
| sumo | ZRP02_unqualified_coagent | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| temporal | test_accel_quad_r | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_back_leap | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_cent_4_plus_1 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_fwd_M10_35 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_large_add | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_mar_back_leap | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_mix_m_short_fwd | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_sch_leap_1st_thu | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | q10_last_weekday_always_valid | yes | Thm 1.0s | Thm 1.1s | GaveUp | Thm 13.2s | Thm 0.4s |
| temporal | WP062_forty_week_course | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP023_assisted | yes | Hang | GaveUp | Thm* 1.3s | Thm 0.5s | T/O |
| temporal | WP059_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP075_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP089_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP065_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP074_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| winograd | WSC012_bus_going_slow | yes | Thm 1.3s | Thm 1.4s | Thm* 1.2s | Thm 0.7s | Thm 0.9s |
| winograd | WSC026_shelf_not_level | yes | Thm 1.0s | Thm 1.1s | Thm* 0.9s | Thm 0.4s | Thm 0.9s |
| winograd | WSC029_anna_did_better_studied | yes | Thm 1.1s | Thm 1.1s | Thm* 1.2s | Thm 0.6s | Thm 0.8s |
| winograd | WSC035_jim_yelled_upset | yes | Thm 1.1s | Thm 1.2s | Thm* 0.9s | Thm 0.5s | Thm 0.9s |
| winograd | WSC037_sack_above_moved_first | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 1.2s | Thm 2.2s |
| winograd | WSC047_sid_couldnt_convince | yes | Thm 1.8s | Thm 2.0s | Thm* 1.1s | Thm 0.9s | Thm 4.5s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 1.0s | Thm 1.4s | GaveUp | Thm 1.2s | Thm 1.2s |
| winograd | WSC056_see_garden_behind_wall | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 1.4s |
| winograd | WSC057_drain_cleaned | yes | Thm 1.5s | Thm 1.3s | GaveUp | Thm 0.7s | Thm 1.1s |
| winograd | WSC058_hair_removed | yes | Thm 1.2s | Thm 0.9s | GaveUp | Thm 0.7s | Thm 1.2s |
| winograd | WSC059_meeting_was_short | yes | Thm 1.0s | Thm 1.2s | GaveUp | Thm 0.5s | Thm 0.5s |
| winograd | WSC066_rain_continued_and | yes | Thm 1.5s | Thm 2.5s | GaveUp | Thm 0.5s | Thm 2.4s |
| winograd | WSC077_bob_generous | yes | Thm 0.9s | Thm 1.1s | Thm* 0.9s | Thm 0.4s | Thm 0.7s |
