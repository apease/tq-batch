# Comparison of runs 20261228-204324 and 20261229-205843

- **A**: run `20261228-204324`, axiom selection `sigma`: Sigma-rs's SInE selects the axioms; every prover gets that selection.
- **B**: run `20261229-205843`, axiom selection `sigma`: Sigma-rs's SInE selects the axioms; every prover gets that selection.

A ran 171 TQs and B 145; 34 TQs ran in both, and every table below counts only those.  A prover that ran in only one of the runs shows - for the other.

## Summary

| prover | agree in A (sigma) | agree in B (sigma) | both | only A | only B | median time A | median time B |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 21 | 21 | 21 | 0 | 0 | 12.6 s | 10.4 s |
| Vampire (subprocess) | 21 | 21 | 21 | 0 | 0 | 14.7 s | 10.3 s |
| E | 18 | 17 | 17 | 1 | 0 | 12.9 s | 11.6 s |
| SUPr | 20 | 20 | 20 | 0 | 0 | 14.5 s | 9.4 s |
| cvc5 | 16 | 21 | 16 | 0 | 5 | 25.8 s | 5.1 s |
| iProver | 19 | 19 | 19 | 0 | 0 | 9.9 s | 10.7 s |
| Leo-III | 19 | 18 | 18 | 1 | 0 | 28.3 s | 30.2 s |
| THA-Vampire | 34 | 34 | 34 | 0 | 0 | 55.0 s | 47.9 s |

Proved by at least one prover: A 34, B 34 of 34.


## By source

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| chaining | 6 | 6 / 6 | 6 / 6 | 6 / 6 | 6 / 6 | 6 / 6 | 6 / 6 | 6 / 5 | 6 / 6 |
| combined | 11 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 11 / 11 |
| energy | 8 | 8 / 8 | 8 / 8 | 7 / 6 | 8 / 8 | 5 / 8 | 8 / 8 | 5 / 5 | 8 / 8 |
| modal | 7 | 5 / 5 | 5 / 5 | 3 / 3 | 4 / 4 | 3 / 5 | 3 / 3 | 6 / 6 | 7 / 7 |
| spatial | 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| tha | 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |

## By knowledge-base formulas

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1001–10000 | 4 | 4 / 4 | 4 / 4 | 4 / 4 | 4 / 4 | 4 / 4 | 4 / 4 | 4 / 3 | 4 / 4 |
| 10001–20000 | 22 | 9 / 9 | 9 / 9 | 7 / 7 | 8 / 8 | 7 / 9 | 7 / 7 | 10 / 10 | 22 / 22 |
| > 50000 | 8 | 8 / 8 | 8 / 8 | 7 / 6 | 8 / 8 | 5 / 8 | 8 / 8 | 5 / 5 | 8 / 8 |

## By the size of A's problem (axioms after its selection)

Each cell is A / B.

| group | TQs | Vampire (embedded) | Vampire (subprocess) | E | SUPr | cvc5 | iProver | Leo-III | THA-Vampire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 501–1000 | 3 | 3 / 3 | 3 / 3 | 2 / 2 | 2 / 2 | 2 / 3 | 2 / 2 | 3 / 3 | 3 / 3 |
| 1001–2000 | 31 | 18 / 18 | 18 / 18 | 16 / 15 | 18 / 18 | 14 / 18 | 17 / 17 | 16 / 15 | 31 / 31 |

## TQs whose result changed

7 TQs.  `+` = agrees with the expected answer in B but not in A; `-` = in A but not in B.

| source | TQ | changes |
|---|---|---|
| chaining | CH06_sibling_from_shared_parents | Leo-III - |
| energy | Energy003_rat_chewing_that_caused_the_short_is_a_cause | cvc5 + |
| energy | Energy007_damaged_communication_cable_gives_the_communication_warning | E - |
| energy | Energy012_a_running_generator_wired_into_the_output_supplies_it | cvc5 + |
| energy | Energy013_a_running_generator_on_the_output_meets_the_backfeed_criterion | cvc5 + |
| modal | MP03_necessity_of_identity | cvc5 + |
| modal | MP07_chisholm_contrary_to_duty | cvc5 + |
