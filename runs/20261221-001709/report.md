# TQ batch report 20261221-001709

Started 2026-12-21 00:17, finished 2026-12-21 00:38; budget 5h40m, used 21m09s.  29 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: a contradiction was found (contradiction.md).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 29 | 21 | 19 | 0 | 10 | 0 | 0 | 0 |
| E | 29 | 21 | 19 | 0 | 10 | 0 | 0 | 0 |
| SUPr | 29 | 14 | 12 | 12 | 17 | 0 | 0 | 0 |
| cvc5 | 29 | 22 | 20 | 0 | 8 | 0 | 1 | 0 |
| iProver | 29 | 21 | 19 | 0 | 10 | 0 | 0 | 0 |
| Leo-III | 29 | 21 | 19 | 19 | 10 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| spatial | 9 | 9 | 9 | 6 | 9 | 9 | 9 |
| sumo | 6 | 4 | 4 | 4 | 4 | 4 | 4 |
| temporal | 6 | 0 | 0 | 0 | 1 | 0 | 0 |
| winograd | 8 | 8 | 8 | 4 | 8 | 8 | 8 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

9 TQs were proved by no prover, and 0 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| proof steps | 11–25 | 16 | 16 | 16 | 10 | 16 | 16 | 16 |
| proof steps | 26–50 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| proof steps | unknown (cvc5 core only) | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| symbols | 1–5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| symbols | 6–10 | 11 | 11 | 11 | 7 | 11 | 11 | 11 |
| symbols | 11–20 | 7 | 6 | 6 | 3 | 7 | 6 | 6 |
| higher-order relations | no | 20 | 19 | 19 | 12 | 20 | 19 | 19 |
| numbers | yes | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| numbers | no | 19 | 19 | 19 | 12 | 19 | 19 | 19 |
| arithmetic | yes | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| arithmetic | no | 19 | 19 | 19 | 12 | 19 | 19 | 19 |
| all axioms Horn | yes | 12 | 11 | 11 | 9 | 12 | 11 | 11 |
| all axioms Horn | no | 8 | 8 | 8 | 3 | 8 | 8 | 8 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 19 | 28 | 8 | 0 | 0 | 0 | 12 |
| E | 19 | 21 | 8 | 0 | 0 | 0 | 11 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 20 | - | 9 | 0 | 1 | 1 | 13 |
| iProver | 19 | 21 | 8 | 0 | 1 | 2 | 11 |
| Leo-III | 0 | - | - | 0 | 0 | 0 | 0 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1001–10000 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 10001–20000 | 26 | 18 | 18 | 11 | 19 | 18 | 18 |
| > 50000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 501–2000 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 2001–5000 | 26 | 18 | 18 | 11 | 19 | 18 | 18 |
| > 10000 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + Transportation.kif | 7194 | 1833 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 15910 | 3753 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + background.kif | 15932 | 3753 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 4 | 0 | 0 | 0 | 1 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif | 16313 | 3782 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif + DateTimeWordProblems.kif | 16427 | 3799 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 16448 | 3797 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 8 | 8 | 8 | 4 | 8 | 8 | 8 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + Transportation.kif | 1833 | 7194 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 3753 | 15910 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + background.kif | 3753 | 15932 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 4 | 0 | 0 | 0 | 1 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif | 3782 | 16313 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 3797 | 16448 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif + DateTimeWordProblems.kif | 3799 | 16427 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 8 | 8 | 8 | 4 | 8 | 8 | 8 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| spatial | H4_cavity_untouched_from_outside | yes | Thm 4.9s | Thm 2.1s | GaveUp | Thm 2.2s | Thm 6.9s | Thm* 7.6s |
| spatial | SP002_candle_above_table | yes | Thm 1.5s | Thm 1.7s | Thm* 1.6s | Thm 0.6s | Thm 1.0s | Thm* 4.4s |
| spatial | SP041_painting_on_fridge | yes | Thm 4.2s | Thm 2.5s | GaveUp | Thm 13.6s | Thm 4.8s | Thm* 12.8s |
| spatial | SP043_box_surrounded_by_cloth | yes | Thm 1.8s | Thm 1.7s | Thm* 1.6s | Thm 1.6s | Thm 2.8s | Thm* 7.3s |
| spatial | SP044_shore_meets_water | yes | Thm 1.9s | Thm 2.1s | Thm* 2.2s | Thm 2.2s | Thm 3.5s | Thm* 7.5s |
| spatial | SP058_inside_has_interior_part | yes | Thm 1.8s | Thm 2.2s | Thm* 1.9s | Thm 1.9s | Thm 3.4s | Thm* 6.8s |
| spatial | SP084_air_in_ball | yes | Thm 1.7s | Thm 1.9s | Thm* 1.8s | Thm 1.0s | Thm 2.6s | Thm* 6.2s |
| spatial | SP085_mud_on_boot | yes | Thm 1.7s | Thm 1.7s | Thm* 1.6s | Thm 0.8s | Thm 1.0s | Thm* 4.4s |
| spatial | SP099_milk_in_carton_in_fridge | yes | Thm 3.9s | Thm 18.8s | GaveUp | Thm 40.5s | Thm 10.0s | Thm* 16.8s |
| sumo | CSR020+1 | yes | Thm 1.6s | Thm 1.7s | Thm* 1.6s | Thm 3.1s | Thm 3.0s | Thm* 6.6s |
| sumo | CSR028+1 | yes | Thm 2.0s | Thm 2.1s | Thm* 2.0s | Thm 10.2s | Thm 9.1s | Thm* 9.7s |
| sumo | test_wk_feb29_2024 | yes | Hang | GaveUp | GaveUp | CONTRA | T/O | Inappropriate |
| sumo | WP049_concert_music_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | TQG52 | no | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | ROE02_lex_specialis | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| temporal | test_leap_def_1600 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_50k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_6 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | WP008_parking_february | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP051_election_day_2028 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP013_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| winograd | WSC075_map_very_good | yes | Thm 2.2s | Thm 2.4s | Thm* 2.1s | Thm 1.7s | Thm 2.1s | Thm* 13.9s |
| winograd | WSC121_flute_had_since_child | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 1.7s | Thm* 5.9s |
| winograd | WSC159_opened_eyes | yes | Thm 2.1s | Thm 2.6s | GaveUp | Thm 1.4s | Thm 4.8s | Thm* 8.2s |
| winograd | WSC177_scientists_began | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 19.7s | Thm* 19.1s |
| winograd | WSC242_tommy_legs_dangled | yes | Thm 2.4s | Thm 2.2s | Thm* 2.4s | Thm 1.3s | Thm 4.2s | Thm* 16.6s |
| winograd | WSC267_table_broke | yes | Thm 2.8s | Thm 17.3s | GaveUp | Thm 1.4s | Thm 6.4s | Thm* 16.1s |
| winograd | WSC268_madonna_couldnt_stand | yes | Thm 1.9s | Thm 3.8s | Thm* 1.5s | Thm 1.0s | Thm 12.0s | Thm* 9.5s |
| winograd | WSC271_trainers_boyfriend | yes | Thm 2.1s | Thm 4.4s | Thm* 3.0s | Thm 1.6s | Thm 12.3s | Thm* 11.0s |
