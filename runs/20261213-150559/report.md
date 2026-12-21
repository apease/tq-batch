# TQ batch report 20261213-150559

Started 2026-12-13 15:05, finished 2026-12-13 16:59; budget 2h00m, used 1h53m.  260 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver.

Stopped because: a contradiction was found (contradiction.md).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 260 | 189 | 172 | 2 | 88 | 0 | 0 | 0 |
| E | 260 | 158 | 141 | 0 | 119 | 0 | 0 | 0 |
| SUPr | 260 | 140 | 123 | 123 | 137 | 0 | 0 | 0 |
| cvc5 | 260 | 170 | 153 | 0 | 106 | 0 | 1 | 0 |
| iProver | 260 | 174 | 157 | 0 | 103 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees |
|---|---:|---:|---:|---:|---:|---:|
| spatial | 78 | 75 | 74 | 67 | 75 | 75 |
| sumo | 65 | 51 | 23 | 45 | 23 | 40 |
| temporal | 57 | 3 | 1 | 9 | 12 | 1 |
| winograd | 60 | 60 | 60 | 19 | 60 | 58 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

76 TQs were proved by no prover, and 5 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 29 | 29 | 25 | 26 | 27 | 26 |
| proof steps | 11–25 | 110 | 110 | 98 | 75 | 98 | 106 |
| proof steps | 26–50 | 27 | 27 | 17 | 11 | 18 | 25 |
| proof steps | 51–100 | 3 | 3 | 1 | 0 | 1 | 0 |
| proof steps | > 100 | 1 | 1 | 0 | 0 | 0 | 0 |
| proof steps | unknown (cvc5 core only) | 9 | 0 | 0 | 6 | 9 | 0 |
| symbols | 1–5 | 40 | 34 | 31 | 33 | 38 | 32 |
| symbols | 6–10 | 95 | 92 | 83 | 70 | 87 | 89 |
| symbols | 11–20 | 37 | 37 | 25 | 13 | 26 | 34 |
| symbols | 21–40 | 5 | 5 | 1 | 1 | 1 | 2 |
| symbols | > 40 | 1 | 1 | 0 | 0 | 0 | 0 |
| symbols | unknown | 1 | 1 | 1 | 1 | 1 | 0 |
| higher-order relations | no | 179 | 170 | 141 | 118 | 153 | 157 |
| numbers | yes | 11 | 3 | 0 | 8 | 10 | 0 |
| numbers | no | 168 | 167 | 141 | 110 | 143 | 157 |
| arithmetic | yes | 3 | 2 | 0 | 2 | 2 | 0 |
| arithmetic | no | 176 | 168 | 141 | 116 | 151 | 157 |
| all axioms Horn | yes | 118 | 109 | 87 | 103 | 99 | 103 |
| all axioms Horn | no | 61 | 61 | 54 | 15 | 54 | 54 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 170 | 25 | 8 | 0 | 3 | 2 | 109 |
| E | 141 | 17 | 8 | 0 | 0 | 0 | 87 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 153 | - | 7 | 0 | 10 | 2 | 103 |
| iProver | 157 | 17 | 8 | 0 | 0 | 0 | 103 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–1000 | 18 | 14 | 1 | 10 | 1 | 7 |
| 1001–10000 | 26 | 22 | 12 | 20 | 12 | 22 |
| 10001–20000 | 193 | 135 | 132 | 94 | 144 | 131 |
| 20001–50000 | 5 | 5 | 5 | 4 | 5 | 5 |
| > 50000 | 18 | 13 | 8 | 12 | 8 | 9 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|
| 1–500 | 18 | 14 | 1 | 10 | 1 | 7 |
| 501–2000 | 26 | 22 | 12 | 20 | 12 | 22 |
| 2001–5000 | 198 | 140 | 137 | 98 | 149 | 136 |
| > 10000 | 18 | 13 | 8 | 12 | 8 | 9 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 5 | 9 | 1 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 9 | 15 | 1 | 1 | 0 | 1 | 0 | 1 |
| NetworkRelations.kif | 23 | 15 | 2 | 1 | 0 | 1 | 0 | 1 |
| COLREG.kif | 616 | 202 | 12 | 12 | 1 | 8 | 1 | 5 |
| COLREG.kif + modals.kif | 678 | 237 | 2 | 0 | 0 | 0 | 0 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 26 | 22 | 12 | 20 | 12 | 22 |
| Merge + MILO | 15910 | 3753 | 40 | 37 | 37 | 35 | 37 | 37 |
| Merge + MILO + background.kif | 15932 | 3753 | 10 | 10 | 10 | 9 | 10 | 10 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 4 | 4 | 3 | 3 | 4 | 4 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 29 | 2 | 1 | 1 | 4 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 25 | 1 | 0 | 7 | 7 | 0 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 16448 | 3797 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 5 | 5 | 5 | 5 | 5 | 5 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 17409 | 4137 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 17473 | 4172 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 17495 | 4172 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 2 | 0 | 0 | 1 | 1 | 0 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif | 18900 | 4499 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 41 | 41 | 41 | 13 | 41 | 41 |
| Merge + MILO + Objects.kif + Geography.kif | 19143 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 19165 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 2 | 2 | 2 | 0 | 2 | 2 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 19574 | 4353 | 2 | 2 | 2 | 0 | 2 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 8 | 8 | 8 | 2 | 8 | 7 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 3 | 3 | 3 | 1 | 3 | 3 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 20276 | 4598 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 20398 | 4904 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 21082 | 4560 | 1 | 1 | 1 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 18 | 13 | 8 | 12 | 8 | 9 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 9 | 5 | 1 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 15 | 9 | 1 | 1 | 0 | 1 | 0 | 1 |
| NetworkRelations.kif | 15 | 23 | 2 | 1 | 0 | 1 | 0 | 1 |
| COLREG.kif | 202 | 616 | 12 | 12 | 1 | 8 | 1 | 5 |
| COLREG.kif + modals.kif | 237 | 678 | 2 | 0 | 0 | 0 | 0 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 26 | 22 | 12 | 20 | 12 | 22 |
| Merge + MILO | 3753 | 15910 | 40 | 37 | 37 | 35 | 37 | 37 |
| Merge + MILO + background.kif | 3753 | 15932 | 10 | 10 | 10 | 9 | 10 | 10 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 4 | 4 | 3 | 3 | 4 | 4 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 29 | 2 | 1 | 1 | 4 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 25 | 1 | 0 | 7 | 7 | 0 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 3797 | 16448 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Food.kif | 4135 | 17230 | 5 | 5 | 5 | 5 | 5 | 5 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 4137 | 17409 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 4172 | 17473 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 4172 | 17495 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 3 | 3 | 3 | 2 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 41 | 41 | 41 | 13 | 41 | 41 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 4353 | 19574 | 2 | 2 | 2 | 0 | 2 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 2 | 0 | 0 | 1 | 1 | 0 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 2 | 2 | 2 | 0 | 2 | 2 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 3 | 3 | 3 | 1 | 3 | 3 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 8 | 8 | 8 | 2 | 8 | 7 |
| Merge + MILO + Geography.kif | 4499 | 18900 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 4534 | 19143 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 4534 | 19165 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 4560 | 21082 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 2 | 2 | 2 | 1 | 2 | 2 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 4598 | 20276 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 4904 | 20398 | 1 | 1 | 1 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 18 | 13 | 8 | 12 | 8 | 9 |

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver |
|---|---|---|---|---|---|---|---|
| spatial | H1_scene_consistent | no | T/O | T/O | GaveUp | T/O | T/O |
| spatial | H3_perforation_not_cavity | yes | Thm 1.5s | Thm 1.5s | Thm* 1.6s | Thm 1.3s | Thm 1.5s |
| spatial | H5_hollow_one_opening | yes | Thm 1.1s | Thm 1.0s | Thm* 1.1s | Thm 0.4s | Thm 0.8s |
| spatial | H6_cavity_has_no_opening | yes | Thm 0.9s | Thm 1.0s | Thm* 0.8s | Thm 0.3s | Thm 0.5s |
| spatial | L1_water_below_air | yes | Thm 2.0s | Thm 5.3s | GaveUp | Thm 12.2s | Thm 4.9s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 2.5s | Thm 5.6s | Thm* 1.5s | Thm 1.9s | Thm 3.6s |
| spatial | L4_liquid_not_above_open_mouth | yes | Thm 10.5s | T/O | GaveUp | Thm 1.5s | Thm 14.9s |
| spatial | L5_layers_consistent | no | T/O | T/O | GaveUp | T/O | T/O |
| spatial | SP001_book_on_table | yes | Thm 1.1s | Thm 1.0s | Thm* 1.1s | Thm 0.4s | Thm 0.6s |
| spatial | SP002_candle_above_table | yes | Thm 0.9s | Thm 1.0s | Thm* 0.8s | Thm 0.3s | Thm 0.6s |
| spatial | SP003_three_shelves | yes | Thm 1.4s | Thm 1.5s | Thm* 1.2s | Thm 1.5s | Thm 2.1s |
| spatial | SP005_stacked_books | yes | Thm 1.5s | Thm 1.5s | Thm* 1.0s | Thm 1.0s | Thm 1.8s |
| spatial | SP006_mug_on_coaster | yes | Thm 1.3s | Thm 1.4s | Thm* 1.5s | Thm 14.1s | Thm 2.5s |
| spatial | SP007_plane_above_cloud | yes | Thm 1.1s | Thm 1.4s | Thm* 1.4s | Thm 1.3s | Thm 1.9s |
| spatial | SP008_bunk_bed | yes | Thm 1.2s | Thm 1.4s | GaveUp | Thm 0.5s | Thm 1.2s |
| spatial | SP009_mattress_on_frame | yes | Thm 1.4s | Thm 2.6s | Thm* 1.7s | Thm 1.9s | Thm 2.2s |
| spatial | SP010_falling_apple | yes | Thm 1.1s | Thm 1.3s | Thm* 1.1s | Thm 0.4s | Thm 1.1s |
| spatial | SP012_fly_above_cake_on_plate | yes | Thm 1.1s | Thm 1.2s | Thm* 0.9s | Thm 0.6s | Thm 1.7s |
| spatial | SP015_attic_above_basement | yes | Thm 1.7s | Thm 1.3s | Thm* 0.9s | Thm 0.9s | Thm 1.9s |
| spatial | SP016_fork_left_of_plate | yes | Thm 0.9s | Thm 1.0s | Thm* 0.9s | Thm 0.8s | Thm 1.4s |
| spatial | SP018_books_in_a_row | yes | Thm 1.4s | Thm 1.7s | Thm* 1.2s | Thm 1.2s | Thm 2.3s |
| spatial | SP019_plate_between_fork_and_knife | yes | Thm 1.1s | Thm 1.1s | Thm* 1.2s | Thm 0.8s | Thm 1.8s |
| spatial | SP020_between_is_symmetric | yes | Thm 1.0s | Thm 1.3s | Thm* 1.2s | Thm 0.6s | Thm 0.7s |
| spatial | SP021_left_is_antisymmetric | yes | Thm 0.9s | Thm 1.2s | Thm* 0.9s | Thm 0.6s | Thm 1.1s |
| spatial | SP025_cars_in_a_queue | yes | Thm 1.9s | Thm 1.4s | Thm* 1.3s | Thm 1.7s | Thm 2.5s |
| spatial | SP026_north_and_south | yes | Thm 1.2s | Thm 1.5s | Thm* 1.1s | Thm 1.1s | Thm 1.2s |
| spatial | SP027_east_and_west | yes | Thm 1.0s | Thm 1.1s | Thm* 1.2s | Thm 0.9s | Thm 1.8s |
| spatial | SP028_three_towns_north | yes | Thm 1.2s | Thm 1.1s | Thm* 1.1s | Thm 0.6s | Thm 0.9s |
| spatial | SP030_south_to_north | yes | Thm 2.1s | Thm 2.5s | Thm* 2.2s | Thm 1.6s | Thm 2.9s |
| spatial | SP031_west_chain | yes | Thm 1.2s | Thm 1.3s | Thm* 1.0s | Thm 0.7s | Thm 1.4s |
| spatial | SP032_pole_vertical_not_horizontal | yes | T/O | T/O | GaveUp | T/O | T/O |
| spatial | SP034_blanket_covers_bed | yes | Thm 1.3s | Thm 1.5s | Thm* 1.5s | Thm 0.4s | Thm 0.8s |
| spatial | SP035_adjacent_not_touching_is_near | yes | Thm 1.1s | Thm 1.0s | Thm* 0.9s | Thm 0.3s | Thm 0.9s |
| spatial | SP036_painting_meets_door | yes | Thm 1.9s | Thm 1.9s | Thm* 2.0s | Thm 2.0s | Thm 2.9s |
| spatial | SP038_meeting_is_not_overlapping | yes | Thm 1.1s | Thm 1.3s | Thm* 1.2s | Thm 0.4s | Thm 0.5s |
| spatial | SP039_shared_wall_overlap | yes | Thm 0.9s | Thm 1.1s | Thm* 1.1s | Thm 0.5s | Thm 0.6s |
| spatial | SP040_bridge_connects_banks | yes | Thm 1.5s | Thm 2.4s | Thm* 1.0s | Thm 1.2s | Thm 2.8s |
| spatial | SP041_painting_on_fridge | yes | Thm 2.7s | Thm 1.9s | GaveUp | Thm 12.0s | Thm 2.5s |
| spatial | SP042_garden_beside_house | yes | Thm 0.9s | Thm 1.1s | Thm* 0.9s | Thm 0.4s | Thm 0.9s |
| spatial | SP044_shore_meets_water | yes | Thm 0.9s | Thm 0.9s | Thm* 0.9s | Thm 0.2s | Thm 0.3s |
| spatial | SP045_island_neighbor_not_land | yes | Thm 0.9s | Thm 1.0s | Thm* 0.8s | Thm 0.2s | Thm 0.4s |
| spatial | SP046_ball_in_box | yes | Thm 2.1s | Thm 2.6s | GaveUp | Thm 2.4s | Thm 3.0s |
| spatial | SP049_bird_in_cave | yes | Thm 1.1s | Thm 1.3s | Thm* 1.1s | Thm 1.0s | Thm 2.4s |
| spatial | SP050_wheel_of_toy_in_box | yes | Thm 4.0s | Thm 3.9s | GaveUp | Thm 16.7s | Thm 4.0s |
| spatial | SP052_truck_box_pencil_size | yes | Thm 2.0s | Thm 2.1s | Thm* 1.2s | Thm 1.9s | Thm 1.6s |
| spatial | SP053_one_car_per_bay | yes | Thm 1.2s | Thm 1.1s | GaveUp | Thm 0.6s | Thm 1.5s |
| spatial | SP055_cow_outside_paddock | yes | Thm 1.2s | Thm 1.7s | Thm* 1.5s | Thm 1.2s | Thm 2.6s |
| spatial | SP057_nested_regions_inside | yes | Thm 1.4s | Thm 1.4s | Thm* 1.1s | Thm 0.7s | Thm 1.2s |
| spatial | SP058_inside_has_interior_part | yes | Thm 0.9s | Thm 1.2s | Thm* 0.9s | Thm 0.9s | Thm 1.1s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 1.6s | Thm 1.7s | Thm* 1.6s | Thm 1.4s | Thm 2.0s |
| spatial | SP060_hole_does_not_overlap_host | yes | Thm 0.9s | Thm 1.1s | Thm* 12.1s | Thm 0.4s | Thm 0.7s |
| spatial | SP061_hole_connected_to_host | yes | Thm 0.9s | Thm 0.9s | Thm* 0.8s | Thm 0.2s | Thm 0.4s |
| spatial | SP063_handle_part_of_host | yes | Thm 0.9s | Thm 1.0s | Thm* 1.1s | Thm 0.5s | Thm 1.2s |
| spatial | SP064_holes_in_cheese | yes | Thm 0.9s | Thm 0.9s | Thm* 0.9s | Thm 0.3s | Thm 0.2s |
| spatial | SP065_cork_tip_fills_neck | yes | Thm 1.1s | Thm 1.0s | Thm* 0.9s | Thm 0.4s | Thm 1.0s |
| spatial | SP066_plug_fills_drain | yes | Thm 1.0s | Thm 1.0s | Thm* 0.9s | Thm 0.6s | Thm 1.1s |
| spatial | SP067_soup_in_bowl | yes | Thm 1.2s | Thm 1.0s | Thm* 1.1s | Thm 0.6s | Thm 2.1s |
| spatial | SP068_nail_completely_fills_hole | yes | Thm 1.3s | Thm 1.2s | Thm* 1.2s | Thm 0.5s | Thm 1.4s |
| spatial | SP074_key_in_keyhole | yes | Thm 1.0s | Thm 1.1s | Thm* 0.9s | Thm 0.5s | Thm 1.5s |
| spatial | SP075_tunnel_holes_overlap | yes | Thm 1.3s | Thm 1.5s | Thm* 1.0s | Thm 1.3s | Thm 2.5s |
| spatial | SP076_water_in_glass | yes | Thm 2.2s | Thm 2.0s | Thm* 1.6s | Thm 1.2s | Thm 3.0s |
| spatial | SP077_sand_is_not_corpuscular | yes | Thm 1.6s | Thm 1.7s | Thm* 1.0s | Thm 2.4s | Thm 5.1s |
| spatial | SP078_coffee_in_cup_on_saucer | yes | Thm 3.5s | Thm 6.6s | GaveUp | Thm 2.6s | Thm 4.5s |
| spatial | SP079_sand_bucket_size | yes | Thm 1.2s | Thm 1.1s | Thm* 1.0s | Thm 0.7s | Thm 1.6s |
| spatial | SP080_honey_jar | yes | Thm 0.9s | Thm 1.1s | Thm* 0.9s | Thm 0.4s | Thm 1.3s |
| spatial | SP083_smoke_above_candle | yes | Thm 1.1s | Thm 1.3s | Thm* 1.5s | Thm 0.4s | Thm 0.8s |
| spatial | SP084_air_in_ball | yes | Thm 1.1s | Thm 1.0s | Thm* 0.9s | Thm 0.8s | Thm 1.6s |
| spatial | SP085_mud_on_boot | yes | Thm 0.9s | Thm 0.9s | Thm* 0.9s | Thm 0.4s | Thm 0.6s |
| spatial | SP088_paint_part_of_surface | yes | Thm 1.1s | Thm 1.0s | Thm* 0.9s | Thm 0.4s | Thm 1.1s |
| spatial | SP089_shell_not_interior | yes | Thm 1.0s | Thm 1.4s | Thm* 1.4s | Thm 2.1s | Thm 1.1s |
| spatial | SP090_seed_and_wax | yes | Thm 1.1s | Thm 1.0s | Thm* 1.3s | Thm 1.2s | Thm 2.0s |
| spatial | SP091_book_meets_tabletop | yes | Thm 0.9s | Thm 0.9s | Thm* 1.0s | Thm 0.4s | Thm 0.9s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 1.3s | Thm 1.4s | Thm* 1.6s | Thm 17.1s | Thm 5.0s |
| spatial | SP093_lid_has_container | yes | Thm 1.1s | Thm 1.1s | Thm* 0.8s | Thm 0.8s | Thm 1.0s |
| spatial | SP094_elephant_horse_dog | yes | Thm 0.9s | Thm 1.0s | Thm* 0.8s | Thm 0.3s | Thm 0.5s |
| spatial | SP095_mouse_smaller_than_cat | yes | T/O | T/O | GaveUp | T/O | T/O |
| spatial | SP096_size_is_asymmetric | yes | Thm 0.9s | Thm 1.0s | Thm* 0.8s | Thm 0.6s | Thm 0.4s |
| sumo | Astronomy_4 | yes | CSat | CSat | CSat | T/O | T/O |
| sumo | COLREG_D12_CQ3_permittedNextAction_LKC_MCB_ManeuverToAvoidCollision | yes | Thm 1.1s | GaveUp | GaveUp | GaveUp | Unknown |
| sumo | COLREG_H2_LINK10_prohibitedNextAction_MCB_LKC_MaintainCourseAndSpeed | yes | Thm 0.6s | GaveUp | Thm* 0.5s | GaveUp | Unknown |
| sumo | COLREG_H2_LINK4_giveWayVessel_MCB_LKC | yes | Thm 0.5s | GaveUp | GaveUp | GaveUp | Unknown |
| sumo | COLREG_H2_LINK5_requiredManeuverType_MCB_LKC_AlterCourseStarboard | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Unknown |
| sumo | COLREG_Rule13_4_overtaking_vessel_action_due | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s |
| sumo | COLREG_Rule14_1_required_turn_due | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s |
| sumo | COLREG_Rule15_3_circumstances_not_stated_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | COLREG_Rule16_3_action_due_maneuver_permitted | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s |
| sumo | COLREG_Rule17_9_not_to_port_in_a_crossing | yes | Thm 0.4s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s |
| sumo | COLREG_S1_1_LINK1_not_overtakingSituation_MCB_LKC | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Unknown |
| sumo | COLREG_S1_1_LINK6_obligatoryNextAction_LKC_MCB_MaintainCourseAndSpeed | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Unknown |
| sumo | COLREG_S5_4_CQ2_avoidImpedingSafePassage_LKC_MCB | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Unknown |
| sumo | COLREG_S7_7_CQ1_holdsObligation_CaptMCB_SIGNAL | yes | Error | GaveUp | CSat | GaveUp | Unknown |
| sumo | COLREG_S7_7_CQ2_holdsObligation_CaptLKC_SIGNAL | yes | Error | GaveUp | CSat | GaveUp | Unknown |
| sumo | Communications_2 | yes | T/O | T/O | GaveUp | T/O | T/O |
| sumo | M02_possibility_not_truth | no | T/O | T/O | GaveUp | T/O | T/O |
| sumo | M13_likely_not_unlikely | yes | T/O | T/O | Thm* 3.3s | T/O | T/O |
| sumo | M14_likely_not_truth | no | T/O | T/O | GaveUp | T/O | T/O |
| sumo | NUM1 | yes | Thm 3.5s | Thm 3.4s | Thm* 3.0s | Thm 0.0s | Unknown |
| sumo | NET03_asymmetric_subnetwork | yes | Thm 0.4s | GaveUp | Thm* 0.4s | GaveUp | Thm 0.0s |
| sumo | NET04_network_argument_types | yes | T/O | GaveUp | CSat | GaveUp | CSat |
| sumo | NZ02_member_of_inner_is_member_of_outer | yes | CSat | CSat | CSat | CSat | CSat |
| sumo | PIP03_unnamed_prerequisite | yes | CSat | CSat | CSat | T/O | T/O |
| sumo | ROE01_prohibition | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.2s |
| sumo | ROE107n_series63b_recorded_gives_no_prohibition_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE109_series63a_reaches_fcr_illumination | yes | CSat | GaveUp | Thm* 0.5s | GaveUp | CSat |
| sumo | ROE115_series92f_mine_removed_from_area_authorized | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Thm 0.3s |
| sumo | ROE132_series60_fcr_warning_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE140n_series93_measure_not_in_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE147n_complete_pair_not_potential_conflict_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE149n_series25g_person_as_agent_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE20_series60_subsumption | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.6s |
| sumo | ROE27_means_default_with_purpose_authority | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE30_conflict_does_not_retract | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE31_cross_series_gate_findings | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Thm 0.3s |
| sumo | ROE39_measure_conflict_same_class | yes | Thm 0.6s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.3s |
| sumo | ROE43_means_source_conflict | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.8s |
| sumo | ROE48_series61e_type_authorized | yes | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE51d_aws_manual_use_still_series84 | yes | Thm 0.6s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.4s |
| sumo | ROE63_guided_bomb_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE63d_dual_guidance_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE64a_detention_not_disjoint_imprisoning | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE67b_ship_target_not_state_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE71n_series62b_other_unit_no | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | ROE76_series62d_marking_specified_unit | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Thm 0.5s |
| sumo | ROE77_series62_measure_conflict | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.3s |
| sumo | ROE93_series52b_against_force_prohibited | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.3s |
| sumo | ROE98n_series52_measure_not_in_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat |
| sumo | ROE09_closure_guard_permissible | no | CSat | GaveUp | CSat | GaveUp | CSat |
| sumo | RZ01_repair_context_established | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.1s |
| sumo | SP01 | yes | Thm 3.8s | Thm 3.9s | Thm* 3.6s | Thm 0.6s | Thm 1.1s |
| sumo | TQC2b | yes | Thm* 8.1s | GaveUp | Thm* 3.3s | GaveUp | Unknown |
| sumo | TQC2b2 | yes | Thm* 6.1s | GaveUp | Thm* 3.8s | GaveUp | Unknown |
| sumo | TQG17 | yes | Thm 4.5s | Thm 4.6s | Thm* 4.1s | Thm 0.3s | Thm 0.4s |
| sumo | TQG26 | yes | Thm 4.3s | Thm 4.3s | Thm* 3.9s | Thm 0.3s | Thm 0.5s |
| sumo | TQG42 | yes | CSat | GaveUp | GaveUp | GaveUp | T/O |
| sumo | TQG44 | yes | Thm 3.7s | GaveUp | Thm* 3.3s | GaveUp | Thm 1.5s |
| sumo | TQG45 | yes | Thm 5.9s | GaveUp | Thm* 5.5s | Error | Error |
| sumo | TQG50 | yes | Thm 3.8s | Thm 3.6s | Thm* 3.2s | Thm 0.5s | Thm 0.4s |
| sumo | TQM10 | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown |
| sumo | TQROW_fixedArity | yes | Thm 3.3s | Thm 3.4s | Thm* 3.0s | Thm 0.2s | Thm 0.1s |
| sumo | listTest1 | yes | Thm 3.2s | Thm 3.3s | CSat | Thm 0.3s | Thm 0.2s |
| sumo | partitionTest1 | yes | Thm 3.6s | Thm 3.6s | Thm* 3.3s | Thm 0.5s | Thm 0.4s |
| sumo | rowVarTest1 | yes | Thm 5.2s | GaveUp | Thm* 5.1s | GaveUp | Thm 0.5s |
| temporal | test_big_jump | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_cent_100_fwd | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_comb_jan_back_dt | yes | T/O | T/O | CSat | T/O | T/O |
| temporal | test_comb_leap_dt | yes | T/O | T/O | CSat | T/O | T/O |
| temporal | test_decade_fwd_3 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_decade_mix_2 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_decade_mix_4 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_feb_minus_30 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_fwd_M5_35 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_july_plus_20 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_leap_def_1903 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_leap_fwd_4 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_may_boundary | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_min_roll | yes | T/O | T/O | CSat | T/O | T/O |
| temporal | test_ny_fwd | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_quad_back_norm_2 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_scale_back_50k | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_sch_4th_mon_mar | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_sub_2 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_trap_wk | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_wk_2030_dec31 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | test_wk_jun15_2024 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | q2_first_friday13_month_2026 | yes | T/O | T/O | GaveUp | T/O | T/O |
| temporal | q12_time_normalization_unique | yes | Thm 0.9s | Thm 0.9s | Thm* 1.3s | Thm 0.3s | Thm 0.3s |
| temporal | WP008_parking_february | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP012_mothers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP015_hundred_days_weekday | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O |
| temporal | WP045_bus_wait | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP046_shift_length | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP049_concert_music_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP050_painting_finish | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP052_free_trial_charge | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP061_blinks_per_day | yes | Hang | GaveUp | Thm* 1.0s | GaveUp | T/O |
| temporal | WP066_halfway_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP075_black_friday_sale | yes | Hang | GaveUp | CSat | T/O | T/O |
| temporal | WP084_next_monday_christmas | yes | Hang | GaveUp | CSat | T/O | T/O |
| temporal | WP086_same_calendar_as_2026 | yes | Hang | GaveUp | CSat | T/O | T/O |
| temporal | WP003_assisted | yes | Hang | GaveUp | Thm* 1.2s | Thm 0.3s | T/O |
| temporal | WP021_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP022_assisted | yes | Hang | GaveUp | Thm* 1.5s | Thm 0.5s | T/O |
| temporal | WP023_assisted | yes | Hang | GaveUp | Thm* 1.3s | Thm 0.5s | T/O |
| temporal | WP034_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O |
| temporal | WP041_assisted | yes | Hang | GaveUp | CSat | T/O | T/O |
| temporal | WP052_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP058_assisted | yes | Hang | GaveUp | Thm* 1.1s | Thm 10.9s | T/O |
| temporal | WP067_assisted | yes | Hang | GaveUp | Thm* 1.2s | Thm 10.7s | T/O |
| temporal | WP069_assisted | yes | Hang | GaveUp | Thm* 4.4s | Thm 12.0s | T/O |
| temporal | WP072_assisted | yes | Thm 1.2s | GaveUp | Thm* 1.1s | Thm 0.2s | T/O |
| temporal | WP077_assisted | yes | Hang | GaveUp | GaveUp | CONTRA | T/O |
| temporal | WP084_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP086_assisted | yes | Hang | GaveUp | CSat | T/O | T/O |
| temporal | WP087_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP025_core | yes | Hang | GaveUp | GaveUp | Thm 13.5s | T/O |
| temporal | WP031_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP055_core | yes | Thm 1.6s | GaveUp | GaveUp | Thm 0.5s | T/O |
| temporal | WP064_core | yes | Hang | GaveUp | GaveUp | T/O | T/O |
| temporal | WP076_core | yes | Hang | GaveUp | GaveUp | Thm 17.6s | T/O |
| winograd | WSC001_councilmen_feared_violence | yes | Thm 2.5s | Thm 2.2s | Thm* 2.0s | Thm 1.9s | Thm 2.4s |
| winograd | WSC004_suitcase_too_small | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 9.9s |
| winograd | WSC008_george_not_available | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 0.5s | Thm 0.3s |
| winograd | WSC015_man_so_weak | yes | Thm 1.0s | Thm 0.9s | Thm* 0.9s | Thm 0.4s | Thm 0.2s |
| winograd | WSC019_john_so_short | yes | Thm 0.9s | Thm 1.0s | Thm* 1.0s | Thm 0.3s | Thm 0.5s |
| winograd | WSC020_billy_so_tall | yes | Thm 0.9s | Thm 1.0s | GaveUp | Thm 0.3s | Thm 0.2s |
| winograd | WSC024_sally_bad_start | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 0.7s | Thm 1.2s |
| winograd | WSC029_anna_did_better_studied | yes | Thm 1.0s | Thm 1.0s | Thm* 0.9s | Thm 0.4s | Thm 0.8s |
| winograd | WSC033_frank_bought_toaster | yes | Thm 2.1s | Thm 31.6s | GaveUp | Thm 12.3s | T/O |
| winograd | WSC044_cup_full | yes | Thm 1.6s | Thm 1.5s | Thm* 1.6s | Thm 0.7s | Thm 2.4s |
| winograd | WSC046_ann_indiscreet | yes | Thm 0.9s | Thm 1.0s | GaveUp | Thm 0.4s | Thm 0.4s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 1.6s | Thm 1.3s | GaveUp | Thm 1.0s | Thm 1.7s |
| winograd | WSC054_oak_right_of_house | yes | Thm 1.2s | Thm 2.2s | GaveUp | Thm 1.7s | Thm 6.3s |
| winograd | WSC056_see_garden_behind_wall | yes | Thm 0.9s | Thm 1.0s | GaveUp | Thm 0.7s | Thm 1.0s |
| winograd | WSC062_cant_see_stage | yes | Thm 1.1s | Thm 1.2s | GaveUp | Thm 0.4s | Thm 1.5s |
| winograd | WSC069_ann_asked_because_forgot | yes | Thm 1.1s | Thm 3.0s | Thm* 1.1s | Thm 0.5s | Thm 3.7s |
| winograd | WSC077_bob_generous | yes | Thm 1.7s | Thm 1.5s | Thm* 1.4s | Thm 0.7s | Thm 1.4s |
| winograd | WSC078_charlie_grateful | yes | Thm 1.3s | Thm 1.2s | GaveUp | Thm 0.6s | Thm 0.5s |
| winograd | WSC087_dog_was_hot | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 1.0s | Thm 0.7s |
| winograd | WSC091_anne_charming_woman | yes | Thm 1.0s | Thm 1.1s | GaveUp | Thm 0.8s | Thm 1.4s |
| winograd | WSC096_guy_unknown_unhappy | yes | Thm 0.9s | Thm 1.0s | GaveUp | Thm 0.3s | Thm 0.3s |
| winograd | WSC097_fish_was_hungry | yes | Thm 1.0s | Thm 1.0s | GaveUp | Thm 0.6s | Thm 1.9s |
| winograd | WSC098_worm_was_tasty | yes | Thm 1.3s | Thm 1.3s | Thm* 5.3s | Thm 0.6s | Thm 1.9s |
| winograd | WSC100_gum_couldnt_get_out | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 0.7s | T/O |
| winograd | WSC101_dog_waited_bottom | yes | Thm 2.8s | Thm 2.6s | GaveUp | Thm 3.0s | Thm 39.4s |
| winograd | WSC105_customer_to_police | yes | Thm 1.0s | Thm 1.2s | GaveUp | Thm 0.7s | Thm 0.5s |
| winograd | WSC106_teller_to_hospital | yes | Thm 1.1s | Thm 31.2s | Thm* 1.0s | Thm 0.5s | Thm 0.9s |
| winograd | WSC119_people_gripped | yes | Thm 0.9s | Thm 1.1s | GaveUp | Thm 0.5s | Thm 0.3s |
| winograd | WSC124_piano_broken_sing | yes | Thm 1.1s | Thm 1.6s | GaveUp | Thm 3.1s | Thm 2.3s |
| winograd | WSC127_sara_reads_book | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 1.1s | Thm 28.0s |
| winograd | WSC130_wind_knocked_flag | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 0.4s | Thm 3.2s |
| winograd | WSC139_sun_was_out | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.8s | Thm 1.2s |
| winograd | WSC141_lake_safer | yes | Thm 1.2s | Thm 1.2s | Thm* 1.3s | Thm 0.6s | Thm 1.8s |
| winograd | WSC143_shepherds_like_golfers | yes | Thm 1.4s | Thm 1.3s | GaveUp | Thm 0.9s | Thm 5.1s |
| winograd | WSC145_mary_could_work | yes | Thm 1.1s | Thm 1.0s | Thm* 4.5s | Thm 0.4s | Thm 1.8s |
| winograd | WSC151_jackson_lived_later | yes | Thm 0.9s | Thm 0.9s | GaveUp | Thm 0.4s | Thm 0.3s |
| winograd | WSC160_lowered_hands | yes | Thm 1.2s | Thm 1.0s | GaveUp | Thm 0.9s | Thm 1.6s |
| winograd | WSC161_terpsichore_hard | yes | Thm 1.0s | Thm 0.9s | GaveUp | Thm 0.4s | Thm 0.3s |
| winograd | WSC166_turned_off_tv | yes | Thm 2.7s | Thm 1.2s | GaveUp | Thm 4.4s | Thm 1.7s |
| winograd | WSC170_father_twelve_months | yes | Thm 1.6s | Thm 1.2s | GaveUp | Thm 0.7s | Thm 17.4s |
| winograd | WSC174_duck_get_away | yes | Thm 1.1s | Thm 1.5s | GaveUp | Thm 1.4s | Thm 4.6s |
| winograd | WSC175_archaeologists_hunted_evidence | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 0.6s | Thm 1.8s |
| winograd | WSC176_humans_hunted_deer | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 4.5s | Thm 18.9s |
| winograd | WSC202_jacket_great | yes | Thm 2.6s | Thm 1.3s | GaveUp | Thm 0.6s | Thm 2.0s |
| winograd | WSC208_xenophanes_childhood | yes | Thm 1.5s | Thm 1.2s | Thm* 1.3s | Thm 0.9s | Thm 2.3s |
| winograd | WSC209_emma_education | yes | Thm 1.0s | Thm 1.2s | GaveUp | Thm 0.5s | Thm 2.6s |
| winograd | WSC220_bill_dibs_quicker | yes | Thm 0.9s | Thm 1.1s | GaveUp | Thm 0.5s | Thm 0.6s |
| winograd | WSC222_tom_took_ralphs_bishop | yes | Thm 1.2s | Thm 1.2s | GaveUp | Thm 0.5s | Thm 0.9s |
| winograd | WSC229_bill_turn_over | yes | Thm 1.2s | Thm 1.6s | Thm* 1.1s | Thm 0.3s | Thm 0.8s |
| winograd | WSC232_boy_bunk_bed | yes | Thm 1.0s | Thm 1.1s | GaveUp | Thm 0.9s | Thm 0.6s |
| winograd | WSC235_billy_toy_not_accepted | yes | Thm 1.3s | Thm 1.3s | GaveUp | Thm 0.8s | Thm 1.3s |
| winograd | WSC236_toby_toy_not_shared | yes | Thm 1.2s | Thm 2.0s | Thm* 1.1s | Thm 0.6s | Thm 1.2s |
| winograd | WSC239_tommy_sympathetic_look | yes | Thm 2.2s | Thm 34.3s | GaveUp | Thm 4.5s | Thm 3.5s |
| winograd | WSC246_girl_will | yes | Thm 0.9s | Thm 0.9s | GaveUp | Thm 0.3s | Thm 0.2s |
| winograd | WSC254_eric_eager_because | yes | Thm 1.0s | Thm 1.1s | Thm* 1.0s | Thm 0.6s | Thm 0.9s |
| winograd | WSC257_joan_hungry | yes | Thm 0.9s | Thm 1.0s | Thm* 0.9s | Thm 0.5s | Thm 0.7s |
| winograd | WSC271_trainers_boyfriend | yes | Thm 1.2s | Thm 1.2s | Thm* 1.6s | Thm 2.4s | Thm 29.7s |
| winograd | WSC272_rebecca_suspected | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 9.9s |
| winograd | WSC278_alice_good_luck | yes | Thm 1.5s | Thm 1.1s | Thm* 1.0s | Thm 0.6s | Thm 1.7s |
| winograd | WSC280_ethan_was_it | yes | Thm 1.1s | Thm 1.4s | Thm* 1.0s | Thm 1.2s | Thm 1.1s |
