# TQ batch report 20261213-222236

Started 2026-12-13 22:22, finished 2026-12-14 00:05; budget 6h30m, used 1h43m.  235 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: a contradiction was found (contradiction.md).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 235 | 177 | 162 | 2 | 73 | 0 | 0 | 0 |
| E | 235 | 145 | 130 | 0 | 104 | 0 | 1 | 0 |
| SUPr | 235 | 128 | 113 | 113 | 122 | 0 | 0 | 0 |
| cvc5 | 235 | 159 | 144 | 0 | 90 | 0 | 0 | 1 |
| iProver | 235 | 161 | 146 | 0 | 88 | 0 | 0 | 1 |
| Leo-III | 235 | 148 | 133 | 130 | 102 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| spatial | 48 | 45 | 45 | 40 | 45 | 45 | 45 |
| sumo | 57 | 50 | 20 | 45 | 20 | 38 | 23 |
| temporal | 57 | 9 | 7 | 12 | 21 | 7 | 7 |
| winograd | 73 | 73 | 73 | 31 | 73 | 71 | 73 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

58 TQs were proved by no prover, and 5 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 21 | 21 | 17 | 20 | 20 | 19 | 18 |
| proof steps | 11–25 | 113 | 113 | 99 | 74 | 99 | 111 | 99 |
| proof steps | 26–50 | 20 | 20 | 13 | 8 | 12 | 15 | 13 |
| proof steps | 51–100 | 5 | 5 | 1 | 1 | 1 | 1 | 1 |
| proof steps | > 100 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| proof steps | unknown (cvc5 core only) | 12 | 0 | 0 | 5 | 12 | 0 | 0 |
| symbols | 1–5 | 22 | 22 | 20 | 20 | 22 | 20 | 20 |
| symbols | 6–10 | 89 | 89 | 78 | 63 | 78 | 88 | 78 |
| symbols | 11–20 | 55 | 43 | 31 | 24 | 42 | 36 | 31 |
| symbols | 21–40 | 5 | 5 | 1 | 0 | 1 | 1 | 1 |
| symbols | unknown | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| higher-order relations | no | 172 | 160 | 130 | 108 | 144 | 146 | 131 |
| numbers | yes | 19 | 7 | 5 | 11 | 19 | 5 | 5 |
| numbers | no | 153 | 153 | 125 | 97 | 125 | 141 | 126 |
| arithmetic | yes | 9 | 2 | 1 | 2 | 9 | 1 | 1 |
| arithmetic | no | 163 | 158 | 129 | 106 | 135 | 145 | 130 |
| all axioms Horn | yes | 113 | 101 | 77 | 94 | 91 | 94 | 78 |
| all axioms Horn | no | 59 | 59 | 53 | 14 | 53 | 52 | 53 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 160 | 27 | 8 | 0 | 9 | 2 | 102 |
| E | 130 | 18 | 8 | 0 | 5 | 1 | 77 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 144 | - | 8 | 0 | 21 | 10 | 98 |
| iProver | 146 | 17 | 8 | 0 | 6 | 2 | 92 |
| Leo-III | 3 | 8 | 1 | 0 | 2 | 1 | 3 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–1000 | 19 | 17 | 0 | 11 | 0 | 8 | 0 |
| 1001–10000 | 25 | 21 | 12 | 22 | 12 | 21 | 12 |
| 10001–20000 | 172 | 120 | 118 | 83 | 132 | 116 | 118 |
| 20001–50000 | 10 | 10 | 10 | 4 | 10 | 10 | 10 |
| > 50000 | 9 | 9 | 5 | 8 | 5 | 6 | 8 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–500 | 19 | 17 | 0 | 11 | 0 | 8 | 0 |
| 501–2000 | 25 | 21 | 12 | 22 | 12 | 21 | 12 |
| 2001–5000 | 179 | 127 | 125 | 87 | 139 | 123 | 125 |
| 5001–10000 | 3 | 3 | 3 | 0 | 3 | 3 | 3 |
| > 10000 | 9 | 9 | 5 | 8 | 5 | 6 | 8 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZoneRepairPolicy.kif | 15 | 16 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| tinySUMO.kif + tinyHOL.kif | 374 | 155 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 616 | 202 | 17 | 16 | 0 | 11 | 0 | 7 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 25 | 21 | 12 | 22 | 12 | 21 | 12 |
| Merge + MILO | 15910 | 3753 | 31 | 29 | 29 | 27 | 29 | 29 | 29 |
| Merge + MILO + background.kif | 15932 | 3753 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 36 | 8 | 7 | 6 | 14 | 7 | 7 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 21 | 1 | 0 | 6 | 7 | 0 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 17495 | 4172 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif | 18900 | 4499 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 44 | 44 | 44 | 17 | 44 | 44 | 44 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 19112 | 4244 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 19574 | 4353 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 19587 | 4381 | 3 | 3 | 3 | 1 | 3 | 2 | 3 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 8 | 8 | 8 | 4 | 8 | 7 | 8 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 4 | 4 | 4 | 3 | 4 | 4 | 4 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 20276 | 4598 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 20352 | 4528 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 21123 | 4838 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 21420 | 5232 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 22740 | 5562 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 9 | 9 | 5 | 8 | 5 | 6 | 8 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ZoneRepairPolicy.kif | 16 | 15 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| tinySUMO.kif + tinyHOL.kif | 155 | 374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 202 | 616 | 17 | 16 | 0 | 11 | 0 | 7 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 25 | 21 | 12 | 22 | 12 | 21 | 12 |
| Merge + MILO | 3753 | 15910 | 31 | 29 | 29 | 27 | 29 | 29 | 29 |
| Merge + MILO + background.kif | 3753 | 15932 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 36 | 8 | 7 | 6 | 14 | 7 | 7 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 21 | 1 | 0 | 6 | 7 | 0 | 0 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Food.kif | 4135 | 17230 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 4172 | 17495 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 44 | 44 | 44 | 17 | 44 | 44 | 44 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 4244 | 19112 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 4353 | 19574 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 4381 | 19587 | 3 | 3 | 3 | 1 | 3 | 2 | 3 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 4 | 4 | 4 | 3 | 4 | 4 | 4 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 8 | 8 | 8 | 4 | 8 | 7 | 8 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Geography.kif | 4499 | 18900 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 4528 | 20352 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 4598 | 20276 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 4838 | 21123 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 5232 | 21420 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 5562 | 22740 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 9 | 9 | 5 | 8 | 5 | 6 | 8 |

## TQs whose own assertions contradict the knowledge base

A prover found the TQ's assertions inconsistent with the KB without using the conjecture.  This does not halt the run: it is intended in tests of inconsistency detection (e.g. TQG2), but otherwise means the test, or the KB axioms it meets, need a look.  The TQ assertions each proof used:

- `sumo/TQG2` (cvc5): `(mother Entity2-1 Entity2-2)`; `(father Entity2-1 Entity2-2)`
- `sumo/TQG2` (iProver): `(mother Entity2-1 Entity2-2)`; `(father Entity2-1 Entity2-2)`

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| spatial | H2_two_openings_perforation | yes | Thm 1.3s | Thm 1.6s | Thm* 1.4s | Thm 0.4s | Thm 1.5s | Thm* 3.6s |
| spatial | H3_perforation_not_cavity | yes | Thm 1.4s | Thm 1.3s | Thm* 1.3s | Thm 0.9s | Thm 1.2s | Thm* 3.3s |
| spatial | H6_cavity_has_no_opening | yes | Thm 1.3s | Thm 1.4s | Thm* 1.3s | Thm 0.4s | Thm 0.7s | Thm* 3.4s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 2.5s | Thm 8.1s | Thm* 1.6s | Thm 2.0s | Thm 3.9s | Thm* 14.7s |
| spatial | SP001_book_on_table | yes | Thm 1.6s | Thm 1.8s | Thm* 1.5s | Thm 0.5s | Thm 1.0s | Thm* 3.9s |
| spatial | SP007_plane_above_cloud | yes | Thm 2.0s | Thm 2.1s | Thm* 1.9s | Thm 1.8s | Thm 3.0s | Thm* 5.8s |
| spatial | SP011_vase_on_shelf_above_desk | yes | Thm 2.3s | Thm 2.4s | Thm* 1.9s | Thm 1.2s | Thm 2.9s | Thm* 11.1s |
| spatial | SP012_fly_above_cake_on_plate | yes | Thm 2.2s | Thm 2.1s | Thm* 1.7s | Thm 1.0s | Thm 2.7s | Thm* 10.7s |
| spatial | SP013_shower_above_floor | yes | Thm 1.5s | Thm 1.7s | Thm* 1.6s | Thm 1.1s | Thm 1.6s | Thm* 5.0s |
| spatial | SP014_hammock_above_ground | yes | Thm 1.2s | Thm 1.2s | Thm* 1.1s | Thm 0.4s | Thm 0.7s | Thm* 3.5s |
| spatial | SP015_attic_above_basement | yes | Thm 3.3s | Thm 2.3s | Thm* 1.9s | Thm 2.0s | Thm 3.2s | Thm* 11.1s |
| spatial | SP019_plate_between_fork_and_knife | yes | Thm 2.0s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 2.8s | Thm* 5.5s |
| spatial | SP021_left_is_antisymmetric | yes | Thm 2.0s | Thm 2.2s | Thm* 2.2s | Thm 1.6s | Thm 1.9s | Thm* 6.2s |
| spatial | SP022_not_both_left_and_right | yes | Thm 1.5s | Thm 1.7s | Thm* 1.4s | Thm 1.2s | Thm 1.6s | Thm* 5.2s |
| spatial | SP023_right_of_and_left_of | yes | Thm 1.8s | Thm 1.8s | Thm* 1.7s | Thm 1.2s | Thm 1.6s | Thm* 12.5s |
| spatial | SP024_middle_floor_between | yes | Thm 1.8s | Thm 1.9s | Thm* 1.7s | Thm 1.4s | Thm 2.2s | Thm* 5.6s |
| spatial | SP026_north_and_south | yes | Thm 1.7s | Thm 1.6s | Thm* 1.5s | Thm 0.9s | Thm 1.6s | Thm* 4.9s |
| spatial | SP028_three_towns_north | yes | Thm 1.9s | Thm 2.0s | Thm* 1.8s | Thm 1.1s | Thm 1.8s | Thm* 5.9s |
| spatial | SP032_pole_vertical_not_horizontal | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP035_adjacent_not_touching_is_near | yes | Thm 1.3s | Thm 1.2s | Thm* 1.1s | Thm 0.5s | Thm 1.1s | Thm* 3.0s |
| spatial | SP039_shared_wall_overlap | yes | Thm 1.3s | Thm 1.4s | Thm* 1.2s | Thm 0.7s | Thm 0.8s | Thm* 3.6s |
| spatial | SP046_ball_in_box | yes | Thm 2.6s | Thm 4.2s | GaveUp | Thm 12.8s | Thm 3.8s | Thm* 11.0s |
| spatial | SP047_apple_in_bag_in_box | yes | Thm 3.3s | Thm 17.8s | GaveUp | Thm 28.4s | Thm 7.6s | Thm* 16.4s |
| spatial | SP049_bird_in_cave | yes | Thm 2.2s | Thm 2.5s | Thm* 2.1s | Thm 1.5s | Thm 3.5s | Thm* 8.2s |
| spatial | SP051_backpack_bigger_than_book | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP052_truck_box_pencil_size | yes | Thm 2.0s | Thm 2.2s | Thm* 1.7s | Thm 2.5s | Thm 2.1s | Thm* 7.6s |
| spatial | SP053_one_car_per_bay | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 0.8s | Thm 2.2s | Thm* 5.8s |
| spatial | SP054_key_in_coat_pocket | yes | Thm 2.2s | Thm 3.7s | GaveUp | Thm 13.0s | Thm 2.9s | Thm* 8.3s |
| spatial | SP058_inside_has_interior_part | yes | Thm 1.5s | Thm 1.8s | Thm* 1.6s | Thm 1.0s | Thm 1.8s | Thm* 7.3s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 1.6s | Thm 1.9s | Thm* 1.5s | Thm 1.3s | Thm 2.7s | Thm* 5.8s |
| spatial | SP060_hole_does_not_overlap_host | yes | Thm 1.6s | Thm 1.5s | Thm* 14.3s | Thm 0.5s | Thm 1.0s | Thm* 4.0s |
| spatial | SP061_hole_connected_to_host | yes | Thm 1.4s | Thm 1.5s | Thm* 1.3s | Thm 0.4s | Thm 0.5s | Thm* 3.3s |
| spatial | SP063_handle_part_of_host | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 1.8s | Thm* 4.6s |
| spatial | SP064_holes_in_cheese | yes | Thm 1.3s | Thm 1.4s | Thm* 1.5s | Thm 0.4s | Thm 0.2s | Thm* 3.6s |
| spatial | SP065_cork_tip_fills_neck | yes | Thm 1.7s | Thm 1.8s | Thm* 1.5s | Thm 0.6s | Thm 1.4s | Thm* 4.9s |
| spatial | SP066_plug_fills_drain | yes | Thm 1.8s | Thm 1.7s | Thm* 1.6s | Thm 0.7s | Thm 1.6s | Thm* 5.1s |
| spatial | SP069_filler_touch_reaches_hole | yes | Thm 1.5s | Thm 1.8s | Thm* 1.7s | Thm 0.6s | Thm 1.7s | Thm* 4.5s |
| spatial | SP073_coin_inside_piggy_bank | yes | Thm 1.5s | Thm 1.8s | Thm* 1.7s | Thm 1.2s | Thm 1.8s | Thm* 4.9s |
| spatial | SP075_tunnel_holes_overlap | yes | Thm 2.7s | Thm 2.4s | Thm* 1.9s | Thm 2.5s | Thm 3.9s | Thm* 8.9s |
| spatial | SP080_honey_jar | yes | Thm 1.5s | Thm 1.5s | Thm* 1.7s | Thm 0.7s | Thm 2.0s | Thm* 5.8s |
| spatial | SP084_air_in_ball | yes | Thm 1.9s | Thm 1.7s | Thm* 1.7s | Thm 0.9s | Thm 2.5s | Thm* 6.0s |
| spatial | SP086_label_below_lid | yes | Thm 2.1s | Thm 6.6s | Thm* 1.8s | Thm 1.6s | Thm 3.2s | Thm* 7.4s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 1.6s | Thm 1.8s | Thm* 1.6s | Thm 16.3s | Thm 7.9s | Thm* 8.9s |
| spatial | SP093_lid_has_container | yes | Thm 1.6s | Thm 1.7s | Thm* 1.4s | Thm 1.2s | Thm 1.4s | Thm* 4.3s |
| spatial | SP097_box_ball_marble | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 2.5s | Thm 2.5s | Thm* 9.2s |
| spatial | SP099_milk_in_carton_in_fridge | yes | Thm 1.7s | Thm 2.6s | GaveUp | Thm 12.5s | Thm 5.9s | Thm* 6.1s |
| spatial | SP100_tray_carries_glass | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 2.0s | Thm* 6.5s |
| sumo | COLREG_D11_CQ1_cpatWithinExtremisThresh_MCB_LKC | yes | Thm 1.4s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_D12_CQ1_giveWayVessel_MCB_LKC | yes | Thm 1.1s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_D2_CQ3_giveWayVessel_LKC_MCB | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D6_CQ3_overtakingDuty_LKC_MCB | yes | Thm 0.7s | GaveUp | Thm* 0.5s | GaveUp | Unknown | TypeError |
| sumo | COLREG_Deontic_1_prohibition_passes_to_subclass | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_H2_LINK1_not_overtakingSituation_MCB_LKC | yes | Thm 0.9s | GaveUp | Thm* 0.9s | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_LINK6_requiredManeuverType_LKC_MCB_AlterCourseStarboard | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_LINK8_obligatoryNextAction_MCB_LKC_AlterCourseStarboard | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_Rule13_2_overtaken_vessel_stands_on | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule13_4_overtaking_vessel_action_due | yes | Thm 0.8s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule15_1_crossing_ahead_prohibited | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule16_1_action_due_maneuver_obligatory | yes | Thm 0.6s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule17_1_stand_on_keeps_course_and_speed | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule17_8_stand_on_shall_act_holding_on_prohibited | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_S1_1_LINK3_crossingSituation_MCB_LKC | yes | Thm 0.7s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_3_CQ2_showingPortAspect_LKC_MCB | yes | T/O | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S2_1_CQ1_overtakingSituation_LKC_MCB | yes | Thm 0.7s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | M04_belief_not_factive | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | Hang |
| sumo | M07_holds_during_not_now | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| sumo | M14_likely_not_truth | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | Hang |
| sumo | M17_doubts_not_believes | yes | T/O | GaveUp | Thm* 1.4s | GaveUp | Unknown | T/O |
| sumo | ROE03_permissible | yes | Thm 0.6s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE04_restrictive_default | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE104_series63e_fcr_toward_element_prohibited | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE114n_series52e_whole_flight_partly_over_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE116_series92f_neutralized_in_area_authorized | yes | Thm 0.9s | GaveUp | CSat | GaveUp | Thm 0.5s | TypeError |
| sumo | ROE126_series63g_illumination_authorized | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE131_series60_fcr_warning_prohibited_by_63a | yes | CSat | GaveUp | Thm* 0.8s | GaveUp | CSat | TypeError |
| sumo | ROE134n_series92f_measure_not_in_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE143n_series20c_force_for_other_mission_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE148n_prohibition_without_role_reaches_nothing_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE29_selfdefense_default_overlap | yes | Thm 0.8s | GaveUp | Thm* 0.9s | GaveUp | Thm 1.1s | TypeError |
| sumo | ROE39_measure_conflict_same_class | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE49c_response_requires_harassment | yes | CSat | GaveUp | Thm* 0.8s | GaveUp | CSat | TypeError |
| sumo | ROE51d_aws_manual_use_still_series84 | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE54_article5_process_by_nato_member | yes | Thm 1.0s | GaveUp | Thm* 1.0s | GaveUp | Thm 1.2s | TypeError |
| sumo | ROE60d_contained_not_in_force_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE66a_response_not_approval_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE67_article5_roles | yes | CSat | GaveUp | CSat | GaveUp | Sat | TypeError |
| sumo | ROE67b_ship_target_not_state_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE67d_declaration_not_armed_attack_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE68_attack_in_neo_not_illegal_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE81n_series25a_other_person_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE85n_series25e_deadly_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE06_subsumption_negative | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE07_class_derivation | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | TQC2b | yes | Thm* 10.5s | GaveUp | Thm* 5.6s | GaveUp | Unknown | Thm* 5.3s |
| sumo | TQG17 | yes | Thm 5.2s | Thm 5.2s | Thm* 5.1s | Thm 0.3s | Thm 0.4s | Thm* 3.8s |
| sumo | TQG2 | yes | Thm 6.1s | Thm 6.1s | Thm* 5.5s | TQ-CONTRA | TQ-CONTRA | Thm* 5.0s |
| sumo | TQG20 | yes | Thm 5.0s | CONTRA | Thm* 4.4s | Thm 0.0s | Thm 0.1s | Thm* 0.9s |
| sumo | TQG27 | yes | Thm* 4.8s | GaveUp | Thm* 5.3s | GaveUp | Unknown | Thm* 4.5s |
| sumo | TQG37 | yes | Thm 7.7s | Thm 7.6s | GaveUp | Thm 12.4s | Thm 0.6s | Thm* 7.7s |
| sumo | TQG3_a | yes | Thm 5.0s | Thm 4.7s | Thm* 4.7s | Thm 0.5s | Thm 0.9s | Thm* 4.4s |
| sumo | TQG48 | yes | Thm 4.1s | GaveUp | Thm* 3.9s | GaveUp | Thm 0.4s | TypeError |
| sumo | TQG5 | yes | Thm 5.5s | Thm 5.2s | Thm* 5.1s | Thm 1.8s | Thm 0.8s | Thm* 3.3s |
| sumo | TQM3 | yes | Error | GaveUp | T/O | GaveUp | Unknown | TypeError |
| sumo | ZRP04_closed_role_requirements_satisfied | yes | Thm 0.6s | GaveUp | GaveUp | GaveUp | Thm 0.1s | TypeError |
| temporal | test_back_M2_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M5_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M7_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_sch_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_dec_plus_30 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M3_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M9_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_1900 | yes | Thm 1.6s | Thm 1.5s | Thm* 1.6s | Thm 0.5s | Thm 0.2s | Thm* 5.4s |
| temporal | test_leap_def_2100 | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.5s | Thm 0.4s | Thm* 5.6s |
| temporal | test_mix_m_short_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_leap_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_norm_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sch_last_sat_mar | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2025_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2026_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_mar1_2024 | yes | Thm 1.4s | Thm 1.4s | Thm* 1.4s | Thm 0.4s | Thm 0.3s | Thm* 5.7s |
| temporal | q5_feb1900_is_28 | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.4s | Thm 0.3s | Thm 4.4s |
| temporal | q10_last_weekday_always_valid | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 13.4s | Thm 0.5s | Thm* 6.3s |
| temporal | q11_date_result_unique | yes | Thm 1.4s | Thm 1.4s | Thm* 1.5s | Thm 0.4s | Thm 0.3s | Thm 3.9s |
| temporal | WP020_thousand_minutes | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP031_halloween_2027_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP046_shift_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP049_concert_music_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP053_fiscal_quarter | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP072_july4_1776_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP095_leap_day_2028_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP098_birthday_in_17_days | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP012_assisted | yes | Hang | GaveUp | Thm* 1.7s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP022_assisted | yes | Hang | GaveUp | Thm* 1.9s | Thm 0.7s | T/O | Inappropriate |
| temporal | WP023_assisted | yes | Hang | GaveUp | Thm* 2.0s | Thm 0.9s | T/O | Inappropriate |
| temporal | WP026_assisted | yes | Thm 1.9s | GaveUp | Thm* 1.5s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP029_assisted | yes | Hang | GaveUp | Thm* 1.8s | Thm 0.5s | T/O | Inappropriate |
| temporal | WP031_assisted | yes | Hang | GaveUp | Thm* 1.6s | Thm 46.1s | T/O | Inappropriate |
| temporal | WP032_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP040_assisted | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP062_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP089_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP093_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP097_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP098_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP012_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP014_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP021_core | yes | Thm 0.9s | Thm 0.9s | Thm* 0.8s | Thm 0.0s | Thm 0.1s | Thm 0.7s |
| temporal | WP037_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP045_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP046_core | yes | Hang | GaveUp | GaveUp | Thm 15.2s | T/O | Inappropriate |
| temporal | WP047_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP057_core | yes | Thm 1.6s | GaveUp | Thm* 1.3s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 12.6s | T/O | Inappropriate |
| temporal | WP070_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP073_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP075_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP078_core | yes | Hang | GaveUp | GaveUp | Thm 15.2s | T/O | Inappropriate |
| temporal | WP084_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP095_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| winograd | WSC005_joan_received_help | yes | Thm 2.8s | Thm 2.3s | GaveUp | Thm 1.1s | T/O | Thm* 21.6s |
| winograd | WSC006_susan_gave_help | yes | Thm 2.2s | Thm 12.3s | GaveUp | Thm 1.2s | Thm 16.2s | Thm* 17.1s |
| winograd | WSC007_paul_not_successful | yes | Thm 1.7s | Thm 2.0s | Thm* 1.9s | Thm 1.4s | Thm 2.0s | Thm* 6.2s |
| winograd | WSC010_witness_reluctant_to_answer | yes | Thm 2.1s | Thm 2.5s | Thm* 1.9s | Thm 1.2s | Thm 2.9s | Thm* 6.1s |
| winograd | WSC018_table_made_of_styrofoam | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 1.2s | Thm 3.1s | Thm* 6.4s |
| winograd | WSC019_john_so_short | yes | Thm 1.8s | Thm 1.9s | Thm* 1.8s | Thm 1.0s | Thm 2.2s | Thm* 6.3s |
| winograd | WSC021_tom_reached_top | yes | Thm 3.1s | Thm 3.4s | GaveUp | Thm 2.9s | Thm 10.3s | Thm* 9.6s |
| winograd | WSC026_shelf_not_level | yes | Thm 1.5s | Thm 1.5s | Thm* 1.4s | Thm 0.5s | Thm 1.1s | Thm* 3.4s |
| winograd | WSC035_jim_yelled_upset | yes | Thm 1.8s | Thm 1.9s | Thm* 1.9s | Thm 0.8s | Thm 1.7s | Thm* 5.4s |
| winograd | WSC036_jim_comforted_upset | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 1.1s | Thm 1.6s | Thm* 4.9s |
| winograd | WSC037_sack_above_moved_first | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 3.4s | Thm* 7.3s |
| winograd | WSC040_pete_envies_because_successful | yes | Thm 2.1s | Thm 1.9s | Thm* 1.7s | Thm 1.0s | Thm 2.7s | Thm* 5.8s |
| winograd | WSC044_cup_full | yes | Thm 2.1s | Thm 2.2s | Thm* 1.9s | Thm 1.1s | Thm 2.8s | Thm* 6.2s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 2.0s | Thm* 6.2s |
| winograd | WSC058_hair_removed | yes | Thm 2.3s | Thm 2.4s | GaveUp | Thm 1.4s | Thm 2.4s | Thm* 10.5s |
| winograd | WSC060_train_was_delayed | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 1.0s | Thm* 4.7s |
| winograd | WSC066_rain_continued_and | yes | Thm 1.6s | Thm 3.3s | GaveUp | Thm 0.6s | Thm 2.8s | Thm* 6.3s |
| winograd | WSC067_rag_in_trash | yes | Thm 2.2s | Thm 2.7s | GaveUp | Thm 13.9s | Thm 17.3s | Thm* 14.8s |
| winograd | WSC082_adam_would_have_lost | yes | Thm 1.8s | Thm 1.7s | Thm* 1.6s | Thm 1.6s | Thm 1.9s | Thm* 7.6s |
| winograd | WSC085_con_artist_gets_money | yes | Thm 2.0s | Thm 1.9s | Thm* 1.7s | Thm 1.0s | Thm 2.4s | Thm* 5.3s |
| winograd | WSC090_mouse_too_cautious | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 6.9s | Thm* 6.7s |
| winograd | WSC094_daughter_strange_barking | yes | Thm 2.2s | Thm 2.0s | GaveUp | Thm 2.1s | Thm 13.2s | Thm* 6.3s |
| winograd | WSC097_fish_was_hungry | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 3.2s | Thm* 6.1s |
| winograd | WSC100_gum_couldnt_get_out | yes | Thm 3.2s | Thm 3.9s | GaveUp | Thm 1.2s | T/O | Thm* 19.5s |
| winograd | WSC102_cat_waited_top | yes | Thm 2.0s | Thm 2.3s | GaveUp | Thm 12.4s | Thm 10.7s | Thm* 9.3s |
| winograd | WSC109_john_impressed | yes | Thm 1.9s | Thm 2.4s | Thm* 1.9s | Thm 1.7s | Thm 9.7s | Thm* 8.9s |
| winograd | WSC111_bob_very_ill | yes | Thm 1.5s | Thm 1.8s | Thm* 1.7s | Thm 1.2s | Thm 1.7s | Thm* 6.4s |
| winograd | WSC113_couple_fifteen | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 0.8s | Thm 0.5s | Thm* 4.8s |
| winograd | WSC114_parents_snobs | yes | Thm 2.0s | Thm 1.8s | Thm* 1.9s | Thm 0.8s | Thm 1.4s | Thm* 4.5s |
| winograd | WSC115_mark_more_truthful | yes | Thm 2.3s | Thm 2.0s | Thm* 1.9s | Thm 1.0s | Thm 2.6s | Thm* 5.4s |
| winograd | WSC116_pete_more_skeptical | yes | Thm 2.7s | Thm 1.9s | Thm* 1.7s | Thm 1.1s | Thm 3.1s | Thm* 6.8s |
| winograd | WSC118_moving_into_new_house | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 11.7s | Thm* 6.4s |
| winograd | WSC120_books_popular | yes | Thm 1.9s | Thm 2.0s | Thm* 1.5s | Thm 1.0s | Thm 0.9s | Thm* 5.3s |
| winograd | WSC122_piece_loved_since_child | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 1.7s | Thm 2.5s | Thm* 6.8s |
| winograd | WSC126_backpack_under_newspaper | yes | Thm 1.9s | Thm 6.8s | Thm* 1.7s | Thm 1.0s | Thm 2.4s | Thm* 12.8s |
| winograd | WSC127_sara_reads_book | yes | Thm 2.3s | Thm 2.3s | GaveUp | Thm 1.5s | Thm 49.8s | Thm* 7.8s |
| winograd | WSC129_tide_knocked_castle | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 0.7s | Thm 13.1s | Thm* 5.6s |
| winograd | WSC130_wind_knocked_flag | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 0.6s | Thm 5.6s | Thm* 5.2s |
| winograd | WSC140_cloud_was_gone | yes | Thm 1.5s | Thm 1.4s | GaveUp | Thm 0.6s | Thm 1.1s | Thm* 3.5s |
| winograd | WSC143_shepherds_like_golfers | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.2s | Thm 9.8s | Thm* 8.7s |
| winograd | WSC156_guard_chickens | yes | Thm 1.5s | Thm 1.8s | GaveUp | Thm 1.6s | Thm 11.0s | Thm* 8.4s |
| winograd | WSC160_lowered_hands | yes | Thm 1.5s | Thm 1.5s | GaveUp | Thm 1.0s | Thm 2.3s | Thm* 4.2s |
| winograd | WSC162_tina_easier | yes | Thm 2.0s | Thm 1.9s | Thm* 1.9s | Thm 0.8s | Thm 0.7s | Thm* 5.6s |
| winograd | WSC166_turned_off_tv | yes | Thm 4.1s | Thm 2.3s | GaveUp | Thm 4.8s | Thm 2.5s | Thm* 13.9s |
| winograd | WSC170_father_twelve_months | yes | Thm 2.4s | Thm 1.7s | GaveUp | Thm 1.0s | Thm 17.9s | Thm* 6.7s |
| winograd | WSC171_kamchatka_defeated | yes | Thm 2.6s | Thm 2.2s | GaveUp | Thm 12.7s | Thm 2.4s | Thm* 9.2s |
| winograd | WSC180_stars_cooperative | yes | Thm 1.9s | Thm 2.2s | Thm* 1.9s | Thm 1.9s | Thm 2.4s | Thm* 7.2s |
| winograd | WSC193_pin_left_hole | yes | Thm 3.1s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 0.9s | Thm* 8.1s |
| winograd | WSC194_carrot_had_hole | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 2.9s | Thm* 5.6s |
| winograd | WSC199_table_too_wide | yes | Thm 1.7s | Thm 1.5s | GaveUp | Thm 0.8s | Thm 0.4s | Thm* 4.9s |
| winograd | WSC205_john_promised_to_leave | yes | Thm 2.6s | Thm 5.8s | Thm* 2.0s | Thm 1.6s | Thm 9.3s | Thm* 20.4s |
| winograd | WSC206_bill_ordered_to_leave | yes | Thm 1.9s | Thm 1.8s | Thm* 1.5s | Thm 0.4s | Thm 2.0s | Thm* 3.9s |
| winograd | WSC207_goodman_research | yes | Thm 1.5s | Thm 1.6s | GaveUp | Thm 1.0s | Thm 9.7s | Thm* 5.1s |
| winograd | WSC210_mother_place_taken | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.5s | Thm 0.4s | Thm* 4.1s |
| winograd | WSC212_susan_did_not_answer | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.3s | Thm* 3.8s |
| winograd | WSC213_joe_received_report | yes | Thm 2.0s | Thm 2.3s | GaveUp | Thm 1.6s | Thm 29.9s | Thm* 8.4s |
| winograd | WSC218_barman_bathroom_key | yes | Thm 2.3s | Thm 7.3s | GaveUp | Thm 1.0s | Thm 2.4s | Thm* 13.2s |
| winograd | WSC219_dan_dibs_slow | yes | Thm 2.5s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 2.8s | Thm* 5.8s |
| winograd | WSC221_tom_moved_bishop | yes | Thm 2.6s | Thm 2.1s | Thm* 1.8s | Thm 2.6s | Thm 3.3s | Thm* 5.7s |
| winograd | WSC226_ralph_walk | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.2s | Thm* 4.0s |
| winograd | WSC229_bill_turn_over | yes | Thm 1.5s | Thm 1.9s | Thm* 1.5s | Thm 0.4s | Thm 1.0s | Thm* 4.4s |
| winograd | WSC232_boy_bunk_bed | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 1.8s | Thm 1.1s | Thm* 6.0s |
| winograd | WSC236_toby_toy_not_shared | yes | Thm 2.7s | Thm 11.8s | Thm* 2.0s | Thm 1.9s | Thm 3.1s | Thm* 16.3s |
| winograd | WSC237_lily_silence | yes | Thm 2.9s | Thm 3.3s | Thm* 1.9s | Thm 1.1s | Thm 3.1s | Thm* 8.2s |
| winograd | WSC245_woman_chest | yes | Thm 1.4s | Thm 1.2s | GaveUp | Thm 0.4s | Thm 1.2s | Thm* 3.6s |
| winograd | WSC253_george_eager_though | yes | Thm 2.0s | Thm 2.2s | Thm* 1.9s | Thm 1.2s | Thm 2.8s | Thm* 6.6s |
| winograd | WSC259_trees_like_poles | yes | Thm 1.6s | Thm 1.3s | GaveUp | Thm 0.5s | Thm 1.5s | Thm* 3.6s |
| winograd | WSC269_trainer_slept_with | yes | Thm 2.4s | Thm 2.8s | Thm* 1.8s | Thm 1.5s | Thm 10.4s | Thm* 15.8s |
| winograd | WSC273_rebecca_regretted | yes | Thm 2.7s | Thm 7.5s | Thm* 2.0s | Thm 4.7s | Thm 8.4s | Thm* 21.2s |
| winograd | WSC274_ovid_influenced_shakespeare | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 0.5s | Thm 0.4s | Thm* 4.0s |
| winograd | WSC281_luke_was_it | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 1.3s | Thm 0.5s | Thm* 5.4s |
| winograd | WSC282_judges_stupid | yes | Thm 2.1s | Thm 2.2s | Thm* 1.8s | Thm 1.1s | Thm 2.6s | Thm* 6.2s |
| winograd | WSC285_new_password_memorable | yes | Thm 1.8s | Thm 2.0s | Thm* 1.8s | Thm 1.3s | Thm 0.6s | Thm* 6.2s |
