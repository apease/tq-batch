# TQ batch report 20261219-232052

Started 2026-12-19 23:20, finished 2026-12-20 05:56; budget 6h37m, used 6h35m.  753 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: the time budget was spent (6h35m used).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 753 | 557 | 555 | 0 | 197 | 0 | 0 | 1 |
| E | 753 | 545 | 543 | 0 | 210 | 0 | 0 | 0 |
| SUPr | 753 | 221 | 219 | 219 | 534 | 0 | 0 | 0 |
| cvc5 | 753 | 587 | 585 | 0 | 168 | 0 | 0 | 0 |
| iProver | 753 | 536 | 534 | 0 | 219 | 0 | 0 | 0 |
| Leo-III | 753 | 545 | 543 | 540 | 210 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| spatial | 111 | 106 | 105 | 92 | 105 | 106 | 105 |
| temporal | 205 | 16 | 8 | 24 | 48 | 8 | 8 |
| winograd | 227 | 226 | 224 | 84 | 226 | 218 | 225 |
| winogrande | 210 | 209 | 208 | 21 | 208 | 204 | 207 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

160 TQs were proved by no prover, and 5 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 41 | 41 | 33 | 37 | 41 | 33 | 33 |
| proof steps | 11–25 | 437 | 437 | 437 | 162 | 437 | 437 | 437 |
| proof steps | 26–50 | 75 | 74 | 72 | 8 | 72 | 64 | 70 |
| proof steps | 51–100 | 3 | 3 | 1 | 0 | 3 | 0 | 3 |
| proof steps | unknown (cvc5 core only) | 32 | 0 | 0 | 7 | 32 | 0 | 0 |
| symbols | 1–5 | 53 | 50 | 48 | 44 | 53 | 48 | 48 |
| symbols | 6–10 | 365 | 363 | 357 | 140 | 365 | 357 | 357 |
| symbols | 11–20 | 168 | 141 | 137 | 30 | 165 | 129 | 137 |
| symbols | 21–40 | 2 | 1 | 1 | 0 | 2 | 0 | 1 |
| higher-order relations | no | 588 | 555 | 543 | 214 | 585 | 534 | 543 |
| numbers | yes | 45 | 13 | 5 | 18 | 45 | 5 | 5 |
| numbers | no | 543 | 542 | 538 | 196 | 540 | 529 | 538 |
| arithmetic | yes | 26 | 1 | 0 | 2 | 26 | 0 | 0 |
| arithmetic | no | 562 | 554 | 543 | 212 | 559 | 534 | 543 |
| all axioms Horn | yes | 210 | 178 | 168 | 167 | 209 | 169 | 169 |
| all axioms Horn | no | 378 | 377 | 375 | 47 | 376 | 365 | 374 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 555 | 33 | 8 | 0 | 15 | 1 | 183 |
| E | 543 | 23 | 8 | 0 | 5 | 0 | 167 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 585 | - | 8 | 0 | 47 | 28 | 236 |
| iProver | 534 | 20 | 8 | 0 | 7 | 4 | 166 |
| Leo-III | 3 | 8 | 1 | 0 | 2 | 0 | 3 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10001–20000 | 677 | 482 | 470 | 207 | 511 | 461 | 470 |
| 20001–50000 | 76 | 75 | 75 | 14 | 76 | 75 | 75 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2001–5000 | 732 | 537 | 525 | 221 | 566 | 516 | 525 |
| 5001–10000 | 21 | 20 | 20 | 0 | 21 | 20 | 20 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Merge + MILO | 15910 | 3753 | 57 | 55 | 55 | 48 | 54 | 55 | 55 |
| Merge + MILO + background.kif | 15932 | 3753 | 14 | 14 | 14 | 13 | 14 | 14 | 14 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 6 | 6 | 5 | 4 | 6 | 6 | 5 |
| Merge + MILO + Objects.kif | 16153 | 3790 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 126 | 9 | 8 | 7 | 28 | 8 | 8 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 74 | 7 | 0 | 16 | 20 | 0 | 0 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 16448 | 3797 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 17409 | 4137 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 17473 | 4172 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 17495 | 4172 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif | 18900 | 4499 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 278 | 277 | 275 | 64 | 275 | 267 | 274 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 19112 | 4244 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 19143 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + MilitaryPersons.kif + winograd_terms.kif + background.kif | 19148 | 4291 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 19165 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 19199 | 4263 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 3 | 3 | 3 | 1 | 3 | 3 | 3 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 19574 | 4353 | 12 | 12 | 11 | 2 | 12 | 9 | 12 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 19587 | 4381 | 8 | 8 | 8 | 2 | 8 | 8 | 8 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 39 | 39 | 39 | 13 | 39 | 39 | 39 |
| Merge + MILO + Dining.kif + winograd_terms.kif + background.kif | 19893 | 4513 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 14 | 14 | 14 | 7 | 14 | 14 | 14 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 20276 | 4598 | 17 | 17 | 17 | 2 | 17 | 17 | 17 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 20352 | 4528 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 20398 | 4904 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 15 | 15 | 15 | 4 | 15 | 15 | 15 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 20626 | 4576 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + QoSontology.kif + 2 more | 20842 | 4661 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + HouseholdAppliances.kif + 2 more | 20894 | 4722 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 21082 | 4560 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 21123 | 4838 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + FinancialOntology.kif + Dining.kif + 2 more | 21146 | 4850 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 21279 | 4884 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 21420 | 5232 | 8 | 8 | 7 | 0 | 8 | 8 | 7 |
| Merge + MILO + QoSontology.kif + Economy.kif + 2 more | 22267 | 5472 | 6 | 6 | 6 | 0 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 22740 | 5562 | 6 | 6 | 6 | 0 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + Transportation.kif + 3 more | 24216 | 5968 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Merge + MILO | 3753 | 15910 | 57 | 55 | 55 | 48 | 54 | 55 | 55 |
| Merge + MILO + background.kif | 3753 | 15932 | 14 | 14 | 14 | 13 | 14 | 14 | 14 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 6 | 6 | 5 | 4 | 6 | 6 | 5 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 126 | 9 | 8 | 7 | 28 | 8 | 8 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 74 | 7 | 0 | 16 | 20 | 0 | 0 |
| Merge + MILO + Objects.kif | 3790 | 16153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + TransportDetail.kif + temporal-structural.kif + 4 more | 3797 | 16448 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| Merge + MILO + Food.kif | 4135 | 17230 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 4137 | 17409 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 4172 | 17473 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 4172 | 17495 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 278 | 277 | 275 | 64 | 275 | 267 | 274 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 4244 | 19112 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 4263 | 19199 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + MilitaryPersons.kif + winograd_terms.kif + background.kif | 4291 | 19148 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 4353 | 19574 | 12 | 12 | 11 | 2 | 12 | 9 | 12 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 4381 | 19587 | 8 | 8 | 8 | 2 | 8 | 8 | 8 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 3 | 3 | 3 | 1 | 3 | 3 | 3 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 14 | 14 | 14 | 7 | 14 | 14 | 14 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 39 | 39 | 39 | 13 | 39 | 39 | 39 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif | 4499 | 18900 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Dining.kif + winograd_terms.kif + background.kif | 4513 | 19893 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 4528 | 20352 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 4534 | 19143 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 4534 | 19165 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 4560 | 21082 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 4576 | 20626 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 4598 | 20276 | 17 | 17 | 17 | 2 | 17 | 17 | 17 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 15 | 15 | 15 | 4 | 15 | 15 | 15 |
| Merge + MILO + emotion.kif + QoSontology.kif + 2 more | 4661 | 20842 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + HouseholdAppliances.kif + 2 more | 4722 | 20894 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 4838 | 21123 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + FinancialOntology.kif + Dining.kif + 2 more | 4850 | 21146 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 4884 | 21279 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 4904 | 20398 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 5232 | 21420 | 8 | 8 | 7 | 0 | 8 | 8 | 7 |
| Merge + MILO + QoSontology.kif + Economy.kif + 2 more | 5472 | 22267 | 6 | 6 | 6 | 0 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 5562 | 22740 | 6 | 6 | 6 | 0 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + Transportation.kif + 3 more | 5968 | 24216 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |

## TQs whose own assertions contradict the knowledge base

A prover found the TQ's assertions inconsistent with the KB without using the conjecture.  This does not halt the run: it is intended in tests of inconsistency detection (e.g. TQG2), but otherwise means the test, or the KB axioms it meets, need a look.  The TQ assertions each proof used:

- `winogrande/WG035_aaron_made_peanut_chicken` (Vampire (embedded)): `(instance Peanut1 Groundnut)`; `(instance Dish1 CookedDish)`; `(part Peanut1 Dish1)`

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| spatial | H1_scene_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | H2_two_openings_perforation | yes | Thm 1.5s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 12.4s | Thm* 5.4s |
| spatial | H3_perforation_not_cavity | yes | Thm 1.6s | Thm 1.5s | Thm* 1.6s | Thm 0.8s | Thm 1.0s | Thm* 3.8s |
| spatial | H4_cavity_untouched_from_outside | yes | Thm 4.1s | Thm 1.8s | GaveUp | Thm 1.5s | Thm 7.8s | Thm* 6.2s |
| spatial | H5_hollow_one_opening | yes | Thm 1.5s | Thm 1.8s | Thm* 1.5s | Thm 2.0s | Thm 2.4s | Thm* 5.0s |
| spatial | H6_cavity_has_no_opening | yes | Thm 1.4s | Thm 1.7s | Thm* 1.4s | Thm 0.9s | Thm 2.2s | Thm* 4.9s |
| spatial | L1_water_below_air | yes | Thm 12.0s | Thm 10.4s | GaveUp | Thm 13.2s | Thm 5.3s | Thm* 16.4s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 1.7s | Thm 9.6s | Thm* 1.5s | Thm 2.2s | Thm 3.7s | Thm* 14.0s |
| spatial | L4_liquid_not_above_open_mouth | yes | Thm 1.8s | T/O | GaveUp | Thm 2.7s | Thm 15.9s | T/O |
| spatial | L5_layers_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP001_book_on_table | yes | Thm 1.3s | Thm 1.4s | Thm* 1.4s | Thm 0.5s | Thm 0.9s | Thm* 4.0s |
| spatial | SP002_candle_above_table | yes | Thm 1.1s | Thm 1.4s | Thm* 1.3s | Thm 0.5s | Thm 0.9s | Thm* 3.2s |
| spatial | SP003_three_shelves | yes | Thm 1.7s | Thm 1.9s | Thm* 1.7s | Thm 1.6s | Thm 2.4s | Thm* 13.2s |
| spatial | SP004_dog_under_table | yes | Thm 1.7s | Thm 1.7s | Thm* 1.6s | Thm 0.6s | Thm 1.2s | Thm* 5.1s |
| spatial | SP005_stacked_books | yes | Thm 2.0s | Thm 1.9s | Thm* 1.6s | Thm 1.7s | Thm 2.7s | Thm* 9.8s |
| spatial | SP006_mug_on_coaster | yes | Thm 1.4s | Thm 1.6s | Thm* 1.7s | Thm 1.7s | Thm 2.2s | Thm* 7.7s |
| spatial | SP007_plane_above_cloud | yes | Thm 1.6s | Thm 2.0s | Thm* 1.8s | Thm 1.8s | Thm 2.6s | Thm* 6.1s |
| spatial | SP008_bunk_bed | yes | Thm 1.7s | Thm 2.1s | GaveUp | Thm 12.3s | Thm 3.3s | Thm* 7.0s |
| spatial | SP009_mattress_on_frame | yes | Thm 1.9s | Thm 5.2s | Thm* 1.6s | Thm 2.7s | Thm 2.5s | Thm* 12.5s |
| spatial | SP010_falling_apple | yes | Thm 2.8s | Thm 2.4s | Thm* 2.3s | Thm 2.3s | Thm 3.7s | Thm* 8.0s |
| spatial | SP011_vase_on_shelf_above_desk | yes | Thm 1.8s | Thm 1.8s | Thm* 1.7s | Thm 1.0s | Thm 2.3s | Thm* 12.6s |
| spatial | SP012_fly_above_cake_on_plate | yes | Thm 2.0s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 2.5s | Thm* 12.8s |
| spatial | SP013_shower_above_floor | yes | Thm 1.9s | Thm 2.1s | Thm* 2.2s | Thm 1.5s | Thm 2.1s | Thm* 6.3s |
| spatial | SP014_hammock_above_ground | yes | Thm 1.4s | Thm 1.5s | Thm* 1.2s | Thm 0.5s | Thm 0.7s | Thm* 3.4s |
| spatial | SP015_attic_above_basement | yes | Thm 2.8s | Thm 1.8s | Thm* 1.6s | Thm 1.5s | Thm 2.6s | Thm* 13.4s |
| spatial | SP016_fork_left_of_plate | yes | Thm 1.6s | Thm 1.7s | Thm* 1.5s | Thm 0.7s | Thm 1.8s | Thm* 5.2s |
| spatial | SP017_knife_right_of_plate | yes | Thm 1.5s | Thm 1.6s | Thm* 1.7s | Thm 1.3s | Thm 2.5s | Thm* 5.8s |
| spatial | SP018_books_in_a_row | yes | Thm 2.3s | Thm 2.3s | Thm* 2.1s | Thm 2.1s | Thm 3.1s | Thm* 7.6s |
| spatial | SP019_plate_between_fork_and_knife | yes | Thm 2.1s | Thm 2.3s | Thm* 2.0s | Thm 1.1s | Thm 3.1s | Thm* 6.0s |
| spatial | SP020_between_is_symmetric | yes | Thm 1.7s | Thm 1.5s | Thm* 1.7s | Thm 0.6s | Thm 1.0s | Thm* 3.9s |
| spatial | SP021_left_is_antisymmetric | yes | Thm 1.3s | Thm 1.6s | Thm* 1.5s | Thm 0.8s | Thm 1.1s | Thm* 4.4s |
| spatial | SP022_not_both_left_and_right | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.6s | Thm 0.9s | Thm* 4.0s |
| spatial | SP023_right_of_and_left_of | yes | Thm 1.4s | Thm 1.5s | Thm* 1.5s | Thm 0.9s | Thm 1.1s | Thm* 12.0s |
| spatial | SP024_middle_floor_between | yes | Thm 2.0s | Thm 2.2s | Thm* 1.8s | Thm 1.4s | Thm 2.5s | Thm* 5.9s |
| spatial | SP025_cars_in_a_queue | yes | Thm 2.1s | Thm 1.8s | Thm* 1.8s | Thm 0.9s | Thm 2.6s | Thm* 11.5s |
| spatial | SP026_north_and_south | yes | Thm 1.3s | Thm 1.4s | Thm* 1.2s | Thm 0.5s | Thm 1.0s | Thm* 3.7s |
| spatial | SP027_east_and_west | yes | Thm 1.6s | Thm 2.0s | Thm* 1.8s | Thm 1.4s | Thm 2.6s | Thm* 5.8s |
| spatial | SP028_three_towns_north | yes | Thm 1.7s | Thm 1.8s | Thm* 1.4s | Thm 1.4s | Thm 2.1s | Thm* 12.5s |
| spatial | SP029_north_is_transitive | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 1.2s | Thm 1.6s | Thm* 6.0s |
| spatial | SP030_south_to_north | yes | Thm 1.9s | Thm 2.0s | Thm* 1.9s | Thm 1.2s | Thm 2.4s | Thm* 6.4s |
| spatial | SP031_west_chain | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP032_pole_vertical_not_horizontal | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP033_near_houses_not_touching | yes | Thm 1.2s | Thm 1.4s | Thm* 1.3s | Thm 0.4s | Thm 0.9s | Thm* 3.4s |
| spatial | SP034_blanket_covers_bed | yes | Thm 2.1s | Thm 2.1s | Thm* 2.0s | Thm 1.6s | Thm 3.0s | Thm* 7.0s |
| spatial | SP035_adjacent_not_touching_is_near | yes | Thm 1.6s | Thm 1.8s | Thm* 1.7s | Thm 0.6s | Thm 1.6s | Thm* 4.4s |
| spatial | SP036_painting_meets_door | yes | Thm 1.4s | Thm 1.6s | Thm* 1.4s | Thm 1.3s | Thm 2.1s | Thm* 5.0s |
| spatial | SP037_connected_not_overlapping_meets | yes | Thm 1.7s | Thm 1.9s | Thm* 1.7s | Thm 0.9s | Thm 1.9s | Thm* 4.7s |
| spatial | SP038_meeting_is_not_overlapping | yes | Thm 1.8s | Thm 1.8s | Thm* 1.9s | Thm 1.7s | Thm 2.7s | Thm* 5.9s |
| spatial | SP039_shared_wall_overlap | yes | Thm 1.4s | Thm 1.6s | Thm* 1.3s | Thm 0.9s | Thm 1.0s | Thm* 3.9s |
| spatial | SP040_bridge_connects_banks | yes | Thm 2.3s | Thm 6.6s | Thm* 1.8s | Thm 12.3s | Thm 6.3s | Thm* 8.9s |
| spatial | SP041_painting_on_fridge | yes | Thm 3.3s | Thm 2.0s | GaveUp | Thm 12.6s | Thm 3.7s | Thm* 10.1s |
| spatial | SP042_garden_beside_house | yes | Thm 1.5s | Thm 1.5s | Thm* 1.5s | Thm 0.6s | Thm 1.0s | Thm* 4.2s |
| spatial | SP043_box_surrounded_by_cloth | yes | Thm 1.7s | Thm 1.6s | Thm* 1.4s | Thm 1.7s | Thm 2.9s | Thm* 6.6s |
| spatial | SP044_shore_meets_water | yes | Thm 1.7s | Thm 2.0s | Thm* 1.7s | Thm 1.6s | Thm 2.8s | Thm* 6.0s |
| spatial | SP045_island_neighbor_not_land | yes | Thm 2.0s | Thm 2.0s | Thm* 1.8s | Thm 2.0s | Thm 5.0s | Thm* 6.7s |
| spatial | SP046_ball_in_box | yes | Thm 2.4s | Thm 4.8s | GaveUp | Thm 14.0s | Thm 5.4s | Thm* 13.3s |
| spatial | SP047_apple_in_bag_in_box | yes | Thm 3.3s | Thm 18.1s | GaveUp | Thm 28.1s | Thm 11.1s | Thm* 17.5s |
| spatial | SP048_box_has_a_hole | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.9s | Thm 2.3s | Thm* 5.3s |
| spatial | SP049_bird_in_cave | yes | Thm 2.4s | Thm 2.6s | Thm* 2.3s | Thm 1.3s | Thm 3.3s | Thm* 7.7s |
| spatial | SP050_wheel_of_toy_in_box | yes | Thm 3.9s | Thm 4.1s | GaveUp | Thm 14.1s | Thm 13.2s | Thm* 11.2s |
| spatial | SP051_backpack_bigger_than_book | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP052_truck_box_pencil_size | yes | Thm 1.9s | Thm 2.2s | Thm* 1.6s | Thm 2.0s | Thm 1.5s | Thm* 7.6s |
| spatial | SP053_one_car_per_bay | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 1.8s | Thm 2.8s | Thm* 7.6s |
| spatial | SP054_key_in_coat_pocket | yes | Thm 2.4s | Thm 5.3s | GaveUp | Thm 12.9s | Thm 4.2s | Thm* 9.9s |
| spatial | SP055_cow_outside_paddock | yes | Thm 1.3s | Thm 1.5s | Thm* 1.3s | Thm 1.0s | Thm 2.1s | Thm* 5.2s |
| spatial | SP056_fish_inside_lake | yes | Thm 1.9s | Thm 2.1s | Thm* 1.9s | Thm 1.2s | Thm 2.6s | Thm* 6.0s |
| spatial | SP057_nested_regions_inside | yes | Thm 2.0s | Thm 2.2s | Thm* 1.8s | Thm 0.9s | Thm 1.4s | Thm* 7.1s |
| spatial | SP058_inside_has_interior_part | yes | Thm 1.5s | Thm 1.7s | Thm* 1.6s | Thm 1.4s | Thm 2.7s | Thm* 5.6s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 1.6s | Thm 1.6s | Thm* 1.6s | Thm 1.5s | Thm 2.5s | Thm* 5.4s |
| spatial | SP060_hole_does_not_overlap_host | yes | Thm 1.4s | Thm 1.2s | Thm* 13.9s | Thm 0.5s | Thm 0.9s | Thm* 3.3s |
| spatial | SP061_hole_connected_to_host | yes | Thm 1.8s | Thm 1.8s | Thm* 1.8s | Thm 1.7s | Thm 2.6s | Thm* 5.7s |
| spatial | SP062_hole_in_principal_host | yes | Thm 1.9s | Thm 2.1s | Thm* 1.7s | Thm 1.0s | Thm 2.1s | Thm* 5.6s |
| spatial | SP063_handle_part_of_host | yes | Thm 2.0s | Thm 2.2s | Thm* 2.0s | Thm 1.5s | Thm 2.6s | Thm* 5.8s |
| spatial | SP064_holes_in_cheese | yes | Thm 1.4s | Thm 1.4s | Thm* 1.5s | Thm 0.4s | Thm 0.2s | Thm* 3.5s |
| spatial | SP065_cork_tip_fills_neck | yes | Thm 1.5s | Thm 1.6s | Thm* 1.3s | Thm 0.7s | Thm 2.1s | Thm* 5.8s |
| spatial | SP066_plug_fills_drain | yes | Thm 2.2s | Thm 2.1s | Thm* 1.9s | Thm 1.3s | Thm 2.8s | Thm* 7.1s |
| spatial | SP067_soup_in_bowl | yes | Thm 2.4s | Thm 2.1s | Thm* 2.0s | Thm 1.2s | Thm 3.6s | Thm* 7.6s |
| spatial | SP068_nail_completely_fills_hole | yes | Thm 1.8s | Thm 1.5s | Thm* 1.6s | Thm 0.7s | Thm 2.4s | Thm* 4.8s |
| spatial | SP069_filler_touch_reaches_hole | yes | Thm 1.8s | Thm 1.7s | Thm* 1.4s | Thm 0.7s | Thm 2.1s | Thm* 4.7s |
| spatial | SP070_lake_water_fills_basin | yes | Thm 2.0s | Thm 2.0s | Thm* 2.0s | Thm 15.8s | Thm 4.0s | Thm* 6.5s |
| spatial | SP071_crater_has_host | yes | Thm 1.6s | Thm 1.9s | Thm* 1.8s | Thm 1.5s | Thm 2.7s | Thm* 6.1s |
| spatial | SP072_nail_penetrates_board | yes | Thm 1.4s | Thm 1.7s | Thm* 1.4s | Thm 0.7s | Thm 1.5s | Thm* 4.4s |
| spatial | SP073_coin_inside_piggy_bank | yes | Thm 1.3s | Thm 1.5s | Thm* 1.5s | Thm 0.5s | Thm 0.9s | Thm* 3.6s |
| spatial | SP074_key_in_keyhole | yes | Thm 1.8s | Thm 1.8s | Thm* 1.4s | Thm 0.5s | Thm 2.3s | Thm* 6.3s |
| spatial | SP075_tunnel_holes_overlap | yes | Thm 1.6s | Thm 1.7s | Thm* 1.6s | Thm 1.8s | Thm 2.6s | Thm* 13.2s |
| spatial | SP076_water_in_glass | yes | Thm 2.3s | Thm 2.0s | Thm* 1.8s | Thm 1.9s | Thm 3.7s | Thm* 7.7s |
| spatial | SP077_sand_is_not_corpuscular | yes | Thm 2.1s | Thm 2.0s | Thm* 1.5s | Thm 12.3s | Thm 9.5s | Thm* 10.4s |
| spatial | SP078_coffee_in_cup_on_saucer | yes | Thm 4.5s | Thm 10.7s | GaveUp | Thm 14.8s | Thm 5.3s | Thm* 15.5s |
| spatial | SP079_sand_bucket_size | yes | Thm 1.4s | Thm 1.6s | Thm* 1.3s | Thm 1.0s | Thm 0.9s | Thm* 5.0s |
| spatial | SP080_honey_jar | yes | Thm 1.9s | Thm 1.8s | Thm* 1.4s | Thm 0.8s | Thm 2.9s | Thm* 6.9s |
| spatial | SP081_milk_partly_fills_glass | yes | Thm 1.6s | Thm 1.9s | Thm* 1.6s | Thm 0.8s | Thm 2.3s | Thm* 5.0s |
| spatial | SP082_oil_on_water | yes | Thm 1.9s | Thm 2.0s | Thm* 1.9s | Thm 14.4s | Thm 2.8s | Thm* 11.2s |
| spatial | SP083_smoke_above_candle | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 2.1s | Thm 3.2s | Thm* 7.5s |
| spatial | SP084_air_in_ball | yes | Thm 1.4s | Thm 1.6s | Thm* 1.3s | Thm 0.8s | Thm 2.0s | Thm* 5.8s |
| spatial | SP085_mud_on_boot | yes | Thm 2.0s | Thm 1.9s | Thm* 1.7s | Thm 0.7s | Thm 1.3s | Thm* 4.6s |
| spatial | SP086_label_below_lid | yes | Thm 1.7s | Thm 3.7s | Thm* 1.6s | Thm 0.8s | Thm 2.5s | Thm* 10.2s |
| spatial | SP087_cap_above_bottle_bottom | yes | Thm 1.8s | Thm 5.2s | Thm* 1.7s | Thm 0.8s | Thm 2.7s | Thm* 10.5s |
| spatial | SP088_paint_part_of_surface | yes | Thm 1.6s | Thm 1.9s | Thm* 1.7s | Thm 0.7s | Thm 1.5s | Thm* 6.1s |
| spatial | SP089_shell_not_interior | yes | Thm 1.5s | Thm 1.5s | Thm* 1.5s | Thm 1.3s | Thm 1.6s | Thm* 4.8s |
| spatial | SP090_seed_and_wax | yes | Thm 2.1s | Thm 2.0s | Thm* 1.8s | Thm 1.8s | Thm 3.5s | Thm* 7.0s |
| spatial | SP091_book_meets_tabletop | yes | Thm 1.7s | Thm 1.8s | Thm* 1.8s | Thm 0.7s | Thm 1.7s | Thm* 4.4s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 3.3s | Thm 2.3s | Thm* 1.9s | T/O | Thm 20.0s | Thm* 15.7s |
| spatial | SP093_lid_has_container | yes | Thm 1.1s | Thm 1.5s | Thm* 1.3s | Thm 1.2s | Thm 1.4s | Thm* 4.1s |
| spatial | SP094_elephant_horse_dog | yes | Thm 1.7s | Thm 1.6s | Thm* 1.6s | Thm 0.8s | Thm 1.7s | Thm* 6.2s |
| spatial | SP095_mouse_smaller_than_cat | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP096_size_is_asymmetric | yes | Thm 2.0s | Thm 2.6s | Thm* 2.5s | Thm 2.5s | Thm 2.3s | Thm* 7.6s |
| spatial | SP097_box_ball_marble | yes | Thm 2.1s | Thm 2.0s | Thm* 2.0s | Thm 3.1s | Thm 3.1s | Thm* 7.4s |
| spatial | SP098_desk_scene | yes | Thm 1.7s | Thm 1.9s | Thm* 1.7s | Thm 2.0s | Thm 2.0s | Thm* 5.5s |
| spatial | SP099_milk_in_carton_in_fridge | yes | Thm 3.3s | Thm 17.7s | GaveUp | Thm 39.4s | Thm 9.9s | Thm* 16.5s |
| spatial | SP100_tray_carries_glass | yes | Thm 1.4s | Thm 1.7s | GaveUp | Thm 0.6s | Thm 2.0s | Thm* 8.8s |
| temporal | test_1776 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_4th_friday | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_accel_back_century | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_century_r | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_leap_skip | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_quad_r | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_april_minus_10 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_aug_sept_boundary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M2_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M4_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M8_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M9_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_leap | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_cent_100_fwd | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_cent_100_plus_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_date_wk_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_date_wk_fwd | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_sch_4th_fri_feb_end | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_comb_sch_5th_aug | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_decade_back_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_fwd_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_fwd_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_mix_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_mix_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_first_monday | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_fwd_M10_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_large_add | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_large_time | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_leap_def_1600 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_2100 | yes | Thm 1.1s | Thm 1.1s | Thm* 1.1s | Thm 0.2s | Thm 0.1s | Thm* 2.7s |
| temporal | test_leap_def_2400 | yes | Thm 1.2s | Thm 1.2s | Thm* 1.2s | Thm 0.2s | Thm 0.2s | Thm* 3.9s |
| temporal | test_leap_def_3996 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_fwd_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_no | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_wk | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mar_back_leap | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_min_roll | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_mix_m_long_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_m_short_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_1 | yes | T/O | T/O | Thm* 1.6s | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_month_roll | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_norm_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_norm_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_fwd_norm_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_100k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_50k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_fwd_10k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_fwd_1k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sch_1st_sun_may | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_2nd_fri_dec | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_3rd_wed_oct | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_4th_sat_nov | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_fri_mar | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_mon_mar_2 | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_sat_mar | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_leap_1st_thu | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_leap_5th_thu_end | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_simple_sub | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sub_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_10 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_8 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_9 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_trap_calc_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_trap_calc_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2024_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2026_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2028_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2030_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_aug15_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_dec31_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_feb29_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_mar1_2024 | yes | Thm 1.3s | Thm 1.4s | Thm* 1.3s | Thm 0.2s | Thm 0.2s | Thm* 4.0s |
| temporal | test_wk_oct31_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_year_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_zero | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q5_feb1900_is_28 | yes | Thm 1.1s | Thm 1.2s | GaveUp | Thm 0.2s | Thm 0.2s | Thm 2.6s |
| temporal | q6_feb2000_is_29 | yes | Thm 1.1s | Thm 1.1s | GaveUp | Thm 0.2s | Thm 0.1s | Thm 2.9s |
| temporal | q10_last_weekday_always_valid | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 13.5s | Thm 0.5s | Thm* 6.2s |
| temporal | q11_date_result_unique | yes | Thm 1.3s | Thm 1.3s | Thm* 1.1s | Thm 0.2s | Thm 0.2s | Thm 2.6s |
| temporal | q7_no_fifth_friday_feb2025 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q9_nth_weekday_always_valid | yes | Thm 1.5s | Thm 1.4s | GaveUp | Thm 13.2s | Thm 0.5s | Thm* 6.6s |
| temporal | WP002_walk_start | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP005_train_arrival | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP012_mothers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP013_store_weekly_hours | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP015_hundred_days_weekday | yes | Hang | GaveUp | GaveUp | Thm 11.0s | T/O | Inappropriate |
| temporal | WP016_christmas_2027_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP017_july4_to_christmas | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP022_dst_start_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP024_library_late | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP026_february_2100 | yes | Thm 1.5s | GaveUp | Thm* 1.4s | Thm 0.2s | Unknown | Inappropriate |
| temporal | WP027_fifteen_workdays | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP031_halloween_2027_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP032_flight_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP037_marathon_finish | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP045_bus_wait | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP046_shift_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP049_concert_music_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP051_election_day_2028 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP052_free_trial_charge | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP053_fiscal_quarter | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP054_slow_clock | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP056_swim_together | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP060_pizza_deadline | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP061_blinks_per_day | yes | Hang | GaveUp | Thm* 1.6s | GaveUp | T/O | Error |
| temporal | WP066_halfway_time | yes | Hang | GaveUp | CSat | GaveUp | T/O | Error |
| temporal | WP073_mondays_in_2027 | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP075_black_friday_sale | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP077_turkey_start | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP078_dst_spring_sleep | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP084_next_monday_christmas | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP085_next_sunday_new_year | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP086_same_calendar_as_2026 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP094_days_to_valentines | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP095_leap_day_2028_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP097_tea_kettle | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP098_birthday_in_17_days | yes | Hang | GaveUp | GaveUp | Thm 15.5s | T/O | Inappropriate |
| temporal | WP099_night_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP002_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP004_assisted | yes | Hang | GaveUp | Thm* 1.3s | T/O | T/O | Inappropriate |
| temporal | WP008_assisted | yes | Hang | GaveUp | Thm* 1.8s | GaveUp | T/O | Error |
| temporal | WP009_assisted | yes | Hang | GaveUp | Thm* 1.6s | Thm 10.7s | T/O | Inappropriate |
| temporal | WP010_assisted | yes | Hang | GaveUp | Thm* 1.6s | Thm 0.5s | T/O | Inappropriate |
| temporal | WP011_assisted | yes | Hang | GaveUp | Thm* 1.5s | Thm 0.5s | T/O | Inappropriate |
| temporal | WP012_assisted | yes | Hang | GaveUp | Thm* 1.9s | Thm 0.6s | T/O | Inappropriate |
| temporal | WP014_assisted | yes | Hang | GaveUp | GaveUp | Thm 11.6s | T/O | Inappropriate |
| temporal | WP019_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP020_assisted | yes | Thm 2.1s | GaveUp | Thm* 1.6s | Thm 0.5s | T/O | Inappropriate |
| temporal | WP022_assisted | yes | Hang | GaveUp | Thm* 2.0s | Thm 0.8s | T/O | Inappropriate |
| temporal | WP025_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP026_assisted | yes | Thm 1.6s | GaveUp | Thm* 1.5s | Thm 0.2s | T/O | Inappropriate |
| temporal | WP033_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP036_assisted | yes | Hang | GaveUp | GaveUp | Thm 48.7s | T/O | Inappropriate |
| temporal | WP037_assisted | yes | Hang | GaveUp | GaveUp | Thm 13.0s | T/O | Inappropriate |
| temporal | WP038_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP041_assisted | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP043_assisted | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| temporal | WP044_assisted | yes | Hang | GaveUp | GaveUp | Thm 16.9s | T/O | Inappropriate |
| temporal | WP048_assisted | yes | Thm 1.6s | GaveUp | Thm* 1.5s | Thm 0.2s | T/O | Inappropriate |
| temporal | WP050_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP051_assisted | yes | Hang | GaveUp | GaveUp | Thm 11.2s | T/O | Inappropriate |
| temporal | WP057_assisted | yes | Hang | GaveUp | Thm* 1.4s | GaveUp | T/O | Error |
| temporal | WP062_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP063_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP064_assisted | yes | Hang | GaveUp | T/O | GaveUp | T/O | Error |
| temporal | WP065_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP070_assisted | yes | Hang | GaveUp | Thm* 1.4s | Thm 12.1s | T/O | Inappropriate |
| temporal | WP071_assisted | yes | Thm 2.2s | GaveUp | Thm* 2.1s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP072_assisted | yes | Thm 1.3s | GaveUp | Thm* 1.2s | Thm 0.2s | T/O | Inappropriate |
| temporal | WP074_assisted | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| temporal | WP077_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP079_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP080_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP081_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP083_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP085_assisted | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP089_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP090_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP094_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP095_assisted | yes | Thm 1.9s | GaveUp | Thm* 1.8s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP001_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP004_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP005_core | yes | Hang | GaveUp | GaveUp | Thm 14.2s | T/O | Inappropriate |
| temporal | WP008_core | yes | Hang | GaveUp | GaveUp | T/O | Unknown | Inappropriate |
| temporal | WP010_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP011_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP013_core | yes | Hang | GaveUp | GaveUp | Thm 12.4s | T/O | Inappropriate |
| temporal | WP015_core | yes | Hang | GaveUp | GaveUp | Thm 0.3s | T/O | Inappropriate |
| temporal | WP016_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP017_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP019_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP020_core | yes | Hang | GaveUp | GaveUp | Thm 15.0s | T/O | Inappropriate |
| temporal | WP022_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP023_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP025_core | yes | Hang | GaveUp | GaveUp | Thm 12.4s | T/O | Inappropriate |
| temporal | WP026_core | yes | Hang | GaveUp | Thm* 1.7s | Thm 10.6s | T/O | Inappropriate |
| temporal | WP027_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP029_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP030_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP031_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP032_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP033_core | yes | Hang | GaveUp | GaveUp | Thm 16.2s | T/O | Inappropriate |
| temporal | WP038_core | yes | Hang | GaveUp | GaveUp | Thm 12.4s | T/O | Inappropriate |
| temporal | WP039_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP045_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP046_core | yes | Hang | GaveUp | GaveUp | Thm 15.0s | T/O | Inappropriate |
| temporal | WP047_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP066_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP069_core | yes | Hang | GaveUp | GaveUp | Thm 12.4s | T/O | Inappropriate |
| temporal | WP072_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP073_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP076_core | yes | Hang | GaveUp | GaveUp | Thm 15.0s | T/O | Inappropriate |
| temporal | WP077_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP079_core | yes | Hang | GaveUp | GaveUp | Thm 15.0s | T/O | Inappropriate |
| temporal | WP082_core | yes | Hang | GaveUp | GaveUp | T/O | Unknown | Inappropriate |
| temporal | WP083_core | yes | Thm 1.6s | GaveUp | Thm* 1.4s | Thm 0.2s | T/O | Inappropriate |
| temporal | WP087_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP088_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP090_core | yes | Hang | GaveUp | GaveUp | Thm 12.4s | T/O | Inappropriate |
| temporal | WP093_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| winograd | WSC001_councilmen_feared_violence | yes | Thm 1.7s | Thm 1.9s | Thm* 1.8s | Thm 0.7s | Thm 1.5s | Thm* 4.7s |
| winograd | WSC002_councilmen_advocated_violence | yes | Thm 2.4s | Thm 11.0s | GaveUp | Thm 4.8s | T/O | Thm* 20.2s |
| winograd | WSC004_suitcase_too_small | yes | Thm 2.3s | Thm 2.7s | GaveUp | Thm 1.5s | Thm 11.8s | Thm* 10.0s |
| winograd | WSC005_joan_received_help | yes | Thm 2.0s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 12.6s | Thm* 4.8s |
| winograd | WSC006_susan_gave_help | yes | Thm 1.6s | Thm 7.0s | GaveUp | Thm 0.5s | Thm 3.9s | Thm* 10.7s |
| winograd | WSC007_paul_not_successful | yes | Thm 2.2s | Thm 2.5s | Thm* 2.2s | Thm 1.8s | Thm 2.7s | Thm* 6.7s |
| winograd | WSC008_george_not_available | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.4s | Thm* 4.0s |
| winograd | WSC010_witness_reluctant_to_answer | yes | Thm 2.2s | Thm 6.6s | Thm* 1.8s | Thm 4.8s | Thm 7.5s | Thm* 15.9s |
| winograd | WSC012_bus_going_slow | yes | Thm 1.7s | Thm 1.7s | Thm* 1.6s | Thm 0.5s | Thm 0.6s | Thm* 4.2s |
| winograd | WSC013_frank_vindicated_winner | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 4.2s | Thm* 12.8s |
| winograd | WSC014_frank_crushed_bill_winner | yes | Thm 1.7s | Thm 8.1s | GaveUp | Thm 1.2s | Thm 1.9s | Thm* 7.8s |
| winograd | WSC015_man_so_weak | yes | Thm 2.1s | Thm 1.8s | Thm* 1.7s | Thm 1.4s | Thm 1.9s | Thm* 5.6s |
| winograd | WSC017_ball_made_of_steel | yes | Thm 2.2s | Thm 9.1s | Thm* 1.7s | Thm 1.2s | Thm 2.9s | Thm* 14.8s |
| winograd | WSC018_table_made_of_styrofoam | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 2.6s | Thm* 6.1s |
| winograd | WSC019_john_so_short | yes | Thm 1.9s | Thm 2.2s | Thm* 1.8s | Thm 1.6s | Thm 2.2s | Thm* 6.2s |
| winograd | WSC020_billy_so_tall | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 4.7s |
| winograd | WSC021_tom_reached_top | yes | Thm 2.3s | Thm 3.5s | GaveUp | Thm 2.6s | Thm 18.4s | Thm* 9.3s |
| winograd | WSC022_ray_reached_bottom | yes | Thm 2.9s | Thm 4.7s | GaveUp | Thm 12.9s | Thm 19.3s | Thm* 11.9s |
| winograd | WSC023_sue_good_start | yes | Thm 1.6s | Thm 2.0s | GaveUp | Thm 0.9s | Thm 1.9s | Thm* 7.3s |
| winograd | WSC024_sally_bad_start | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 2.1s | Thm* 7.7s |
| winograd | WSC026_shelf_not_level | yes | Thm 2.5s | Thm 2.1s | Thm* 1.7s | Thm 1.1s | Thm 2.6s | Thm* 6.0s |
| winograd | WSC027_drawing_another_below | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 1.4s | Thm 2.5s | Thm* 6.6s |
| winograd | WSC028_drawing_another_above | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 2.0s | Thm* 5.9s |
| winograd | WSC029_anna_did_better_studied | yes | Thm 2.1s | Thm 2.1s | Thm* 1.7s | Thm 1.1s | Thm 2.2s | Thm* 5.7s |
| winograd | WSC030_anna_did_worse_lucy_studied | yes | Thm 2.0s | Thm 1.9s | Thm* 1.7s | Thm 1.2s | Thm 2.2s | Thm* 5.4s |
| winograd | WSC031_firemen_arrived_after | yes | Thm 2.3s | Thm 2.7s | GaveUp | Thm 1.7s | Thm 2.6s | Thm* 7.4s |
| winograd | WSC032_firemen_arrived_before | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 1.8s | Thm 14.1s | Thm* 8.0s |
| winograd | WSC033_frank_bought_toaster | yes | Thm 2.8s | Thm 14.8s | GaveUp | Thm 14.2s | T/O | Thm* 18.4s |
| winograd | WSC034_tom_sold_toaster | yes | Thm 4.0s | T/O | GaveUp | Thm 14.2s | T/O | Thm* 34.7s |
| winograd | WSC035_jim_yelled_upset | yes | Thm 2.1s | Thm 2.2s | Thm* 2.2s | Thm 0.8s | Thm 1.6s | Thm* 5.8s |
| winograd | WSC036_jim_comforted_upset | yes | Thm 1.5s | Thm 1.9s | Thm* 1.5s | Thm 0.6s | Thm 1.3s | Thm* 4.6s |
| winograd | WSC037_sack_above_moved_first | yes | Thm 2.0s | Thm 2.0s | GaveUp | Thm 1.2s | Thm 2.5s | Thm* 6.4s |
| winograd | WSC038_sack_below_bag_moved_first | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 1.2s | Thm 0.6s | Thm* 5.5s |
| winograd | WSC039_pete_envies_although_successful | yes | Thm 1.7s | Thm 2.1s | Thm* 2.0s | Thm 1.1s | Thm 2.1s | Thm* 6.5s |
| winograd | WSC040_pete_envies_because_successful | yes | Thm 2.5s | Thm 2.8s | Thm* 2.3s | Thm 1.7s | Thm 2.6s | Thm* 7.3s |
| winograd | WSC041_bullies_punished | yes | Thm 3.1s | Thm 2.5s | Thm* 2.2s | Thm 4.8s | Thm 9.1s | Thm* 10.1s |
| winograd | WSC042_victims_rescued | yes | Thm 2.4s | Thm 2.4s | Thm* 2.0s | Thm 1.1s | Thm 19.6s | Thm* 11.1s |
| winograd | WSC043_bottle_empty | yes | Thm 1.7s | Thm 1.9s | Thm* 1.6s | Thm 1.0s | Thm 2.3s | Thm* 5.9s |
| winograd | WSC044_cup_full | yes | Thm 1.9s | Thm 1.9s | Thm* 1.9s | Thm 0.9s | Thm 2.2s | Thm* 6.5s |
| winograd | WSC045_susan_nosy | yes | Thm 1.7s | Thm 2.0s | Thm* 1.7s | Thm 0.7s | Thm 1.6s | Thm* 4.6s |
| winograd | WSC047_sid_couldnt_convince | yes | Thm 2.6s | Thm 3.6s | Thm* 2.2s | Thm 1.7s | Thm 9.8s | Thm* 16.5s |
| winograd | WSC048_mark_couldnt_understand | yes | Thm 2.1s | Thm 5.4s | Thm* 1.6s | Thm 0.7s | Thm 3.4s | Thm* 8.0s |
| winograd | WSC049_susan_knew_so_told | yes | Thm 2.2s | Thm 3.5s | Thm* 1.8s | Thm 0.6s | Thm 5.7s | Thm* 10.7s |
| winograd | WSC050_susan_knew_because_told | yes | Thm 2.3s | Thm 1.9s | Thm* 1.5s | Thm 1.3s | Thm 2.7s | Thm* 7.1s |
| winograd | WSC051_joe_30_years_younger | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 1.5s | Thm 1.9s | Thm* 7.2s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 2.3s | Thm 2.5s | GaveUp | Thm 1.9s | Thm 2.6s | Thm* 7.9s |
| winograd | WSC053_painting_right_of_bookcase | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 12.0s | Thm 12.9s | Thm* 6.4s |
| winograd | WSC054_oak_right_of_house | yes | Thm 2.5s | Thm 3.3s | GaveUp | Thm 13.6s | Thm 44.7s | Thm* 11.2s |
| winograd | WSC055_see_garden_through_gap | yes | Thm 1.7s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 0.3s | Thm* 4.1s |
| winograd | WSC056_see_garden_behind_wall | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 0.9s | Thm 2.0s | Thm* 5.4s |
| winograd | WSC057_drain_cleaned | yes | Thm 1.9s | Thm 1.5s | GaveUp | Thm 0.9s | Thm 1.7s | Thm* 4.9s |
| winograd | WSC058_hair_removed | yes | Thm 1.7s | Thm 1.6s | GaveUp | Thm 1.0s | Thm 1.9s | Thm* 6.0s |
| winograd | WSC059_meeting_was_short | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.9s | Thm 0.7s | Thm* 4.8s |
| winograd | WSC060_train_was_delayed | yes | Thm 2.2s | Thm 2.3s | Thm* 2.0s | Thm 1.3s | Thm 2.5s | Thm* 6.6s |
| winograd | WSC061_cant_see_around_pillar | yes | Thm 1.7s | Thm 1.5s | GaveUp | Thm 1.2s | Thm 0.7s | Thm* 5.7s |
| winograd | WSC062_cant_see_stage | yes | Thm 3.1s | Thm 2.4s | GaveUp | Thm 1.9s | Thm 9.6s | Thm* 7.3s |
| winograd | WSC065_concert_continued_but | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 0.6s | Thm 0.3s | Thm* 4.9s |
| winograd | WSC066_rain_continued_and | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 0.7s | Thm 12.1s | Thm* 8.5s |
| winograd | WSC069_ann_asked_because_forgot | yes | Thm 2.2s | Thm 2.6s | Thm* 1.9s | Thm 0.8s | Thm 4.6s | Thm* 14.4s |
| winograd | WSC070_ann_asked_but_mary_forgot | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.7s | Thm 12.1s | Thm* 13.6s |
| winograd | WSC071_bottle_handy | yes | Thm 1.7s | Thm 1.7s | Thm* 1.8s | Thm 0.5s | Thm 1.4s | Thm* 4.5s |
| winograd | WSC072_backpack_lighter | yes | Thm 2.1s | Thm 1.9s | Thm* 1.9s | Thm 1.1s | Thm 1.2s | Thm* 10.3s |
| winograd | WSC073_pot_too_tall | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 1.4s | Thm 10.6s | Thm* 6.8s |
| winograd | WSC074_shelf_too_high | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.8s | Thm 10.8s | Thm* 7.8s |
| winograd | WSC075_map_very_good | yes | Thm 2.4s | Thm 2.8s | Thm* 2.6s | Thm 1.6s | Thm 2.9s | Thm* 9.0s |
| winograd | WSC076_building_very_famous | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 1.5s | Thm 0.9s | Thm* 6.2s |
| winograd | WSC077_bob_generous | yes | Thm 1.9s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 2.0s | Thm* 4.5s |
| winograd | WSC078_charlie_grateful | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.0s | Thm 0.7s | Thm* 5.8s |
| winograd | WSC080_charlie_ungrateful | yes | Thm 1.9s | Thm 2.2s | Thm* 1.7s | Thm 1.0s | Thm 2.1s | Thm* 5.4s |
| winograd | WSC081_bob_would_have_won | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 1.3s | Thm 0.7s | Thm* 5.8s |
| winograd | WSC082_adam_would_have_lost | yes | Thm 1.7s | Thm 1.9s | Thm* 1.6s | Thm 1.0s | Thm 1.8s | Thm* 5.6s |
| winograd | WSC084_bob_would_be_here | yes | Thm 1.9s | Thm 2.1s | Thm* 1.9s | Thm 0.7s | Thm 0.9s | Thm* 5.0s |
| winograd | WSC085_con_artist_gets_money | yes | Thm 1.8s | Thm 1.8s | Thm* 1.5s | Thm 0.7s | Thm 1.3s | Thm* 4.7s |
| winograd | WSC086_sam_loses_money | yes | Thm 1.6s | Thm 1.8s | Thm* 1.8s | Thm 0.6s | Thm 1.3s | Thm* 4.8s |
| winograd | WSC087_dog_was_hot | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 5.7s |
| winograd | WSC088_spot_was_cooler | yes | Thm 2.0s | Thm 2.1s | Thm* 1.9s | Thm 1.6s | Thm 2.1s | Thm* 8.4s |
| winograd | WSC091_anne_charming_woman | yes | Thm 1.8s | Thm 1.6s | GaveUp | Thm 0.7s | Thm 1.1s | Thm* 5.0s |
| winograd | WSC092_daughter_charming_baby | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 2.7s | Thm 1.3s | Thm* 7.0s |
| winograd | WSC093_alice_strange_chatting | yes | Thm 2.6s | Thm 2.2s | GaveUp | Thm 0.9s | Thm 9.9s | Thm* 6.9s |
| winograd | WSC094_daughter_strange_barking | yes | Thm 2.4s | Thm 2.3s | GaveUp | Thm 2.7s | Thm 48.6s | Thm* 7.1s |
| winograd | WSC095_jim_yelling_unhappy | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.7s | Thm 3.3s | Thm* 6.4s |
| winograd | WSC096_guy_unknown_unhappy | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 0.6s | Thm* 6.3s |
| winograd | WSC098_worm_was_tasty | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 2.8s | Thm* 6.9s |
| winograd | WSC099_key_couldnt_get_in | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.5s | Thm 2.6s | Thm* 6.2s |
| winograd | WSC100_gum_couldnt_get_out | yes | Thm 2.2s | Thm 3.8s | GaveUp | Thm 1.6s | Thm 26.2s | Thm* 12.2s |
| winograd | WSC101_dog_waited_bottom | yes | Thm 3.0s | Thm 3.0s | GaveUp | Thm 2.0s | Thm 14.8s | Thm* 8.2s |
| winograd | WSC102_cat_waited_top | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.9s | Thm 8.1s | Thm* 6.1s |
| winograd | WSC103_tree_removed | yes | Thm 2.0s | Thm 3.0s | GaveUp | Thm 12.6s | Thm 14.7s | Thm* 8.5s |
| winograd | WSC104_roof_repaired | yes | Thm 2.5s | Thm 3.1s | GaveUp | Thm 15.4s | Thm 4.9s | Thm* 14.3s |
| winograd | WSC105_customer_to_police | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 10.7s | Thm* 5.1s |
| winograd | WSC106_teller_to_hospital | yes | Thm 1.6s | Thm 2.7s | Thm* 1.5s | Thm 0.4s | Thm 15.7s | Thm* 4.7s |
| winograd | WSC108_man_annoying | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 0.3s | Thm* 4.5s |
| winograd | WSC111_bob_very_ill | yes | Thm 2.0s | Thm 1.8s | Thm* 1.9s | Thm 1.3s | Thm 1.9s | Thm* 6.8s |
| winograd | WSC112_carl_very_concerned | yes | Thm 1.8s | Thm 2.0s | Thm* 1.6s | Thm 0.7s | Thm 1.5s | Thm* 5.3s |
| winograd | WSC113_couple_fifteen | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 1.0s | Thm 0.6s | Thm* 5.1s |
| winograd | WSC114_parents_snobs | yes | Thm 2.4s | Thm 2.1s | Thm* 1.8s | Thm 1.4s | Thm 2.4s | Thm* 7.0s |
| winograd | WSC115_mark_more_truthful | yes | Thm 2.1s | Thm 2.1s | Thm* 1.9s | Thm 0.8s | Thm 1.7s | Thm* 5.2s |
| winograd | WSC116_pete_more_skeptical | yes | Thm 2.0s | Thm 1.8s | Thm* 1.7s | Thm 0.5s | Thm 1.5s | Thm* 4.8s |
| winograd | WSC117_moving_out_of_old_house | yes | Thm 2.2s | Thm 2.5s | GaveUp | Thm 0.8s | Thm 12.0s | Thm* 6.4s |
| winograd | WSC119_people_gripped | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 0.8s | Thm 0.5s | Thm* 5.4s |
| winograd | WSC121_flute_had_since_child | yes | Thm 1.7s | Thm 2.0s | GaveUp | Thm 0.7s | Thm 1.5s | Thm* 5.6s |
| winograd | WSC122_piece_loved_since_child | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 2.0s | Thm* 6.7s |
| winograd | WSC124_piano_broken_sing | yes | Thm 1.7s | Thm 2.1s | GaveUp | Thm 2.5s | Thm 2.2s | Thm* 7.6s |
| winograd | WSC126_backpack_under_newspaper | yes | Thm 1.9s | Thm 7.7s | Thm* 1.8s | Thm 0.8s | Thm 2.2s | Thm* 13.1s |
| winograd | WSC127_sara_reads_book | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.6s | Thm 11.4s | Thm* 4.3s |
| winograd | WSC128_sara_writes_article | yes | Thm 2.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 11.5s | Thm* 5.9s |
| winograd | WSC129_tide_knocked_castle | yes | Thm 2.5s | Thm 2.5s | GaveUp | Thm 1.3s | T/O | Thm* 7.5s |
| winograd | WSC130_wind_knocked_flag | yes | Thm 2.0s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 14.0s | Thm* 7.1s |
| winograd | WSC131_jane_disappointed | yes | Thm 2.0s | Thm 2.0s | Thm* 1.9s | Thm 0.9s | Thm 2.1s | Thm* 7.0s |
| winograd | WSC132_susan_was_out | yes | Thm 1.5s | Thm 1.5s | GaveUp | Thm 0.4s | Thm 0.4s | Thm* 4.1s |
| winograd | WSC133_jane_invited_susan_out | yes | Thm 2.4s | Thm 11.3s | GaveUp | Thm 1.0s | T/O | Thm* 42.4s |
| winograd | WSC134_susan_invited_jane_in | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 2.5s | T/O | Thm* 7.5s |
| winograd | WSC135_sam_eager_to_speak | yes | Thm 1.6s | Thm 2.0s | Thm* 1.8s | Thm 0.6s | Thm 1.1s | Thm* 4.4s |
| winograd | WSC137_couldnt_use_path | yes | Thm 1.8s | Thm 1.8s | Thm* 1.7s | Thm 0.9s | Thm 1.7s | Thm* 6.7s |
| winograd | WSC138_couldnt_reach_lake | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.0s | Thm 0.9s | Thm* 5.9s |
| winograd | WSC139_sun_was_out | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 2.9s | Thm* 7.4s |
| winograd | WSC142_ocean_beach_dangerous | yes | Thm 1.5s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 0.6s | Thm* 5.5s |
| winograd | WSC143_shepherds_like_golfers | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 0.5s | Thm 5.2s | Thm* 5.4s |
| winograd | WSC145_mary_could_work | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.4s | T/O | Thm* 14.1s |
| winograd | WSC146_anne_could_sleep | yes | Thm 2.2s | Thm 12.7s | GaveUp | Thm 0.6s | Thm 11.5s | Thm* 6.3s |
| winograd | WSC147_couple_not_prepared | yes | Thm 2.3s | Thm 3.4s | GaveUp | Thm 13.7s | Thm 8.4s | Thm* 11.5s |
| winograd | WSC149_thomson_travelling | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.4s | Thm 0.3s | Thm* 5.0s |
| winograd | WSC150_cooper_dead | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 0.4s | Thm 1.3s | Thm* 3.9s |
| winograd | WSC151_jackson_lived_later | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 1.4s | Thm 0.8s | Thm* 6.1s |
| winograd | WSC152_arnold_lived_earlier | yes | Thm 1.7s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 0.7s | Thm* 5.5s |
| winograd | WSC154_axe_too_small | yes | Thm 2.0s | Thm 2.2s | Thm* 1.9s | Thm 1.5s | Thm 1.1s | Thm* 5.9s |
| winograd | WSC156_guard_chickens | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 14.0s | Thm* 12.7s |
| winograd | WSC159_opened_eyes | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 3.2s | Thm* 5.8s |
| winograd | WSC160_lowered_hands | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 2.8s | Thm* 5.9s |
| winograd | WSC162_tina_easier | yes | Thm 2.2s | Thm 2.3s | Thm* 2.2s | Thm 1.6s | Thm 2.6s | Thm* 8.0s |
| winograd | WSC163_fred_got_up | yes | Thm 2.3s | Thm 2.8s | GaveUp | Thm 12.1s | Thm 14.5s | Thm* 8.0s |
| winograd | WSC164_george_got_back | yes | Thm 1.5s | Thm 1.5s | GaveUp | Thm 0.6s | Thm 4.9s | Thm* 4.2s |
| winograd | WSC166_turned_off_tv | yes | Thm 2.8s | Thm 3.0s | GaveUp | Thm 4.9s | T/O | Thm* 9.7s |
| winograd | WSC167_fred_is_remarkable | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.8s | Thm 2.1s | Thm* 5.1s |
| winograd | WSC168_great_grandfather_was_remarkable | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 0.9s | Thm 1.7s | Thm* 4.0s |
| winograd | WSC169_fred_twelve_years | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 0.7s | Thm 1.5s | Thm* 4.9s |
| winograd | WSC170_father_twelve_months | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 4.0s | Thm* 6.3s |
| winograd | WSC171_kamchatka_defeated | yes | Thm 2.3s | Thm 2.1s | GaveUp | Thm 12.9s | Thm 14.5s | Thm* 11.3s |
| winograd | WSC172_yakutsk_victorious | yes | Thm 2.4s | Thm 2.3s | GaveUp | Thm 13.4s | Thm 20.5s | Thm* 15.9s |
| winograd | WSC173_minnow_get_away | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 0.9s | Thm* 6.3s |
| winograd | WSC174_duck_get_away | yes | Thm 1.6s | Thm 2.2s | GaveUp | Thm 2.2s | Thm 3.1s | Thm* 6.3s |
| winograd | WSC175_archaeologists_hunted_evidence | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.6s | Thm 11.3s | Thm* 8.4s |
| winograd | WSC176_humans_hunted_deer | yes | Thm 2.5s | Thm 1.9s | GaveUp | Thm 4.7s | Thm 7.0s | Thm* 6.5s |
| winograd | WSC177_scientists_began | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 2.6s | Thm* 7.5s |
| winograd | WSC178_fish_appeared | yes | Thm 1.5s | Thm 1.7s | GaveUp | Thm 1.1s | Thm 10.2s | Thm* 5.6s |
| winograd | WSC179_journalists_persistent | yes | Thm 1.8s | Thm 2.1s | Thm* 2.0s | Thm 1.2s | Thm 2.5s | Thm* 6.9s |
| winograd | WSC180_stars_cooperative | yes | Thm 1.8s | Thm 1.9s | Thm* 1.7s | Thm 1.2s | Thm 4.5s | Thm* 5.4s |
| winograd | WSC181_police_stop_drug_trade | yes | Thm 2.9s | Thm 2.8s | GaveUp | Thm 1.4s | Thm 4.2s | T/O |
| winograd | WSC182_gang_run_drug_trade | yes | Thm 2.4s | Thm 10.0s | GaveUp | Thm 2.9s | Thm 3.5s | Thm* 28.3s |
| winograd | WSC184_fridge_has_leftovers | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.7s | Thm 0.6s | Thm* 3.1s |
| winograd | WSC185_ankles_better | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 2.4s | Thm* 5.2s |
| winograd | WSC186_crutches_unnecessary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| winograd | WSC187_sponsors_minority | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 2.1s | Thm* 6.6s |
| winograd | WSC188_opponents_majority | yes | Thm 2.0s | Thm 4.5s | GaveUp | Thm 1.2s | Thm 2.4s | Thm* 14.0s |
| winograd | WSC189_make_more_oatmeal | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 0.5s | Thm* 6.3s |
| winograd | WSC190_make_fewer_chocolate | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 1.6s | Thm 0.9s | Thm* 7.1s |
| winograd | WSC192_too_many_chairs | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 0.7s | Thm 2.5s | Thm* 5.1s |
| winograd | WSC193_pin_left_hole | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 1.1s | Thm* 6.0s |
| winograd | WSC196_coffee_full_of_ink | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 0.9s | Thm 13.1s | Thm* 7.0s |
| winograd | WSC197_steve_admires_fred | yes | Thm 2.3s | Thm 2.4s | GaveUp | Thm 1.7s | Thm 2.1s | Thm* 7.5s |
| winograd | WSC198_fred_influences_steve | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.2s | Thm 1.6s | Thm* 7.2s |
| winograd | WSC199_table_too_wide | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 1.5s | Thm 0.9s | Thm* 7.9s |
| winograd | WSC200_doorway_too_narrow | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 0.7s | Thm* 5.2s |
| winograd | WSC202_jacket_great | yes | Thm 3.3s | Thm 2.2s | GaveUp | Thm 0.7s | Thm 7.1s | Thm* 5.8s |
| winograd | WSC203_john_hired_bill | yes | Thm 1.3s | Thm 1.7s | GaveUp | Thm 0.5s | Thm 3.0s | Thm* 3.6s |
| winograd | WSC204_john_hired_himself_out | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 0.5s | Thm 4.2s | Thm* 6.1s |
| winograd | WSC205_john_promised_to_leave | yes | Thm 2.4s | Thm 3.1s | Thm* 1.8s | Thm 1.2s | Thm 4.9s | Thm* 16.6s |
| winograd | WSC206_bill_ordered_to_leave | yes | Thm 2.0s | Thm 2.2s | Thm* 1.9s | Thm 0.6s | Thm 2.2s | Thm* 4.6s |
| winograd | WSC208_xenophanes_childhood | yes | Thm 2.7s | Thm 7.3s | Thm* 2.4s | Thm 1.9s | Thm 9.4s | Thm* 21.0s |
| winograd | WSC209_emma_education | yes | Thm 1.9s | Thm 1.7s | GaveUp | Thm 0.7s | Thm 3.1s | Thm* 5.0s |
| winograd | WSC210_mother_place_taken | yes | Thm 1.4s | Thm 1.4s | GaveUp | Thm 0.4s | Thm 0.2s | Thm* 3.1s |
| winograd | WSC215_beth_counted_to_ten | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.4s | Thm 1.2s | Thm* 3.7s |
| winograd | WSC217_jim_empty_glass | yes | Thm 3.4s | Thm 9.4s | Thm* 6.9s | Thm 1.4s | Thm 3.9s | Thm* 7.4s |
| winograd | WSC218_barman_bathroom_key | yes | Thm 2.9s | Thm 11.1s | GaveUp | Thm 1.3s | Thm 2.5s | Thm* 42.3s |
| winograd | WSC219_dan_dibs_slow | yes | Thm 2.7s | Thm 1.9s | GaveUp | Thm 1.3s | Thm 5.9s | Thm* 8.6s |
| winograd | WSC220_bill_dibs_quicker | yes | Thm 2.1s | Thm 1.7s | GaveUp | Thm 1.0s | Thm 6.5s | Thm* 6.1s |
| winograd | WSC222_tom_took_ralphs_bishop | yes | Thm 2.3s | Thm 2.2s | Thm* 7.7s | Thm 1.3s | Thm 9.9s | Thm* 8.5s |
| winograd | WSC223_andrea_saw_strip | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 0.4s | Thm 0.7s | Thm* 4.6s |
| winograd | WSC224_susan_saw_gear | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 0.5s | Thm 0.8s | Thm* 4.2s |
| winograd | WSC225_tom_drive_alone | yes | Thm 1.8s | Thm 2.2s | Thm* 1.9s | Thm 1.5s | Thm 1.9s | Thm* 8.3s |
| winograd | WSC226_ralph_walk | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.4s | Thm 0.8s | Thm* 6.0s |
| winograd | WSC227_bill_full | yes | Thm 1.9s | Thm 2.1s | Thm* 2.0s | Thm 1.6s | Thm 2.0s | Thm* 7.1s |
| winograd | WSC228_john_hungry | yes | Thm 2.2s | Thm 2.3s | Thm* 2.2s | Thm 1.6s | Thm 2.4s | Thm* 7.3s |
| winograd | WSC230_john_turn_next | yes | Thm 1.9s | Thm 2.2s | Thm* 1.7s | Thm 1.2s | Thm 2.7s | Thm* 13.8s |
| winograd | WSC231_man_shoulders | yes | Thm 1.9s | Thm 1.6s | GaveUp | Thm 1.2s | Thm 13.9s | Thm* 6.4s |
| winograd | WSC233_woman_stretching_back | yes | Thm 2.3s | Thm 6.0s | GaveUp | Thm 1.4s | Thm 8.5s | Thm* 8.9s |
| winograd | WSC235_billy_toy_not_accepted | yes | Thm 2.2s | Thm 2.3s | Thm* 6.1s | Thm 1.7s | Thm 2.4s | Thm* 7.8s |
| winograd | WSC236_toby_toy_not_shared | yes | Thm 2.2s | Thm 4.4s | Thm* 1.8s | Thm 0.9s | Thm 1.5s | Thm* 8.4s |
| winograd | WSC237_lily_silence | yes | Thm 2.3s | Thm 3.2s | Thm* 2.0s | Thm 1.5s | Thm 2.8s | Thm* 15.0s |
| winograd | WSC238_donna_concentration | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 1.0s | Thm 1.8s | Thm* 6.5s |
| winograd | WSC239_tommy_sympathetic_look | yes | Thm 2.5s | Thm 37.2s | GaveUp | Thm 2.3s | Thm 1.0s | Thm* 27.5s |
| winograd | WSC240_timmy_stern_look | yes | Thm 2.3s | T/O | GaveUp | Thm 1.2s | Thm 1.1s | Thm* 15.6s |
| winograd | WSC242_tommy_legs_dangled | yes | Thm 1.8s | Thm 2.0s | Thm* 2.0s | Thm 1.0s | Thm 5.7s | Thm* 13.0s |
| winograd | WSC243_father_arms | yes | Thm 1.8s | Thm 3.1s | GaveUp | Thm 0.7s | Thm 1.4s | Thm* 5.2s |
| winograd | WSC246_girl_will | yes | Thm 1.5s | Thm 1.4s | GaveUp | Thm 0.4s | Thm 0.3s | Thm* 3.2s |
| winograd | WSC247_parents_furious | yes | Thm 2.2s | Thm 2.1s | Thm* 2.0s | Thm 0.8s | Thm 1.9s | Thm* 5.2s |
| winograd | WSC249_doctor_retired | yes | Thm 2.2s | Thm 2.1s | Thm* 1.9s | Thm 1.2s | Thm 2.0s | Thm* 6.7s |
| winograd | WSC251_dan_compassionate | yes | Thm 2.0s | Thm 2.4s | Thm* 2.2s | Thm 1.5s | Thm 3.1s | Thm* 7.6s |
| winograd | WSC253_george_eager_though | yes | Thm 1.7s | Thm 1.8s | Thm* 1.7s | Thm 0.5s | Thm 0.8s | Thm* 4.2s |
| winograd | WSC254_eric_eager_because | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 1.1s | Thm* 4.4s |
| winograd | WSC255_george_not_eager | yes | Thm 1.4s | Thm 1.6s | Thm* 1.5s | Thm 0.5s | Thm 0.8s | Thm* 3.5s |
| winograd | WSC258_lemons_like_bulbs | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.7s | Thm 1.8s | Thm* 4.9s |
| winograd | WSC259_trees_like_poles | yes | Thm 2.5s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 2.9s | Thm* 6.3s |
| winograd | WSC260_james_was_refused | yes | Thm 2.2s | Thm 4.8s | Thm* 1.8s | Thm 4.9s | Thm 5.2s | Thm* 17.0s |
| winograd | WSC261_robert_refused | yes | Thm 2.5s | Thm 7.0s | Thm* 2.2s | Thm 4.8s | Thm 5.5s | Thm* 16.8s |
| winograd | WSC262_kirilov_less_popular | yes | Thm 2.0s | Thm 2.0s | Thm* 2.0s | Thm 1.1s | Thm 1.7s | Thm* 6.5s |
| winograd | WSC263_shatov_more_popular | yes | Thm 2.0s | Thm 2.1s | Thm* 1.5s | Thm 1.3s | Thm 1.8s | Thm* 7.9s |
| winograd | WSC264_emma_saw_open | yes | Thm 1.9s | Thm 1.9s | Thm* 1.7s | Thm 1.0s | Thm 1.6s | Thm* 5.3s |
| winograd | WSC265_janie_was_open | yes | Thm 2.2s | Thm 2.2s | Thm* 2.1s | Thm 1.2s | Thm 1.8s | Thm* 6.2s |
| winograd | WSC266_butterfly_wing_broke | yes | Thm 2.2s | Thm 4.5s | Thm* 1.9s | Thm 0.7s | Thm 3.8s | Thm* 6.7s |
| winograd | WSC267_table_broke | yes | Thm 3.5s | Thm 8.9s | GaveUp | Thm 1.2s | Thm 5.4s | Thm* 16.2s |
| winograd | WSC268_madonna_couldnt_stand | yes | Thm 2.3s | Thm 5.6s | Thm* 2.1s | Thm 0.7s | Thm 11.8s | Thm* 8.5s |
| winograd | WSC269_trainer_slept_with | yes | Thm 2.1s | Thm 5.1s | Thm* 1.7s | Thm 0.7s | Thm 11.6s | Thm* 9.9s |
| winograd | WSC270_madonnas_boyfriend | yes | Thm 1.9s | Thm 5.9s | GaveUp | Thm 0.7s | Thm 12.2s | Thm* 11.3s |
| winograd | WSC271_trainers_boyfriend | yes | Thm 2.0s | Thm 5.7s | Thm* 2.6s | Thm 1.6s | Thm 12.4s | Thm* 8.4s |
| winograd | WSC272_rebecca_suspected | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.0s | Thm 13.0s | Thm* 7.3s |
| winograd | WSC273_rebecca_regretted | yes | Thm 3.0s | Thm 4.8s | Thm* 2.0s | Thm 3.2s | Thm 8.1s | Thm* 16.8s |
| winograd | WSC274_ovid_influenced_shakespeare | yes | Thm 2.4s | Thm 2.1s | GaveUp | Thm 1.6s | Thm 1.0s | Thm* 7.7s |
| winograd | WSC275_goethe_influenced | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.7s | Thm 0.9s | Thm* 7.3s |
| winograd | WSC277_selection_of_shakespeare | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 4.7s | Thm 0.8s | Thm* 6.8s |
| winograd | WSC278_alice_good_luck | yes | Thm 2.2s | Thm 2.1s | Thm* 1.7s | Thm 1.3s | Thm 1.8s | Thm* 9.9s |
| winograd | WSC279_jade_red_turban | yes | Thm 1.7s | Thm 1.9s | Thm* 1.5s | Thm 0.5s | Thm 1.2s | Thm* 4.5s |
| winograd | WSC281_luke_was_it | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 0.7s | Thm* 5.4s |
| winograd | WSC282_judges_stupid | yes | Thm 2.0s | Thm 2.1s | Thm* 1.8s | Thm 1.6s | Thm 2.1s | Thm* 5.8s |
| winograd | WSC283_chatbots_advanced | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.4s | Thm 0.8s | Thm* 6.1s |
| winograd | WSC284_old_password_forgettable | yes | Thm 1.5s | Thm 1.4s | GaveUp | Thm 0.5s | Thm 0.4s | Thm* 3.4s |
| winograd | WSC285_new_password_memorable | yes | Thm 2.0s | Thm 2.1s | Thm* 1.9s | Thm 0.7s | Thm 0.6s | Thm* 4.6s |
| winogrande | WG001_small_bladder | yes | Thm 2.4s | Thm 1.9s | GaveUp | Thm 1.4s | Thm 14.8s | Thm* 7.2s |
| winogrande | WG002_big_bladder | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 10.5s | Thm* 7.3s |
| winogrande | WG003_likes_clear_liquors | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 5.0s | Thm* 5.3s |
| winogrande | WG006_leasing_out_the_house | yes | Thm 2.3s | Thm 3.1s | GaveUp | Thm 12.1s | Thm 21.2s | Thm* 7.2s |
| winogrande | WG007_cloth_was_soft | yes | Thm 1.5s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 1.6s | Thm* 4.4s |
| winogrande | WG008_gun_was_hard | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 0.8s | Thm 1.9s | Thm* 4.8s |
| winogrande | WG009_worse_skin_more_moisturizer | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 11.4s | Thm* 7.6s |
| winogrande | WG010_better_skin_more_moisturizer | yes | Thm 2.5s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 13.3s | Thm* 8.0s |
| winogrande | WG011_hands_on_publishing | yes | Thm 2.2s | Thm 2.0s | GaveUp | Thm 1.5s | Thm 10.2s | Thm* 7.8s |
| winogrande | WG012_hands_off_publishing | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 10.4s | Thm* 7.9s |
| winogrande | WG014_she_was_sighted | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 5.7s | Thm* 4.7s |
| winogrande | WG015_manager_wrote_her_up | yes | Thm 2.7s | Thm 5.3s | Thm* 1.8s | Thm 4.9s | Thm 19.6s | Thm* 25.6s |
| winogrande | WG016_manager_gave_her_a_refund | yes | Thm 1.6s | Thm 3.0s | GaveUp | Thm 0.5s | Thm 0.8s | Thm* 5.9s |
| winogrande | WG017_cervix_too_small | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 4.7s |
| winogrande | WG018_tool_too_big | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.6s | Thm 0.9s | Thm* 6.8s |
| winogrande | WG019_less_time_in_living_room | yes | Thm 2.3s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 13.2s | Thm* 6.7s |
| winogrande | WG021_borrowed_the_pan | yes | Thm 2.7s | Thm 3.5s | Thm* 2.2s | Thm 1.3s | Thm 17.0s | Thm* 11.8s |
| winogrande | WG022_loaned_the_pan | yes | Thm 2.7s | Thm 8.3s | Thm* 2.0s | Thm 1.3s | Thm 4.6s | Thm* 11.6s |
| winogrande | WG023_omelet_makes_me_full | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 0.9s | Thm 11.0s | Thm* 6.2s |
| winogrande | WG024_hash_brown_makes_me_hungry | yes | Thm 2.5s | Thm 2.1s | GaveUp | Thm 1.0s | Thm 11.8s | Thm* 7.0s |
| winogrande | WG025_chest_was_big | yes | Thm 2.4s | Thm 2.4s | Thm* 2.1s | Thm 1.3s | Thm 2.7s | Thm* 6.4s |
| winogrande | WG026_path_was_short | yes | Thm 2.3s | Thm 2.3s | Thm* 2.0s | Thm 1.1s | Thm 2.7s | Thm* 5.7s |
| winogrande | WG027_tongue_was_numb | yes | Thm 1.8s | Thm 1.5s | GaveUp | Thm 0.9s | Thm 7.4s | Thm* 5.2s |
| winogrande | WG028_nose_still_sensitive | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 4.4s | Thm* 6.4s |
| winogrande | WG029_bad_cook_eats_out | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 13.2s | Thm* 6.9s |
| winogrande | WG031_neil_embarrassing | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 1.4s | Thm 11.0s | Thm* 8.8s |
| winogrande | WG032_william_quiet | yes | Thm 2.2s | Thm 2.0s | GaveUp | Thm 1.7s | Thm 17.3s | Thm* 12.1s |
| winogrande | WG034_robert_became_apologetic | yes | Thm 2.3s | Thm 4.7s | Thm* 1.7s | Thm 2.0s | Thm 7.3s | Thm* 9.8s |
| winogrande | WG035_aaron_made_peanut_chicken | yes | TQ-CONTRA | Thm 3.7s | GaveUp | Thm 13.7s | T/O | Thm* 13.1s |
| winogrande | WG037_walls_more_deterrents | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 0.6s | Thm 4.3s | Thm* 5.6s |
| winogrande | WG039_leslie_was_in_love | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 1.5s | Thm 21.9s | Thm* 8.8s |
| winogrande | WG040_kenneth_never_in_love | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.5s | Thm 22.3s | Thm* 7.2s |
| winogrande | WG041_ian_wants_six_foot_tree | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 1.4s | Thm 12.9s | Thm* 7.4s |
| winogrande | WG042_ryan_wants_table_top_tree | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 12.6s | Thm* 6.9s |
| winogrande | WG043_chairs_were_old | yes | Thm 2.0s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 5.2s | Thm* 5.1s |
| winogrande | WG044_tables_were_new | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 0.6s | Thm 5.6s | Thm* 5.4s |
| winogrande | WG045_ian_never_abused | yes | Thm 2.2s | Thm 1.7s | GaveUp | Thm 0.8s | Thm 8.4s | Thm* 5.8s |
| winogrande | WG046_nick_frequently_abused | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 0.7s | Thm 8.5s | Thm* 6.2s |
| winogrande | WG048_craig_is_arrogant | yes | Thm 2.0s | Thm 1.9s | GaveUp | Thm 0.6s | Thm 6.3s | Thm* 5.1s |
| winogrande | WG049_story_was_short | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 2.3s | Thm* 6.4s |
| winogrande | WG050_class_was_canceled | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 0.7s | Thm 2.1s | Thm* 5.4s |
| winogrande | WG051_maria_expected_help | yes | Thm 2.1s | Thm 1.8s | GaveUp | Thm 1.1s | Thm 16.8s | Thm* 6.9s |
| winogrande | WG052_katrina_left_early | yes | Thm 2.4s | Thm 2.5s | GaveUp | Thm 1.6s | Thm 13.6s | Thm* 8.2s |
| winogrande | WG053_angela_analytical | yes | Thm 2.4s | Thm 1.8s | GaveUp | Thm 1.2s | Thm 16.5s | Thm* 7.1s |
| winogrande | WG055_cilantro_too_bitter | yes | Thm 2.0s | Thm 2.3s | GaveUp | Thm 2.0s | Thm 3.2s | Thm* 7.0s |
| winogrande | WG056_beef_too_savory | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 2.2s | Thm 3.1s | Thm* 6.1s |
| winogrande | WG057_candles_too_big | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 0.7s | Thm 7.1s | Thm* 5.7s |
| winogrande | WG058_oranges_too_small | yes | Thm 2.2s | Thm 2.6s | GaveUp | Thm 1.0s | Thm 11.7s | Thm* 11.3s |
| winogrande | WG059_hammer_was_used | yes | Thm 2.4s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 16.7s | Thm* 7.7s |
| winogrande | WG062_samantha_must_judge | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.4s | Thm 10.3s | Thm* 8.0s |
| winogrande | WG063_jeffrey_best_man | yes | Thm 2.2s | Thm 4.3s | Thm* 1.9s | Thm 0.7s | Thm 1.9s | Thm* 8.9s |
| winogrande | WG064_hunter_getting_married | yes | Thm 2.0s | Thm 9.3s | Thm* 2.0s | Thm 1.3s | Thm 12.1s | Thm* 13.8s |
| winogrande | WG065_brandy_was_cheap | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 0.6s | Thm 5.1s | Thm* 6.4s |
| winogrande | WG066_scotch_was_expensive | yes | Thm 1.5s | Thm 1.6s | GaveUp | Thm 0.5s | Thm 3.3s | Thm* 3.9s |
| winogrande | WG067_craig_slower_more_apps | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 1.6s | Thm 14.1s | Thm* 7.9s |
| winogrande | WG068_logan_slower_more_apps | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 1.4s | Thm 13.8s | Thm* 8.2s |
| winogrande | WG069_iron_too_cheap | yes | Thm 2.1s | Thm 1.9s | Thm* 1.9s | Thm 1.2s | Thm 0.6s | Thm* 13.1s |
| winogrande | WG070_shirt_too_expensive | yes | Thm 2.7s | Thm 15.7s | Thm* 2.2s | Thm 1.3s | Thm 16.0s | Thm* 16.6s |
| winogrande | WG071_patricia_passed_check | yes | Thm 2.8s | Thm 2.6s | GaveUp | Thm 1.2s | Thm 8.0s | Thm* 6.9s |
| winogrande | WG072_victoria_failed_check | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 0.6s | Thm 6.6s | Thm* 5.2s |
| winogrande | WG073_rachel_on_ride_along | yes | Thm 2.0s | Thm 1.7s | GaveUp | Thm 1.1s | Thm 15.8s | Thm* 5.6s |
| winogrande | WG074_kayla_on_investigation | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 11.5s | Thm* 6.6s |
| winogrande | WG075_megan_more_posture_model | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 0.4s | Thm 3.7s | Thm* 3.7s |
| winogrande | WG076_megan_less_posture_model | yes | Thm 2.2s | Thm 2.5s | GaveUp | Thm 0.8s | Thm 5.0s | Thm* 5.4s |
| winogrande | WG077_megan_hoped_not_found_out | yes | Thm 2.0s | Thm 2.9s | GaveUp | Thm 0.5s | Thm 4.4s | Thm* 5.9s |
| winogrande | WG078_jessica_never_found_out | yes | Thm 1.5s | Thm 15.2s | GaveUp | Thm 0.4s | Thm 2.2s | Thm* 8.9s |
| winogrande | WG079_elena_used_her_own | yes | Thm 2.2s | Thm 4.0s | GaveUp | Thm 0.9s | Thm 2.6s | Thm* 15.0s |
| winogrande | WG080_jessica_gave_her_some | yes | Thm 2.7s | Thm 3.7s | GaveUp | Thm 0.9s | Thm 58.0s | Thm* 30.3s |
| winogrande | WG081_blue_car_pleasure | yes | Thm 1.4s | Thm 1.4s | GaveUp | Thm 0.4s | Thm 0.3s | Thm* 3.9s |
| winogrande | WG082_red_car_not_pleasure | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 0.5s | Thm 0.4s | Thm* 4.5s |
| winogrande | WG083_shape_too_awkward | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 1.7s | Thm 9.9s | Thm* 7.8s |
| winogrande | WG084_painting_too_complete | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 1.5s | Thm 10.6s | Thm* 6.9s |
| winogrande | WG085_victoria_faster_fewer_files | yes | Thm 1.5s | Thm 1.5s | GaveUp | Thm 0.2s | Thm 2.5s | Thm* 3.8s |
| winogrande | WG086_carrie_faster_fewer_files | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 0.3s | Thm 2.7s | Thm* 3.8s |
| winogrande | WG087_pen_showed_darker | yes | Thm 2.6s | Thm 2.4s | GaveUp | Thm 1.5s | Thm 11.1s | Thm* 8.5s |
| winogrande | WG088_pencil_showed_lighter | yes | Thm 2.3s | Thm 1.9s | GaveUp | Thm 1.5s | Thm 10.2s | Thm* 8.1s |
| winogrande | WG089_fan_harder_to_reach | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 13.3s | Thm* 6.6s |
| winogrande | WG090_dresser_easier_to_reach | yes | Thm 2.5s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 13.3s | Thm* 7.1s |
| winogrande | WG091_tanya_gave_old_clothes | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 0.9s | Thm 1.3s | Thm* 13.0s |
| winogrande | WG092_samantha_took_old_clothes | yes | Thm 2.1s | Thm 1.8s | GaveUp | Thm 0.5s | Thm 1.1s | Thm* 7.6s |
| winogrande | WG094_jennifer_more_control | yes | Thm 2.6s | Thm 2.8s | Thm* 2.0s | Thm 1.4s | Thm 19.5s | Thm* 8.8s |
| winogrande | WG095_michael_no_retention_worry | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 1.1s | Thm 9.7s | Thm* 6.7s |
| winogrande | WG096_joel_retention_worry | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.6s | Thm 11.1s | Thm* 8.2s |
| winogrande | WG097_sign_too_tiny | yes | Thm 1.8s | Thm 2.0s | Thm* 1.7s | Thm 1.5s | Thm 1.9s | Thm* 6.6s |
| winogrande | WG098_billboard_too_huge | yes | Thm 3.8s | Thm 2.4s | Thm* 2.0s | Thm 1.7s | Thm 3.7s | Thm* 6.4s |
| winogrande | WG099_wool_priced_low | yes | Thm 1.8s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 6.0s | Thm* 4.8s |
| winogrande | WG100_cotton_priced_high | yes | Thm 2.0s | Thm 1.8s | GaveUp | Thm 0.6s | Thm 7.5s | Thm* 6.4s |
| winogrande | WG101_chocolate_very_firm | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 10.6s | Thm* 6.8s |
| winogrande | WG103_work_too_much | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 0.9s | Thm 0.6s | Thm* 7.5s |
| winogrande | WG104_strength_too_little | yes | Thm 2.0s | Thm 1.8s | Thm* 1.6s | Thm 1.0s | Thm 0.9s | Thm* 13.5s |
| winogrande | WG105_benjamin_withering_look | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 0.7s | Thm 5.2s | Thm* 5.5s |
| winogrande | WG106_adam_sympathetic_look | yes | Thm 1.8s | Thm 1.8s | GaveUp | Thm 0.6s | Thm 5.1s | Thm* 5.6s |
| winogrande | WG107_justin_sells_rv | yes | Thm 2.3s | Thm 5.4s | Thm* 2.3s | Thm 1.8s | Thm 10.6s | Thm* 16.7s |
| winogrande | WG108_lawrence_buys_rv | yes | Thm 2.6s | Thm 2.6s | GaveUp | Thm 1.9s | Thm 9.8s | Thm* 8.7s |
| winogrande | WG109_betty_unhealthy_diet | yes | Thm 2.4s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 13.0s | Thm* 7.1s |
| winogrande | WG110_elena_healthy_diet | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 12.7s | Thm* 6.7s |
| winogrande | WG111_steven_was_short | yes | Thm 2.5s | Thm 2.4s | GaveUp | Thm 1.2s | Thm 13.5s | Thm* 7.8s |
| winogrande | WG112_dennis_was_tall | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 0.9s | Thm 13.3s | Thm* 7.1s |
| winogrande | WG113_book_is_small | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.6s | Thm 11.0s | Thm* 8.9s |
| winogrande | WG115_door_material_cheaper | yes | Thm 2.0s | Thm 1.8s | GaveUp | Thm 0.9s | Thm 9.3s | Thm* 6.1s |
| winogrande | WG116_desk_material_stronger | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 0.8s | Thm 9.2s | Thm* 5.5s |
| winogrande | WG117_kyle_to_yellowstone | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 1.1s | Thm 10.7s | Thm* 8.8s |
| winogrande | WG118_justin_to_new_york | yes | Thm 2.2s | Thm 1.8s | GaveUp | Thm 1.0s | Thm 9.5s | Thm* 7.2s |
| winogrande | WG119_wood_is_hard | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.1s | Thm 8.0s | Thm* 6.7s |
| winogrande | WG121_toga_too_loose | yes | Thm 3.1s | Thm 3.0s | Thm* 1.9s | Thm 1.5s | Thm 29.8s | Thm* 13.1s |
| winogrande | WG122_underwear_too_tight | yes | Thm 2.2s | Thm 2.7s | GaveUp | Thm 1.4s | Thm 7.0s | Thm* 7.9s |
| winogrande | WG123_neil_in_countryside | yes | Thm 2.8s | Thm 2.5s | GaveUp | Thm 1.5s | Thm 17.4s | Thm* 7.8s |
| winogrande | WG124_logan_in_city | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.1s | Thm 14.8s | Thm* 7.0s |
| winogrande | WG125_justin_neat_presentation | yes | Thm 2.4s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 16.3s | Thm* 7.4s |
| winogrande | WG126_derrick_sloppy_presentation | yes | Thm 2.4s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 16.3s | Thm* 7.2s |
| winogrande | WG128_matthew_unemployed | yes | Thm 2.3s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 11.1s | Thm* 7.2s |
| winogrande | WG129_emerald_colossal | yes | Thm 2.2s | Thm 2.5s | GaveUp | Thm 1.2s | Thm 3.8s | Thm* 7.7s |
| winogrande | WG130_ring_minuscule | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 1.1s | Thm 3.1s | Thm* 5.6s |
| winogrande | WG131_christine_fewer_laps | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.7s | Thm 10.7s | Thm* 8.2s |
| winogrande | WG133_sheet_is_thin | yes | Thm 2.7s | Thm 2.8s | GaveUp | Thm 1.4s | Thm 8.9s | Thm* 10.4s |
| winogrande | WG134_space_is_wide | yes | Thm 2.3s | Thm 2.5s | GaveUp | Thm 0.9s | Thm 7.6s | Thm* 8.4s |
| winogrande | WG136_bathroom_already_plain | yes | Thm 1.9s | Thm 1.6s | GaveUp | Thm 0.8s | Thm 2.0s | Thm* 5.1s |
| winogrande | WG137_leslie_comforted | yes | Thm 3.3s | Thm 2.0s | Thm* 1.7s | Thm 1.1s | T/O | Thm* 16.4s |
| winogrande | WG138_aaron_scolded | yes | Thm 4.3s | Thm 2.5s | GaveUp | Thm 1.2s | Thm 2.5s | Thm* 6.8s |
| winogrande | WG139_lindsey_forgets_chapstick | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 0.4s | Thm 2.8s | Thm* 4.2s |
| winogrande | WG140_elena_remembers_chapstick | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 0.5s | Thm 3.0s | Thm* 4.5s |
| winogrande | WG141_posters_cheaper | yes | Thm 1.7s | Thm 1.6s | GaveUp | Thm 0.7s | Thm 7.4s | Thm* 4.5s |
| winogrande | WG142_flyers_cheaper_but | yes | Thm 2.2s | Thm 2.0s | Thm* 2.0s | Thm 1.0s | Thm 6.6s | Thm* 6.7s |
| winogrande | WG143_derrick_offered_position | yes | Thm 1.9s | Thm 10.2s | GaveUp | Thm 13.1s | Thm 10.5s | Thm* 16.2s |
| winogrande | WG144_william_accepted_position | yes | Thm 2.6s | Thm 2.9s | GaveUp | Thm 12.3s | Thm 13.3s | Thm* 9.5s |
| winogrande | WG145_car_new_features | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 1.3s | Thm 2.0s | Thm* 5.8s |
| winogrande | WG146_motorcycle_sentimental_value | yes | Thm 2.6s | Thm 2.4s | GaveUp | Thm 1.7s | Thm 26.0s | Thm* 8.5s |
| winogrande | WG147_piercing_too_tiny | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 4.6s | Thm* 7.7s |
| winogrande | WG148_pin_too_huge | yes | Thm 2.0s | Thm 2.5s | GaveUp | Thm 1.1s | Thm 4.0s | Thm* 7.9s |
| winogrande | WG149_phone_always_on | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 1.5s | Thm 23.2s | Thm* 8.3s |
| winogrande | WG150_laptop_always_off | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 1.6s | Thm 24.7s | Thm* 8.0s |
| winogrande | WG152_neil_no_shed | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.3s | Thm 5.0s | Thm* 5.0s |
| winogrande | WG153_passport_that_small | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 9.2s | Thm* 8.2s |
| winogrande | WG154_purse_that_big | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 1.4s | Thm 9.4s | Thm* 7.8s |
| winogrande | WG155_louder_at_auditorium | yes | Thm 2.6s | Thm 2.0s | GaveUp | Thm 1.2s | Thm 13.2s | Thm* 6.5s |
| winogrande | WG156_quieter_at_park | yes | Thm 2.3s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 12.9s | Thm* 7.8s |
| winogrande | WG157_nelson_smaller_vehicle | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 0.6s | Thm 5.7s | Thm* 5.7s |
| winogrande | WG158_justin_bigger_vehicle | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.6s | Thm 5.0s | Thm* 4.7s |
| winogrande | WG159_conditioner_too_mild | yes | Thm 1.7s | Thm 1.6s | Thm* 1.6s | Thm 1.4s | Thm 0.8s | Thm* 5.8s |
| winogrande | WG160_hair_too_straight | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 1.7s | Thm 0.9s | Thm* 6.5s |
| winogrande | WG161_cynthia_flat_stomach | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 22.6s | Thm* 8.4s |
| winogrande | WG162_laura_fat_stomach | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 1.5s | Thm 22.8s | Thm* 7.4s |
| winogrande | WG163_william_hated_leather | yes | Thm 1.9s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 2.9s | Thm* 4.2s |
| winogrande | WG165_bakery_limited_supply | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 8.9s | Thm* 6.8s |
| winogrande | WG166_bank_substantial_supply | yes | Thm 1.7s | Thm 1.6s | GaveUp | Thm 1.1s | Thm 7.7s | Thm* 5.0s |
| winogrande | WG167_felicia_knows_how | yes | Thm 2.1s | Thm 2.6s | GaveUp | Thm 1.2s | T/O | Thm* 7.0s |
| winogrande | WG168_betty_does_not_know | yes | Thm 2.1s | T/O | GaveUp | Thm 1.1s | T/O | Thm* 18.7s |
| winogrande | WG169_crash_diet | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 26.4s | Thm* 8.2s |
| winogrande | WG170_healthy_diet | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 59.2s | Thm* 8.1s |
| winogrande | WG172_erin_weak_mind | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 2.3s | Thm* 6.1s |
| winogrande | WG173_rock_was_smooth | yes | Thm 2.3s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 10.8s | Thm* 7.5s |
| winogrande | WG174_concrete_was_abrasive | yes | Thm 2.5s | Thm 2.4s | GaveUp | Thm 1.1s | Thm 11.4s | Thm* 7.4s |
| winogrande | WG175_suitcase_bigger | yes | Thm 1.9s | Thm 1.5s | GaveUp | Thm 0.6s | Thm 7.6s | Thm* 5.0s |
| winogrande | WG176_backpack_smaller | yes | Thm 2.2s | Thm 1.9s | GaveUp | Thm 0.8s | Thm 8.1s | Thm* 5.8s |
| winogrande | WG177_angela_shallower | yes | Thm 2.3s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 10.2s | Thm* 8.1s |
| winogrande | WG178_emily_deeper | yes | Thm 3.0s | Thm 2.5s | GaveUp | Thm 2.4s | Thm 11.9s | Thm* 9.9s |
| winogrande | WG179_oaks_lose_leaves | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 0.7s | Thm 8.9s | Thm* 5.4s |
| winogrande | WG180_pines_keep_leaves | yes | Thm 2.0s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 8.6s | Thm* 5.5s |
| winogrande | WG181_emily_said_offensive | yes | Thm 1.8s | Thm 1.8s | GaveUp | Thm 0.6s | Thm 0.6s | Thm* 4.6s |
| winogrande | WG182_victoria_heard_offensive | yes | Thm 1.5s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.4s | Thm* 4.0s |
| winogrande | WG183_cows_liked_yams | yes | Thm 2.5s | Thm 2.0s | GaveUp | Thm 1.0s | Thm 27.6s | Thm* 6.5s |
| winogrande | WG185_hose_is_leaky | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 13.5s | Thm* 8.2s |
| winogrande | WG186_tank_is_sealed | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 13.6s | Thm* 9.7s |
| winogrande | WG187_good_weather_to_smoke | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 2.4s | Thm 2.1s | Thm* 6.0s |
| winogrande | WG188_poor_weather_to_pressure_cook | yes | Thm 2.0s | Thm 2.4s | GaveUp | Thm 3.1s | Thm 2.6s | Thm* 7.0s |
| winogrande | WG189_robert_victim | yes | Thm 2.4s | Thm 2.2s | GaveUp | Thm 1.1s | Thm 9.6s | Thm* 6.7s |
| winogrande | WG190_justin_victim_even_though | yes | Thm 2.4s | Thm 2.4s | Thm* 2.0s | Thm 1.1s | Thm 2.7s | Thm* 5.5s |
| winogrande | WG191_rachel_coach | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 1.5s | Thm* 6.7s |
| winogrande | WG193_laura_carrot_stick | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 0.5s | Thm 4.7s | Thm* 4.8s |
| winogrande | WG195_victoria_needed_money | yes | Thm 1.6s | Thm 1.7s | GaveUp | Thm 1.3s | Thm 9.1s | Thm* 6.9s |
| winogrande | WG196_sarah_had_money | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 10.1s | Thm* 7.2s |
| winogrande | WG198_house_trashy | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 0.6s | Thm 6.7s | Thm* 5.0s |
| winogrande | WG199_boots_disgusting | yes | Thm 2.2s | Thm 1.6s | GaveUp | Thm 1.1s | Thm 13.2s | Thm* 5.6s |
| winogrande | WG200_shirts_fine | yes | Thm 2.8s | Thm 2.0s | GaveUp | Thm 1.3s | Thm 13.6s | Thm* 7.3s |
| winogrande | WG201_joel_always_cold | yes | Thm 2.5s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 17.3s | Thm* 7.3s |
| winogrande | WG202_joseph_never_cold | yes | Thm 2.2s | Thm 2.0s | GaveUp | Thm 1.0s | Thm 16.8s | Thm* 7.1s |
| winogrande | WG203_laura_in_shape | yes | Thm 2.3s | Thm 2.1s | GaveUp | Thm 1.5s | Thm 11.2s | Thm* 8.0s |
| winogrande | WG204_victoria_out_of_shape | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.5s | Thm 10.9s | Thm* 8.1s |
| winogrande | WG205_chairs_more_expensive | yes | Thm 1.1s | Thm 1.1s | GaveUp | Error | Error | Error |
| winogrande | WG206_shoes_cheaper | yes | Thm 1.2s | Thm 1.3s | GaveUp | Error | Error | Error |
| winogrande | WG208_inn_nastier | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 0.7s | Thm 5.7s | Thm* 5.8s |
| winogrande | WG209_sarah_no_knowledge | yes | Thm 1.8s | Thm 1.8s | GaveUp | Thm 0.6s | Thm 7.3s | Thm* 5.8s |
| winogrande | WG210_erin_vast_knowledge | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 0.8s | Thm 6.6s | Thm* 5.9s |
| winogrande | WG211_tire_dirty_inside | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 2.7s | Thm 2.8s | Thm* 6.9s |
| winogrande | WG212_wood_rotten | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 2.7s | Thm 3.8s | Thm* 6.8s |
| winogrande | WG213_jeffrey_rarely_dentist | yes | Thm 2.5s | Thm 2.3s | GaveUp | Thm 1.5s | Thm 19.4s | Thm* 8.9s |
| winogrande | WG214_brian_often_dentist | yes | Thm 2.5s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 25.7s | Thm* 9.5s |
| winogrande | WG215_headphone_closer | yes | Thm 1.9s | Thm 1.6s | GaveUp | Thm 1.1s | Thm 6.1s | Thm* 5.6s |
| winogrande | WG216_clock_farther | yes | Thm 2.0s | Thm 1.8s | GaveUp | Thm 1.1s | Thm 4.9s | Thm* 6.5s |
| winogrande | WG217_dennis_left_after_sunset | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 0.9s | Thm 6.4s | Thm* 7.0s |
| winogrande | WG218_hunter_left_after_sunrise | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 0.7s | Thm 5.8s | Thm* 5.7s |
| winogrande | WG219_steven_had_internet | yes | Thm 1.7s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 6.0s | Thm* 5.0s |
| winogrande | WG220_derrick_no_internet | yes | Thm 1.7s | Thm 1.5s | GaveUp | Thm 0.5s | Thm 5.2s | Thm* 4.2s |
| winogrande | WG221_car_large_gas | yes | Thm 2.3s | Thm 2.2s | GaveUp | Thm 0.9s | Thm 14.4s | Thm* 7.8s |
| winogrande | WG222_truck_small_gas | yes | Thm 1.9s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 14.6s | Thm* 7.7s |
| winogrande | WG223_conserve_water | yes | Thm 2.1s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 9.6s | Thm* 7.6s |
| winogrande | WG224_conserve_food | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.1s | Thm 9.6s | Thm* 7.9s |
| winogrande | WG225_garden_tastes_better | yes | Thm 2.8s | Thm 12.1s | GaveUp | Thm 2.6s | Thm 13.8s | Thm* 7.8s |
| winogrande | WG226_store_tastes_bland | yes | Thm 2.8s | Thm 20.0s | GaveUp | Thm 2.6s | Thm 15.8s | Thm* 16.9s |
| winogrande | WG227_megan_wanted_erase | yes | Thm 2.6s | T/O | GaveUp | Thm 14.0s | Thm 25.3s | T/O |
| winogrande | WG228_jennifer_wanted_keep | yes | Thm 2.6s | Thm 20.2s | GaveUp | Thm 14.3s | Thm 26.0s | Thm* 31.8s |
| winogrande | WG229_boots_too_small | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 10.3s | Thm* 7.5s |
| winogrande | WG230_socks_too_large | yes | Thm 2.1s | Thm 2.2s | GaveUp | Thm 1.6s | Thm 12.4s | Thm* 10.0s |
| winogrande | WG231_carrie_faulty_memory | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 0.5s | Thm 5.6s | Thm* 4.9s |
| winogrande | WG232_laura_sharp_memory | yes | Thm 2.0s | Thm 2.0s | GaveUp | Thm 0.4s | Thm 5.5s | Thm* 5.2s |
| winogrande | WG233_steak_was_bland | yes | Thm 2.7s | Thm 2.6s | GaveUp | Thm 0.9s | Thm 11.7s | Thm* 17.6s |
| winogrande | WG236_patricia_watches_tutorials_but | yes | Thm 1.8s | Thm 1.7s | Thm* 1.6s | Thm 0.4s | Thm 6.5s | Thm* 4.8s |
| winogrande | WG238_carrie_explained_lonely | yes | Thm 1.8s | Thm 2.3s | GaveUp | Thm 0.4s | Thm 9.6s | Thm* 5.2s |
| winogrande | WG239_elena_got_f | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.3s | Thm 10.2s | Thm* 7.1s |
| winogrande | WG240_tanya_got_a | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 10.6s | Thm* 7.6s |
