# Comparison of runs 20261229-205843 and prover-selection

- **A**: run `20261229-205843`, axiom selection `sigma`: Sigma-rs's SInE selects the axioms; every prover gets that selection.
- **B**: run `prover-selection`, axiom selection `prover`: Sigma-rs sends the whole KB (--full-kb, no SInE); Vampire's portfolio (the subprocess backend), E (--auto, which includes --sine=Auto) and Leo-III (its relevance filter) select their own axioms; embedded Vampire (SInE off inside Sigma-rs), SUPr, cvc5 and iProver get the whole KB.

A ran 145 TQs and B 34; 34 TQs ran in both, and every table below counts only those.  A prover that ran in only one of the runs shows - for the other.

## Summary

| prover | agree in A (sigma) | agree in B (prover) | both | only A | only B | median time A | median time B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 17 | 5 | 5 | 12 | 0 | 4.3 s | 45.1 s |
| Vampire (subprocess) | 16 | 16 | 13 | 3 | 3 | 4.8 s | 10.2 s |
| E | 13 | 5 | 5 | 8 | 0 | 2.4 s | 11.5 s |
| SUPr | 12 | 12 | 8 | 4 | 4 | 2.9 s | 7.0 s |
| cvc5 | 20 | 9 | 9 | 11 | 0 | 1.3 s | 17.3 s |
| iProver | 11 | 3 | 3 | 8 | 0 | 0.1 s | 0.2 s |
| Leo-III | 19 | 11 | 11 | 8 | 0 | 19.2 s | 8.8 s |
| THA-Vampire | 26 | 17 | 17 | 9 | 0 | 5.4 s | 15.3 s |

Proved by at least one prover: A 27, B 23 of 34.


## By source

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| chaining | 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 0 | 1 / 1 | 1 / 1 | 1 / 1 |
| combined | 4 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 4 / 2 |
| energy | 2 | 2 / 0 | 2 / 1 | 2 / 0 | 2 / 0 | 2 / 0 | 2 / 0 | 1 / 1 | 2 / 0 |
| modal | 5 | 2 / 1 | 1 / 4 | 1 / 1 | 3 / 2 | 5 / 1 | 1 / 1 | 5 / 4 | 5 / 5 |
| sine-merge | 2 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| sine-milo | 3 | 1 / 0 | 1 / 1 | 0 / 0 | 1 / 1 | 1 / 0 | 1 / 0 | 1 / 0 | 1 / 1 |
| sine-all | 2 | 1 / 0 | 1 / 0 | 1 / 0 | 0 / 0 | 1 / 0 | 1 / 0 | 1 / 0 | 1 / 0 |
| spatial | 3 | 3 / 0 | 3 / 3 | 3 / 2 | 3 / 3 | 3 / 3 | 3 / 0 | 3 / 3 | 3 / 3 |
| sumo | 4 | 2 / 1 | 2 / 2 | 0 / 0 | 1 / 1 | 2 / 0 | 0 / 0 | 2 / 1 | 3 / 1 |
| temporal | 3 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 1 / 0 |
| tha | 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| winograd | 4 | 4 / 1 | 4 / 3 | 4 / 0 | 0 / 2 | 4 / 4 | 1 / 0 | 4 / 0 | 4 / 3 |

## By knowledge-base formulas

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1–1000 | 1 | 1 / 1 | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 1001–10000 | 3 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 2 | 1 / 0 | 1 / 1 | 1 / 1 | 1 / 1 |
| 10001–20000 | 21 | 8 / 2 | 7 / 10 | 5 / 4 | 8 / 7 | 11 / 5 | 6 / 2 | 11 / 9 | 17 / 13 |
| 20001–50000 | 5 | 4 / 1 | 4 / 3 | 4 / 0 | 1 / 3 | 5 / 4 | 1 / 0 | 5 / 0 | 5 / 3 |
| > 50000 | 4 | 3 / 0 | 3 / 1 | 3 / 0 | 2 / 0 | 3 / 0 | 3 / 0 | 2 / 1 | 3 / 0 |

## Merge only, Merge + MILO, all ontologies

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| merge | 2 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| milo | 3 | 1 / 0 | 1 / 1 | 0 / 0 | 1 / 1 | 1 / 0 | 1 / 0 | 1 / 0 | 1 / 1 |
| all | 2 | 1 / 0 | 1 / 0 | 1 / 0 | 0 / 0 | 1 / 0 | 1 / 0 | 1 / 0 | 1 / 0 |

## By the size of A's problem (axioms after its selection)

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1–250 | 1 | 1 / 1 | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 501–1000 | 5 | 3 / 1 | 3 / 3 | 3 / 2 | 3 / 3 | 4 / 3 | 3 / 0 | 4 / 2 | 5 / 3 |
| 1001–2000 | 28 | 13 / 3 | 12 / 12 | 10 / 3 | 9 / 9 | 16 / 6 | 8 / 3 | 15 / 9 | 21 / 14 |

## TQs whose result changed

24 TQs.  `+` = agrees with the expected answer in B but not in A; `-` = in A but not in B.

| source | TQ | changes |
|---|---|---|
| chaining | CH02_great_grandfather_ancestor | cvc5 - |
| combined | CM08_known_watches_and_part_5w1c2p1s | THA-Vampire - |
| combined | CM12_known_watches_and_part_4w2c2p1s | THA-Vampire - |
| energy | Energy013_a_running_generator_on_the_output_meets_the_backfeed_criterion | Vampire (embedded) -, Vampire (subprocess) -, E -, SUPr -, cvc5 -, iProver -, THA-Vampire - |
| energy | Energy022_a_stacked_inverter_with_a_damaged_cable_meets_the_stacking_c | Vampire (embedded) -, E -, SUPr -, cvc5 -, iProver -, THA-Vampire - |
| modal | M01_necessity_implies_truth | Vampire (subprocess) +, cvc5 - |
| modal | M05_knowledge_distributes_over_and | Vampire (embedded) -, Vampire (subprocess) +, cvc5 - |
| modal | M13_likely_not_unlikely | Vampire (subprocess) +, SUPr -, cvc5 - |
| modal | MP07_chisholm_contrary_to_duty | cvc5 -, Leo-III - |
| sine-merge | winograd__WSC259_trees_like_poles | SUPr + |
| sine-milo | winograd__WSC200_doorway_too_narrow | Vampire (embedded) -, SUPr -, cvc5 -, iProver -, Leo-III - |
| sine-milo | winograd__WSC259_trees_like_poles | SUPr + |
| sine-all | winograd__WSC259_trees_like_poles | Vampire (embedded) -, Vampire (subprocess) -, E -, cvc5 -, iProver -, Leo-III -, THA-Vampire - |
| spatial | SP001_book_on_table | Vampire (embedded) -, iProver - |
| spatial | SP007_plane_above_cloud | Vampire (embedded) -, E -, iProver - |
| spatial | SP073_coin_inside_piggy_bank | Vampire (embedded) -, iProver - |
| sumo | KC050 | Vampire (embedded) -, cvc5 - |
| sumo | MDC529 | cvc5 -, Leo-III -, THA-Vampire - |
| sumo | WP082_assisted | THA-Vampire - |
| temporal | test_back_M6_N5 | THA-Vampire - |
| winograd | WSC132_susan_was_out | E -, iProver -, Leo-III - |
| winograd | WSC134_susan_invited_jane_in | Vampire (embedded) -, E -, SUPr +, Leo-III - |
| winograd | WSC166_turned_off_tv | Vampire (embedded) -, Vampire (subprocess) -, E -, Leo-III - |
| winograd | WSC270_madonnas_boyfriend | Vampire (embedded) -, E -, SUPr +, Leo-III -, THA-Vampire - |
