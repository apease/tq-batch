# TQ batch report 20261216-134001

Started 2026-12-16 13:40, finished 2026-12-16 14:09; budget 30m00s, used 29m32s.  45 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: the time budget was spent (29m32s used).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 45 | 32 | 30 | 0 | 15 | 0 | 0 | 0 |
| E | 45 | 30 | 28 | 0 | 17 | 0 | 0 | 0 |
| SUPr | 45 | 23 | 21 | 21 | 24 | 0 | 0 | 0 |
| cvc5 | 45 | 31 | 29 | 0 | 16 | 0 | 0 | 0 |
| iProver | 45 | 31 | 29 | 0 | 16 | 0 | 0 | 0 |
| Leo-III | 45 | 30 | 28 | 25 | 17 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| spatial | 10 | 10 | 10 | 10 | 9 | 10 | 10 |
| sumo | 5 | 4 | 2 | 5 | 2 | 4 | 2 |
| temporal | 15 | 3 | 3 | 2 | 5 | 3 | 3 |
| winograd | 15 | 15 | 15 | 6 | 15 | 14 | 15 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

12 TQs were proved by no prover, and 1 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 5 | 5 | 5 | 3 | 5 | 5 | 5 |
| proof steps | 11–25 | 23 | 23 | 21 | 15 | 21 | 23 | 21 |
| proof steps | 26–50 | 2 | 2 | 2 | 1 | 1 | 1 | 2 |
| proof steps | unknown (cvc5 core only) | 2 | 0 | 0 | 1 | 2 | 0 | 0 |
| symbols | 1–5 | 6 | 6 | 6 | 4 | 6 | 6 | 6 |
| symbols | 6–10 | 17 | 16 | 15 | 12 | 16 | 16 | 15 |
| symbols | 11–20 | 9 | 8 | 7 | 4 | 7 | 7 | 7 |
| higher-order relations | no | 32 | 30 | 28 | 20 | 29 | 29 | 28 |
| numbers | yes | 4 | 2 | 2 | 2 | 4 | 2 | 2 |
| numbers | no | 28 | 28 | 26 | 18 | 25 | 27 | 26 |
| arithmetic | yes | 2 | 1 | 1 | 1 | 2 | 1 | 1 |
| arithmetic | no | 30 | 29 | 27 | 19 | 27 | 28 | 27 |
| all axioms Horn | yes | 19 | 17 | 15 | 16 | 16 | 17 | 15 |
| all axioms Horn | no | 13 | 13 | 13 | 4 | 13 | 12 | 13 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 30 | 27 | 9 | 0 | 2 | 1 | 20 |
| E | 28 | 19 | 9 | 0 | 2 | 1 | 15 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 29 | - | 9 | 0 | 4 | 2 | 19 |
| iProver | 29 | 18 | 9 | 0 | 2 | 1 | 17 |
| Leo-III | 3 | 8 | 1 | 0 | 2 | 1 | 3 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1001–10000 | 3 | 3 | 1 | 3 | 1 | 3 | 1 |
| 10001–20000 | 38 | 25 | 25 | 17 | 26 | 24 | 25 |
| 20001–50000 | 4 | 4 | 4 | 3 | 4 | 4 | 4 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 501–2000 | 3 | 3 | 1 | 3 | 1 | 3 | 1 |
| 2001–5000 | 42 | 29 | 29 | 20 | 30 | 28 | 29 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 3 | 3 | 1 | 3 | 1 | 3 | 1 |
| Merge + MILO | 15910 | 3753 | 8 | 7 | 7 | 8 | 6 | 7 | 7 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 6 | 3 | 3 | 1 | 4 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 8 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 10 | 10 | 10 | 3 | 10 | 9 | 10 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 20352 | 4528 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + FinancialOntology.kif + 2 more | 21248 | 4762 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 3 | 3 | 1 | 3 | 1 | 3 | 1 |
| Merge + MILO | 3753 | 15910 | 8 | 7 | 7 | 8 | 6 | 7 | 7 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 6 | 3 | 3 | 1 | 4 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 8 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Food.kif | 4135 | 17230 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 10 | 10 | 10 | 3 | 10 | 9 | 10 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 4528 | 20352 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + FinancialOntology.kif + 2 more | 4762 | 21248 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| spatial | L3_coffee_touches_cup | yes | Thm 4.7s | Thm 16.6s | Thm* 2.7s | Thm 13.6s | Thm 10.3s | Thm* 24.6s |
| spatial | SP009_mattress_on_frame | yes | Thm 2.9s | Thm 9.5s | Thm* 2.2s | Thm 5.0s | Thm 3.9s | Thm* 21.4s |
| spatial | SP013_shower_above_floor | yes | Thm 2.8s | Thm 3.3s | Thm* 2.9s | Thm 2.0s | Thm 3.5s | Thm* 9.9s |
| spatial | SP022_not_both_left_and_right | yes | Thm 3.2s | Thm 3.4s | Thm* 2.4s | Thm 1.1s | Thm 2.5s | Thm* 8.1s |
| spatial | SP026_north_and_south | yes | Thm 2.3s | Thm 2.1s | Thm* 2.1s | Thm 0.8s | Thm 1.3s | Thm* 7.0s |
| spatial | SP027_east_and_west | yes | Thm 2.5s | Thm 3.2s | Thm* 2.3s | Thm 2.3s | Thm 4.7s | Thm* 11.4s |
| spatial | SP042_garden_beside_house | yes | Thm 2.4s | Thm 2.3s | Thm* 2.2s | Thm 1.4s | Thm 1.7s | Thm* 7.7s |
| spatial | SP052_truck_box_pencil_size | yes | Thm 3.9s | Thm 3.7s | Thm* 2.8s | Thm 14.6s | Thm 3.8s | Thm* 16.7s |
| spatial | SP076_water_in_glass | yes | Thm 4.6s | Thm 2.4s | Thm* 3.3s | Thm 3.3s | Thm 6.5s | Thm* 22.8s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 6.6s | Thm 3.4s | Thm* 4.0s | T/O | Thm 11.2s | Thm* 29.9s |
| sumo | M07_holds_during_not_now | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| sumo | M13_likely_not_unlikely | yes | T/O | GaveUp | Thm* 6.8s | GaveUp | Unknown | T/O |
| sumo | ROE112n_series52e_crossing_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE23_series61_damaging | yes | Thm 1.3s | GaveUp | Thm* 1.4s | GaveUp | Thm 0.9s | TypeError |
| sumo | ROE90_series25f_subsumes_25e | yes | Thm 1.8s | GaveUp | Thm* 1.5s | GaveUp | Thm 2.2s | TypeError |
| temporal | test_may_plus_75 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q3_month_length_unique | yes | Thm 2.4s | Thm 2.3s | GaveUp | Thm 0.3s | Thm 0.5s | Thm 6.9s |
| temporal | q6_feb2000_is_29 | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 0.3s | Thm 0.2s | Thm 6.1s |
| temporal | WP028_fathers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP081_london_to_new_york | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP084_next_monday_christmas | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP034_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP049_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP056_assisted | yes | Hang | GaveUp | T/O | T/O | T/O | Inappropriate |
| temporal | WP064_assisted | yes | Hang | GaveUp | T/O | GaveUp | T/O | Error |
| temporal | WP067_assisted | yes | Hang | GaveUp | Thm* 3.4s | Thm 11.5s | T/O | Inappropriate |
| temporal | WP091_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 17.3s | T/O | Inappropriate |
| temporal | WP081_core | yes | Thm 1.6s | Thm 1.8s | Thm* 1.7s | Thm 0.0s | Thm 0.1s | Thm 1.9s |
| winograd | WSC018_table_made_of_styrofoam | yes | Thm 3.6s | Thm 2.9s | GaveUp | Thm 2.2s | Thm 4.1s | Thm* 11.2s |
| winograd | WSC030_anna_did_worse_lucy_studied | yes | Thm 3.0s | Thm 2.9s | Thm* 2.7s | Thm 1.2s | Thm 2.3s | Thm* 7.6s |
| winograd | WSC039_pete_envies_although_successful | yes | Thm 2.8s | Thm 3.1s | Thm* 2.4s | Thm 2.2s | Thm 3.7s | Thm* 11.1s |
| winograd | WSC046_ann_indiscreet | yes | Thm 2.2s | Thm 2.7s | GaveUp | Thm 1.1s | Thm 1.4s | Thm* 10.5s |
| winograd | WSC049_susan_knew_so_told | yes | Thm 3.4s | Thm 6.5s | Thm* 3.6s | Thm 2.2s | Thm 15.4s | Thm* 15.0s |
| winograd | WSC077_bob_generous | yes | Thm 4.0s | Thm 3.9s | Thm* 3.5s | Thm 2.0s | Thm 2.8s | Thm* 17.8s |
| winograd | WSC079_bob_hurt | yes | Thm 2.9s | Thm 2.7s | GaveUp | Thm 1.6s | Thm 1.2s | Thm* 11.9s |
| winograd | WSC081_bob_would_have_won | yes | Thm 2.5s | Thm 3.6s | GaveUp | Thm 3.1s | Thm 1.5s | Thm* 15.3s |
| winograd | WSC125_newspaper_in_backpack | yes | Thm 3.1s | Thm 3.0s | Thm* 2.4s | Thm 1.5s | Thm 4.1s | Thm* 17.4s |
| winograd | WSC126_backpack_under_newspaper | yes | Thm 2.9s | Thm 11.3s | Thm* 3.3s | Thm 1.3s | Thm 4.3s | Thm* 17.6s |
| winograd | WSC128_sara_writes_article | yes | Thm 7.3s | Thm 3.7s | GaveUp | Thm 7.8s | Thm 21.8s | Thm* 22.4s |
| winograd | WSC153_tree_too_thick | yes | Thm 2.8s | Thm 4.5s | GaveUp | Thm 2.3s | Thm 1.4s | Thm* 13.1s |
| winograd | WSC207_goodman_research | yes | Thm 3.4s | Thm 3.0s | GaveUp | Thm 1.9s | Thm 4.5s | Thm* 11.1s |
| winograd | WSC231_man_shoulders | yes | Thm 3.7s | Thm 3.9s | GaveUp | Thm 2.8s | Thm 17.1s | Thm* 15.0s |
| winograd | WSC234_girl_patted_back | yes | Thm 3.4s | Thm 3.7s | GaveUp | Thm 15.5s | T/O | Thm* 16.7s |
