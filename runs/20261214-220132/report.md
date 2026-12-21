# TQ batch report 20261214-220132

Started 2026-12-14 22:01, finished 2026-12-15 04:45; budget 6h45m, used 6h44m.  721 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: the time budget was spent (6h44m used).

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 721 | 464 | 419 | 4 | 301 | 0 | 0 | 1 |
| E | 721 | 375 | 330 | 1 | 391 | 0 | 0 | 0 |
| SUPr | 721 | 325 | 280 | 280 | 441 | 0 | 0 | 0 |
| cvc5 | 721 | 415 | 371 | 0 | 348 | 0 | 0 | 2 |
| iProver | 721 | 427 | 382 | 0 | 337 | 0 | 0 | 2 |
| Leo-III | 721 | 380 | 335 | 330 | 386 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| spatial | 111 | 106 | 104 | 91 | 105 | 106 | 105 |
| sumo | 193 | 146 | 65 | 140 | 65 | 114 | 68 |
| temporal | 222 | 17 | 13 | 22 | 50 | 13 | 13 |
| winograd | 195 | 195 | 193 | 72 | 195 | 194 | 194 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

256 TQs were proved by no prover, and 16 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 57 | 57 | 48 | 51 | 52 | 52 | 47 |
| proof steps | 11–25 | 274 | 274 | 239 | 171 | 240 | 271 | 239 |
| proof steps | 26–50 | 68 | 68 | 42 | 29 | 44 | 55 | 44 |
| proof steps | 51–100 | 13 | 13 | 1 | 3 | 1 | 2 | 1 |
| proof steps | > 100 | 3 | 3 | 0 | 2 | 0 | 2 | 0 |
| proof steps | unknown (cvc5 core only) | 34 | 0 | 0 | 8 | 34 | 0 | 0 |
| symbols | 1–5 | 75 | 74 | 61 | 67 | 65 | 70 | 61 |
| symbols | 6–10 | 218 | 213 | 188 | 145 | 195 | 208 | 188 |
| symbols | 11–20 | 137 | 109 | 78 | 46 | 108 | 97 | 80 |
| symbols | 21–40 | 15 | 15 | 1 | 2 | 1 | 4 | 1 |
| symbols | > 40 | 2 | 2 | 0 | 2 | 0 | 2 | 0 |
| symbols | unknown | 2 | 2 | 2 | 2 | 2 | 1 | 1 |
| higher-order relations | yes | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| higher-order relations | no | 447 | 415 | 330 | 264 | 369 | 382 | 331 |
| numbers | yes | 51 | 17 | 11 | 23 | 50 | 11 | 11 |
| numbers | no | 398 | 398 | 319 | 241 | 321 | 371 | 320 |
| arithmetic | yes | 33 | 5 | 3 | 7 | 32 | 3 | 3 |
| arithmetic | no | 416 | 410 | 327 | 257 | 339 | 379 | 328 |
| all axioms Horn | yes | 269 | 235 | 176 | 217 | 214 | 219 | 175 |
| all axioms Horn | no | 180 | 180 | 154 | 47 | 157 | 163 | 156 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 413 | 27 | 8 | 0 | 21 | 5 | 236 |
| E | 330 | 18 | 8 | 0 | 11 | 3 | 175 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 371 | - | 8 | 2 | 53 | 34 | 229 |
| iProver | 382 | 17 | 8 | 0 | 13 | 6 | 217 |
| Leo-III | 5 | 4 | 1 | 0 | 5 | 3 | 5 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–1000 | 56 | 44 | 3 | 32 | 3 | 20 | 3 |
| 1001–10000 | 82 | 65 | 36 | 67 | 36 | 65 | 36 |
| 10001–20000 | 504 | 288 | 280 | 177 | 320 | 283 | 282 |
| 20001–50000 | 32 | 32 | 32 | 11 | 32 | 32 | 32 |
| > 50000 | 47 | 35 | 24 | 38 | 24 | 27 | 27 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–500 | 56 | 44 | 3 | 32 | 3 | 20 | 3 |
| 501–2000 | 82 | 65 | 36 | 67 | 36 | 65 | 36 |
| 2001–5000 | 533 | 317 | 309 | 188 | 349 | 312 | 311 |
| 5001–10000 | 3 | 3 | 3 | 0 | 3 | 3 | 3 |
| > 10000 | 47 | 35 | 24 | 38 | 24 | 27 | 27 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 5 | 9 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 9 | 15 | 3 | 2 | 0 | 2 | 0 | 2 | 0 |
| ZoneRepairPolicy.kif | 15 | 16 | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| NetworkRelations.kif | 23 | 15 | 5 | 3 | 0 | 3 | 0 | 3 | 0 |
| tinySUMO.kif + tinyHOL.kif | 374 | 155 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 616 | 202 | 42 | 38 | 3 | 27 | 3 | 14 | 3 |
| COLREG.kif + modals.kif | 678 | 237 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Transportation.kif | 1476 | 761 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 81 | 64 | 36 | 66 | 36 | 64 | 36 |
| Merge + MILO | 15910 | 3753 | 65 | 57 | 57 | 50 | 56 | 57 | 57 |
| Merge + MILO + background.kif | 15932 | 3753 | 14 | 14 | 14 | 13 | 14 | 14 | 14 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 6 | 6 | 5 | 4 | 6 | 6 | 5 |
| Merge + MILO + Objects.kif | 16153 | 3790 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 137 | 14 | 13 | 11 | 31 | 13 | 13 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 81 | 3 | 0 | 10 | 18 | 0 | 0 |
| Merge + MILO + Food.kif | 17230 | 4135 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 17409 | 4137 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 17473 | 4172 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 17495 | 4172 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 4 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif | 18900 | 4499 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 124 | 124 | 122 | 44 | 124 | 123 | 123 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 19112 | 4244 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Geography.kif | 19143 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 19165 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 19199 | 4263 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 19574 | 4353 | 3 | 3 | 3 | 0 | 3 | 3 | 3 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 19587 | 4381 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 20 | 20 | 20 | 8 | 20 | 20 | 20 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 10 | 10 | 10 | 6 | 10 | 10 | 10 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 20276 | 4598 | 7 | 7 | 7 | 3 | 7 | 7 | 7 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 20352 | 4528 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 20398 | 4904 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 6 | 6 | 6 | 3 | 6 | 6 | 6 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 20626 | 4576 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + QoSontology.kif + 2 more | 20842 | 4661 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + HouseholdAppliances.kif + 2 more | 20894 | 4722 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 21082 | 4560 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 21123 | 4838 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + FinancialOntology.kif + 2 more | 21248 | 4762 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 21279 | 4884 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 21420 | 5232 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 22740 | 5562 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 47 | 35 | 24 | 38 | 24 | 27 | 27 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NetworkZones.kif | 9 | 5 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 15 | 9 | 3 | 2 | 0 | 2 | 0 | 2 | 0 |
| NetworkRelations.kif | 15 | 23 | 5 | 3 | 0 | 3 | 0 | 3 | 0 |
| ZoneRepairPolicy.kif | 16 | 15 | 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| tinySUMO.kif + tinyHOL.kif | 155 | 374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| COLREG.kif | 202 | 616 | 42 | 38 | 3 | 27 | 3 | 14 | 3 |
| COLREG.kif + modals.kif | 237 | 678 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 81 | 64 | 36 | 66 | 36 | 64 | 36 |
| Transportation.kif | 761 | 1476 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| Merge + MILO | 3753 | 15910 | 65 | 57 | 57 | 50 | 56 | 57 | 57 |
| Merge + MILO + background.kif | 3753 | 15932 | 14 | 14 | 14 | 13 | 14 | 14 | 14 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 6 | 6 | 5 | 4 | 6 | 6 | 5 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 137 | 14 | 13 | 11 | 31 | 13 | 13 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 81 | 3 | 0 | 10 | 18 | 0 | 0 |
| Merge + MILO + Objects.kif | 3790 | 16153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Food.kif | 4135 | 17230 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 4137 | 17409 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 4172 | 17473 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 4172 | 17495 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 124 | 124 | 122 | 44 | 124 | 123 | 123 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 4244 | 19112 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 4263 | 19199 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 4353 | 19574 | 3 | 3 | 3 | 0 | 3 | 3 | 3 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 4381 | 19587 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 4 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 10 | 10 | 10 | 6 | 10 | 10 | 10 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 20 | 20 | 20 | 8 | 20 | 20 | 20 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 4 | 4 | 4 | 0 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif | 4499 | 18900 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Weather.kif + 2 more | 4528 | 20352 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 4534 | 19143 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 4534 | 19165 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 4560 | 21082 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 4576 | 20626 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 4598 | 20276 | 7 | 7 | 7 | 3 | 7 | 7 | 7 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 6 | 6 | 6 | 3 | 6 | 6 | 6 |
| Merge + MILO + emotion.kif + QoSontology.kif + 2 more | 4661 | 20842 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + HouseholdAppliances.kif + 2 more | 4722 | 20894 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + FinancialOntology.kif + 2 more | 4762 | 21248 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + QoSontology.kif + Food.kif + 2 more | 4838 | 21123 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 4884 | 21279 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 4904 | 20398 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 5232 | 21420 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 5562 | 22740 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 47 | 35 | 24 | 38 | 24 | 27 | 27 |

## TQs whose own assertions contradict the knowledge base

A prover found the TQ's assertions inconsistent with the KB without using the conjecture.  This does not halt the run: it is intended in tests of inconsistency detection (e.g. TQG2), but otherwise means the test, or the KB axioms it meets, need a look.  The TQ assertions each proof used:

- `sumo/TQG51b` (cvc5): `(domain maximumPayloadCapacity 2 MassMeasure)`
- `sumo/TQG2` (cvc5): `(mother Entity2-1 Entity2-2)`; `(father Entity2-1 Entity2-2)`
- `sumo/TQG2` (iProver): `(mother Entity2-1 Entity2-2)`; `(father Entity2-1 Entity2-2)`
- `sumo/ROE52b_target_and_incidental_contradictory` (Vampire (embedded)): `(instance A1 Attack)`; `(incidentalEffectOn A1 D1 Bldg1)`; `(targetInAttack A1 Bldg1)`
- `sumo/ROE52b_target_and_incidental_contradictory` (iProver): `(instance A1 Attack)`; `(incidentalEffectOn A1 D1 Bldg1)`; `(targetInAttack A1 Bldg1)`

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| spatial | H1_scene_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | H2_two_openings_perforation | yes | Thm 1.5s | Thm 1.5s | Thm* 1.4s | Thm 0.7s | Thm 5.9s | Thm* 5.1s |
| spatial | H3_perforation_not_cavity | yes | Thm 1.4s | Thm 1.5s | Thm* 1.4s | Thm 0.9s | Thm 1.3s | Thm* 4.1s |
| spatial | H4_cavity_untouched_from_outside | yes | Thm 2.8s | Thm 2.1s | GaveUp | Thm 1.7s | Thm 5.2s | Thm* 6.2s |
| spatial | H5_hollow_one_opening | yes | Thm 1.5s | Thm 1.6s | Thm* 1.7s | Thm 1.8s | Thm 3.3s | Thm* 5.1s |
| spatial | H6_cavity_has_no_opening | yes | Thm 1.7s | Thm 1.8s | Thm* 1.7s | Thm 0.8s | Thm 1.9s | Thm* 4.5s |
| spatial | L1_water_below_air | yes | Thm 14.9s | T/O | GaveUp | Thm 13.5s | Thm 5.4s | Thm* 34.0s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 3.5s | Thm 14.5s | Thm* 1.9s | Thm 3.1s | Thm 7.2s | Thm* 15.8s |
| spatial | L4_liquid_not_above_open_mouth | yes | Thm 1.9s | T/O | GaveUp | Thm 2.8s | Thm 18.0s | T/O |
| spatial | L5_layers_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP001_book_on_table | yes | Thm 1.9s | Thm 1.8s | Thm* 1.7s | Thm 0.7s | Thm 1.1s | Thm* 4.7s |
| spatial | SP002_candle_above_table | yes | Thm 1.4s | Thm 1.5s | Thm* 1.2s | Thm 0.5s | Thm 1.0s | Thm* 3.9s |
| spatial | SP003_three_shelves | yes | Thm 2.2s | Thm 2.2s | Thm* 1.9s | Thm 2.1s | Thm 3.1s | Thm* 7.2s |
| spatial | SP004_dog_under_table | yes | Thm 1.6s | Thm 1.7s | Thm* 1.5s | Thm 0.7s | Thm 1.2s | Thm* 4.6s |
| spatial | SP005_stacked_books | yes | Thm 1.8s | Thm 1.6s | Thm* 1.5s | Thm 1.5s | Thm 2.2s | Thm* 5.8s |
| spatial | SP006_mug_on_coaster | yes | Thm 2.1s | Thm 2.0s | Thm* 2.1s | Thm 2.1s | Thm 2.9s | Thm* 9.9s |
| spatial | SP007_plane_above_cloud | yes | Thm 1.9s | Thm 2.2s | Thm* 1.8s | Thm 2.0s | Thm 3.2s | Thm* 6.6s |
| spatial | SP008_bunk_bed | yes | Thm 1.6s | Thm 2.2s | GaveUp | Thm 12.4s | Thm 3.5s | Thm* 7.5s |
| spatial | SP009_mattress_on_frame | yes | Thm 1.9s | Thm 6.4s | Thm* 1.5s | Thm 2.6s | Thm 2.5s | Thm* 14.0s |
| spatial | SP010_falling_apple | yes | Thm 2.5s | Thm 2.3s | Thm* 2.1s | Thm 1.8s | Thm 3.1s | Thm* 7.4s |
| spatial | SP011_vase_on_shelf_above_desk | yes | Thm 2.4s | Thm 2.1s | Thm* 2.0s | Thm 1.1s | Thm 2.9s | Thm* 15.2s |
| spatial | SP012_fly_above_cake_on_plate | yes | Thm 2.0s | Thm 1.8s | Thm* 1.5s | Thm 0.9s | Thm 2.6s | Thm* 13.0s |
| spatial | SP013_shower_above_floor | yes | Thm 1.6s | Thm 1.7s | Thm* 1.6s | Thm 1.0s | Thm 1.6s | Thm* 4.8s |
| spatial | SP014_hammock_above_ground | yes | Thm 1.2s | Thm 1.4s | Thm* 1.4s | Thm 0.5s | Thm 0.8s | Thm* 3.7s |
| spatial | SP015_attic_above_basement | yes | Thm 2.5s | Thm 1.5s | Thm* 1.4s | Thm 1.5s | Thm 2.4s | Thm* 13.1s |
| spatial | SP016_fork_left_of_plate | yes | Thm 1.7s | Thm 1.5s | Thm* 1.7s | Thm 0.8s | Thm 2.1s | Thm* 5.1s |
| spatial | SP017_knife_right_of_plate | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 1.5s | Thm 2.7s | Thm* 6.1s |
| spatial | SP018_books_in_a_row | yes | Thm 2.1s | Thm 2.2s | Thm* 2.2s | Thm 2.2s | Thm 3.3s | Thm* 11.0s |
| spatial | SP019_plate_between_fork_and_knife | yes | Thm 1.5s | Thm 1.7s | Thm* 1.5s | Thm 0.8s | Thm 2.4s | Thm* 5.2s |
| spatial | SP020_between_is_symmetric | yes | Thm 1.5s | Thm 1.6s | Thm* 1.3s | Thm 0.6s | Thm 0.9s | Thm* 4.0s |
| spatial | SP021_left_is_antisymmetric | yes | Thm 1.9s | Thm 1.9s | Thm* 1.8s | Thm 1.1s | Thm 1.6s | Thm* 4.9s |
| spatial | SP022_not_both_left_and_right | yes | Thm 1.9s | Thm 2.1s | Thm* 1.8s | Thm 0.9s | Thm 1.2s | Thm* 5.1s |
| spatial | SP023_right_of_and_left_of | yes | Thm 1.7s | Thm 1.7s | Thm* 1.5s | Thm 0.9s | Thm 1.2s | Thm* 12.1s |
| spatial | SP024_middle_floor_between | yes | Thm 1.9s | Thm 1.8s | Thm* 1.7s | Thm 1.3s | Thm 2.5s | Thm* 5.8s |
| spatial | SP025_cars_in_a_queue | yes | Thm 1.8s | Thm 1.8s | Thm* 1.6s | Thm 1.1s | Thm 2.7s | Thm* 12.7s |
| spatial | SP026_north_and_south | yes | Thm 1.5s | Thm 1.6s | Thm* 1.3s | Thm 0.5s | Thm 1.0s | Thm* 3.9s |
| spatial | SP027_east_and_west | yes | Thm 1.4s | Thm 1.6s | Thm* 1.6s | Thm 1.5s | Thm 2.3s | Thm* 5.5s |
| spatial | SP028_three_towns_north | yes | Thm 1.7s | Thm 1.8s | Thm* 1.5s | Thm 0.8s | Thm 2.0s | Thm* 11.9s |
| spatial | SP029_north_is_transitive | yes | Thm 1.7s | Thm 1.9s | Thm* 1.7s | Thm 1.1s | Thm 1.7s | Thm* 5.6s |
| spatial | SP030_south_to_north | yes | Thm 1.5s | Thm 1.9s | Thm* 1.5s | Thm 1.2s | Thm 2.1s | Thm* 5.9s |
| spatial | SP031_west_chain | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP032_pole_vertical_not_horizontal | yes | GaveUp | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP033_near_houses_not_touching | yes | Thm 1.6s | Thm 1.8s | Thm* 1.8s | Thm 0.7s | Thm 1.2s | Thm* 4.1s |
| spatial | SP034_blanket_covers_bed | yes | Thm 2.1s | Thm 2.3s | Thm* 1.9s | Thm 2.0s | Thm 3.7s | Thm* 7.9s |
| spatial | SP035_adjacent_not_touching_is_near | yes | Thm 1.3s | Thm 1.4s | Thm* 1.3s | Thm 0.5s | Thm 1.4s | Thm* 3.7s |
| spatial | SP036_painting_meets_door | yes | Thm 1.7s | Thm 2.0s | Thm* 1.7s | Thm 1.8s | Thm 2.7s | Thm* 6.2s |
| spatial | SP037_connected_not_overlapping_meets | yes | Thm 1.5s | Thm 1.7s | Thm* 1.3s | Thm 0.5s | Thm 1.7s | Thm* 4.6s |
| spatial | SP038_meeting_is_not_overlapping | yes | Thm 1.7s | Thm 1.6s | Thm* 1.6s | Thm 1.6s | Thm 2.5s | Thm* 6.1s |
| spatial | SP039_shared_wall_overlap | yes | Thm 1.4s | Thm 1.5s | Thm* 1.4s | Thm 0.9s | Thm 1.0s | Thm* 4.1s |
| spatial | SP040_bridge_connects_banks | yes | Thm 2.1s | Thm 7.9s | Thm* 1.6s | Thm 12.3s | Thm 4.6s | Thm* 7.6s |
| spatial | SP041_painting_on_fridge | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 12.6s | Thm 4.2s | Thm* 9.7s |
| spatial | SP042_garden_beside_house | yes | Thm 1.2s | Thm 1.5s | Thm* 1.4s | Thm 0.6s | Thm 1.0s | Thm* 4.2s |
| spatial | SP043_box_surrounded_by_cloth | yes | Thm 1.9s | Thm 1.8s | Thm* 1.8s | Thm 1.7s | Thm 3.2s | Thm* 7.7s |
| spatial | SP044_shore_meets_water | yes | Thm 1.6s | Thm 1.9s | Thm* 1.6s | Thm 1.7s | Thm 2.7s | Thm* 6.2s |
| spatial | SP045_island_neighbor_not_land | yes | Thm 2.8s | Thm 2.2s | Thm* 1.9s | Thm 2.1s | Thm 5.5s | Thm* 8.3s |
| spatial | SP046_ball_in_box | yes | Thm 2.5s | Thm 5.6s | GaveUp | Thm 14.2s | Thm 3.1s | Thm* 14.0s |
| spatial | SP047_apple_in_bag_in_box | yes | Thm 3.6s | Thm 17.5s | GaveUp | Thm 28.3s | Thm 9.8s | Thm* 16.7s |
| spatial | SP048_box_has_a_hole | yes | Thm 1.6s | Thm 1.7s | Thm* 1.7s | Thm 1.1s | Thm 2.7s | Thm* 5.7s |
| spatial | SP049_bird_in_cave | yes | Thm 1.7s | Thm 1.9s | Thm* 1.8s | Thm 1.0s | Thm 2.7s | Thm* 7.0s |
| spatial | SP050_wheel_of_toy_in_box | yes | Thm 5.2s | Thm 3.8s | GaveUp | Thm 13.5s | Thm 3.7s | Thm* 9.7s |
| spatial | SP051_backpack_bigger_than_book | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP052_truck_box_pencil_size | yes | Thm 2.4s | Thm 2.4s | Thm* 1.9s | Thm 2.8s | Thm 2.4s | Thm* 9.6s |
| spatial | SP053_one_car_per_bay | yes | Thm 1.8s | Thm 1.8s | GaveUp | Thm 1.7s | Thm 2.9s | Thm* 7.9s |
| spatial | SP054_key_in_coat_pocket | yes | Thm 2.4s | Thm 4.9s | GaveUp | Thm 13.4s | Thm 4.1s | Thm* 10.7s |
| spatial | SP055_cow_outside_paddock | yes | Thm 1.7s | Thm 1.7s | Thm* 1.8s | Thm 1.2s | Thm 4.3s | Thm* 5.9s |
| spatial | SP056_fish_inside_lake | yes | Thm 1.9s | Thm 2.1s | Thm* 1.9s | Thm 1.2s | Thm 2.6s | Thm* 6.1s |
| spatial | SP057_nested_regions_inside | yes | Thm 1.6s | Thm 2.0s | Thm* 1.5s | Thm 0.8s | Thm 1.9s | Thm* 6.7s |
| spatial | SP058_inside_has_interior_part | yes | Thm 1.5s | Thm 1.6s | Thm* 1.3s | Thm 1.4s | Thm 2.5s | Thm* 5.6s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 1.4s | Thm 2.7s | Thm* 5.7s |
| spatial | SP060_hole_does_not_overlap_host | yes | Thm 1.3s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.9s | Thm* 3.9s |
| spatial | SP061_hole_connected_to_host | yes | Thm 1.5s | Thm 1.8s | Thm* 1.6s | Thm 1.8s | Thm 2.7s | Thm* 6.4s |
| spatial | SP062_hole_in_principal_host | yes | Thm 1.6s | Thm 1.9s | Thm* 1.7s | Thm 0.7s | Thm 1.9s | Thm* 4.9s |
| spatial | SP063_handle_part_of_host | yes | Thm 1.6s | Thm 1.7s | Thm* 1.5s | Thm 0.9s | Thm 1.7s | Thm* 4.9s |
| spatial | SP064_holes_in_cheese | yes | Thm 1.3s | Thm 1.3s | Thm* 1.4s | Thm 0.4s | Thm 0.2s | Thm* 3.5s |
| spatial | SP065_cork_tip_fills_neck | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.7s | Thm 2.3s | Thm* 6.7s |
| spatial | SP066_plug_fills_drain | yes | Thm 1.8s | Thm 1.9s | Thm* 1.6s | Thm 0.9s | Thm 2.7s | Thm* 6.8s |
| spatial | SP067_soup_in_bowl | yes | Thm 2.1s | Thm 2.0s | Thm* 1.6s | Thm 1.0s | Thm 3.5s | Thm* 8.5s |
| spatial | SP068_nail_completely_fills_hole | yes | Thm 1.7s | Thm 1.5s | Thm* 1.5s | Thm 0.7s | Thm 2.3s | Thm* 5.0s |
| spatial | SP069_filler_touch_reaches_hole | yes | Thm 1.6s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 1.9s | Thm* 5.1s |
| spatial | SP070_lake_water_fills_basin | yes | Thm 1.9s | Thm 1.9s | Thm* 1.8s | Thm 16.1s | Thm 4.0s | Thm* 6.5s |
| spatial | SP071_crater_has_host | yes | Thm 1.7s | Thm 1.9s | Thm* 1.7s | Thm 1.5s | Thm 2.8s | Thm* 6.0s |
| spatial | SP072_nail_penetrates_board | yes | Thm 1.4s | Thm 1.7s | Thm* 1.5s | Thm 0.7s | Thm 1.7s | Thm* 4.5s |
| spatial | SP073_coin_inside_piggy_bank | yes | Thm 1.2s | Thm 1.7s | Thm* 1.4s | Thm 0.4s | Thm 1.1s | Thm* 3.7s |
| spatial | SP074_key_in_keyhole | yes | Thm 1.6s | Thm 1.6s | Thm* 1.2s | Thm 0.7s | Thm 2.1s | Thm* 5.4s |
| spatial | SP075_tunnel_holes_overlap | yes | Thm 2.4s | Thm 2.4s | Thm* 1.8s | Thm 1.9s | Thm 5.2s | Thm* 8.6s |
| spatial | SP076_water_in_glass | yes | Thm 2.8s | Thm 2.1s | Thm* 1.9s | Thm 1.7s | Thm 4.4s | Thm* 15.4s |
| spatial | SP077_sand_is_not_corpuscular | yes | Thm 2.1s | Thm 2.1s | Thm* 1.6s | Thm 12.5s | Thm 16.0s | Thm* 10.0s |
| spatial | SP078_coffee_in_cup_on_saucer | yes | Thm 2.4s | Thm 10.0s | GaveUp | Thm 14.0s | Thm 3.7s | Thm* 9.6s |
| spatial | SP079_sand_bucket_size | yes | Thm 1.9s | Thm 2.1s | Thm* 1.8s | Thm 1.2s | Thm 2.6s | Thm* 5.5s |
| spatial | SP080_honey_jar | yes | Thm 2.0s | Thm 1.8s | Thm* 1.9s | Thm 1.2s | Thm 3.0s | Thm* 7.2s |
| spatial | SP081_milk_partly_fills_glass | yes | Thm 1.9s | Thm 1.9s | Thm* 1.8s | Thm 1.0s | Thm 2.5s | Thm* 5.3s |
| spatial | SP082_oil_on_water | yes | Thm 1.5s | Thm 2.0s | Thm* 1.6s | Thm 15.2s | Thm 2.8s | Thm* 13.3s |
| spatial | SP083_smoke_above_candle | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 0.8s | Thm 2.0s | Thm* 5.0s |
| spatial | SP084_air_in_ball | yes | Thm 2.1s | Thm 1.7s | Thm* 1.6s | Thm 0.9s | Thm 2.6s | Thm* 5.6s |
| spatial | SP085_mud_on_boot | yes | Thm 1.3s | Thm 1.3s | Thm* 1.3s | Thm 0.6s | Thm 0.9s | Thm* 3.9s |
| spatial | SP086_label_below_lid | yes | Thm 1.7s | Thm 3.9s | Thm* 1.3s | Thm 0.8s | Thm 2.4s | Thm* 9.9s |
| spatial | SP087_cap_above_bottle_bottom | yes | Thm 1.7s | Thm 5.9s | Thm* 1.7s | Thm 0.7s | Thm 2.8s | Thm* 11.8s |
| spatial | SP088_paint_part_of_surface | yes | Thm 1.3s | Thm 1.5s | Thm* 1.4s | Thm 0.7s | Thm 1.6s | Thm* 7.3s |
| spatial | SP089_shell_not_interior | yes | Thm 1.4s | Thm 1.8s | Thm* 1.7s | Thm 1.5s | Thm 1.8s | Thm* 5.0s |
| spatial | SP090_seed_and_wax | yes | Thm 2.0s | Thm 1.9s | Thm* 1.7s | Thm 1.8s | Thm 4.5s | Thm* 7.4s |
| spatial | SP091_book_meets_tabletop | yes | Thm 1.5s | Thm 1.6s | Thm* 1.4s | Thm 0.6s | Thm 1.4s | Thm* 4.6s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 3.4s | Thm 2.3s | Thm* 1.7s | T/O | Thm 6.5s | Thm* 14.6s |
| spatial | SP093_lid_has_container | yes | Thm 1.8s | Thm 1.9s | Thm* 1.9s | Thm 1.7s | Thm 1.9s | Thm* 4.9s |
| spatial | SP094_elephant_horse_dog | yes | Thm 2.1s | Thm 1.9s | Thm* 1.8s | Thm 1.0s | Thm 2.0s | Thm* 7.5s |
| spatial | SP095_mouse_smaller_than_cat | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP096_size_is_asymmetric | yes | Thm 1.5s | Thm 1.8s | Thm* 1.5s | Thm 1.7s | Thm 1.8s | Thm* 5.7s |
| spatial | SP097_box_ball_marble | yes | Thm 1.9s | Thm 1.7s | Thm* 1.3s | Thm 2.8s | Thm 2.8s | Thm* 8.2s |
| spatial | SP098_desk_scene | yes | Thm 1.6s | Thm 1.9s | Thm* 1.6s | Thm 2.2s | Thm 1.7s | Thm* 6.0s |
| spatial | SP099_milk_in_carton_in_fridge | yes | Thm 3.2s | Thm 17.7s | GaveUp | Thm 26.6s | Thm 7.0s | Thm* 16.2s |
| spatial | SP100_tray_carries_glass | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 0.6s | Thm 2.3s | Thm* 6.9s |
| sumo | Astronomy_2 | yes | T/O | T/O | CSat | T/O | CSat | T/O |
| sumo | Astronomy_3 | yes | CSat | T/O | GaveUp | T/O | T/O | T/O |
| sumo | Astronomy_5 | yes | CSat | CSat | GaveUp | CSat | CSat | T/O |
| sumo | COLREG_D11_CQ1_cpatWithinExtremisThresh_MCB_LKC | yes | Thm 1.4s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_D12_CQ1_giveWayVessel_MCB_LKC | yes | Thm 1.4s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_D18_CQ2_presumedOvertakingDuty_LKC_MCB | yes | Thm 0.9s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_D1_CQ3_overtakingDuty_LKC_MCB | yes | Thm 0.7s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_D2_CQ1_not_overtakingSituation_LKC_MCB | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D2_CQ4_standOnVessel_MCB_LKC | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D2_CQ5_not_crossingSituation_MCB_LKC | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D3_CQ1_not_pastAndClear_LKC_MCB | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D3_CQ2_overtakingDuty_LKC_MCB | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D6_CQ3_overtakingDuty_LKC_MCB | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D8_CQ1_overtakingDuty_LKC_MCB | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_D9_CQ3_not_cpatWithinActionThresh_MCB_LKC | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_Deontic_1_prohibition_passes_to_subclass | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Deontic_3_disjoint_class_prohibited | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_H2_LINK2_not_overtakingDuty_MCB_LKC | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_LINK3_headOnSituation_MCB_LKC | yes | Thm 0.7s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_LINK4_giveWayVessel_MCB_LKC | yes | Thm 0.8s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_LINK7_obligatoryNextAction_LKC_MCB_PassPortToPort | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_STEP2_reciprocalCourse_MCB_LKC | yes | T/O | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_H2_STEP3_showingStarboardAspect_LKC_MCB | yes | T/O | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_Rule13_1_overtaking_vessel_gives_way | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule13_4_overtaking_vessel_action_due | yes | Thm 0.9s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule15_1_crossing_ahead_prohibited | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule15_3_circumstances_not_stated_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | COLREG_Rule16_1_action_due_maneuver_obligatory | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule16_4_action_not_due_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | COLREG_Rule16_5_assessment_without_source_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | COLREG_Rule17_1_stand_on_keeps_course_and_speed | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule17_4_stand_on_may_act | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule17_5_stand_on_may_also_hold_on | yes | Thm 1.2s | GaveUp | Thm* 1.0s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_Rule17_8_stand_on_shall_act_holding_on_prohibited | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule17_9_not_to_port_in_a_crossing | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_S1_1_LINK2_not_overtakingDuty_MCB_LKC | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_1_LINK3_crossingSituation_MCB_LKC | yes | Thm 0.6s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_1_LINK5_standOnVessel_LKC_MCB | yes | Thm 0.8s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_1_STEP4_not_reciprocalCourse_MCB_LKC | yes | T/O | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_1_STEP5_not_overtakingDuty_LKC_MCB | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_S1_3_CQ2_showingPortAspect_LKC_MCB | yes | T/O | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S2_5_CQ1_not_overtakingSituation_LKC_MCB | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | COLREG_S2_5_CQ3_not_riskOfCollision_MCB_LKC | yes | Thm 0.8s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_S5_1_CQ6_avoidImpedingSafePassage_LKC_MCB | yes | Thm 0.7s | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S7_1_CQ2_holdsObligation_CaptLKC_SIGNAL | yes | Error | GaveUp | CSat | GaveUp | Unknown | TypeError |
| sumo | COLREG_S7_2_CQ1_attribute_LKC_PowerDrivenVessel | yes | Thm 0.7s | GaveUp | Thm* 0.6s | GaveUp | Unknown | TypeError |
| sumo | Communications_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | GymEquipment_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | M01_necessity_implies_truth | yes | T/O | T/O | GaveUp | T/O | T/O | Hang |
| sumo | M02_possibility_not_truth | no | T/O | T/O | GaveUp | T/O | T/O | Hang |
| sumo | M03_knowledge_is_factive | yes | T/O | T/O | GaveUp | T/O | T/O | Hang |
| sumo | M06_obligation_implies_permission | yes | T/O | T/O | Thm* 1.8s | T/O | T/O | T/O |
| sumo | M09_knowledge_closed_under_known_rules | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | M12_likely_negation_not_likely | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | M15_likely_does_not_aggregate | no | T/O | T/O | T/O | T/O | T/O | T/O |
| sumo | M16_likely_is_monotone | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | NUM1 | yes | Thm 3.3s | Thm 3.3s | Thm* 2.9s | Thm 0.0s | Unknown | SyntaxError |
| sumo | NET02_proper_network_part | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.1s | TypeError |
| sumo | NET03_asymmetric_subnetwork | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s | TypeError |
| sumo | NET04_network_argument_types | yes | T/O | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | NET05_component_in_containing_network | yes | T/O | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | NET06_immediate_network_consequences | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s | TypeError |
| sumo | NZ01_zone_has_containing_network | yes | CSat | CSat | CSat | CSat | CSat | T/O |
| sumo | NZ02_member_of_inner_is_member_of_outer | yes | CSat | CSat | CSat | CSat | CSat | GaveUp |
| sumo | PIP02_wrong_host | no | CSat | CSat | CSat | T/O | T/O | T/O |
| sumo | PIP03_unnamed_prerequisite | yes | CSat | CSat | CSat | T/O | T/O | T/O |
| sumo | ROE01_prohibition | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.5s | TypeError |
| sumo | ROE09_closure_guard_permissible | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE101_series52_potential_conflict_flag | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE104_series63e_fcr_toward_element_prohibited | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE105n_series63e_other_element_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE106n_series63e_not_other_illumination_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE108_series63_restrictive_default | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE10_closure_conflict_detected | yes | Thm 0.7s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE111n_series52e_takeoff_from_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE113_series52e_part_over_area_authorized | yes | Thm 0.9s | GaveUp | CSat | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE114n_series52e_whole_flight_partly_over_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE117n_series92f_mine_brought_into_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE119_series52a_takeoff_from_area_prohibited | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE121n_template_without_role_authorizes_nothing_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE123n_series52e_part_of_area_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE125n_series63f_element_not_illuminated_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE130_series60e_63a_conflict | yes | CSat | GaveUp | Thm* 0.8s | GaveUp | CSat | TypeError |
| sumo | ROE133n_series92f_not_clearance_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE135_series92_restrictive_default | yes | Thm 0.9s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE137_series93b_compliant_boarding_authorized | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Thm 0.8s | TypeError |
| sumo | ROE13_series10_nondeadly | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 1.0s | TypeError |
| sumo | ROE141_series93_93a_93b_conflict | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 1.1s | TypeError |
| sumo | ROE142_series93_restrictive_default | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE143n_series20c_force_for_other_mission_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE147n_complete_pair_not_potential_conflict_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE148n_prohibition_without_role_reaches_nothing_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE149n_series25g_person_as_agent_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE17_selfdefense_categories_separate | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE18_series60_warning_authorized | yes | Thm 0.9s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE20_series60_subsumption | yes | Thm 0.8s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.9s | TypeError |
| sumo | ROE22_series61_nondamaging | yes | Thm 0.7s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE24_series61_prohibited | yes | CSat | GaveUp | Thm* 0.8s | GaveUp | CSat | TypeError |
| sumo | ROE29_selfdefense_default_overlap | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 1.2s | TypeError |
| sumo | ROE32n_means_gate_not_met_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE35_purpose_and_means | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Thm 1.5s | TypeError |
| sumo | ROE38_only_means_series_conflict | yes | Thm 0.9s | GaveUp | Thm* 0.8s | GaveUp | Thm 1.0s | TypeError |
| sumo | ROE40_autonomous_warning_shot | yes | CSat | GaveUp | Thm* 0.7s | GaveUp | CSat | TypeError |
| sumo | ROE42_disabling_fire_before_firing | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE45_sanity_content_bearing_contradiction | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE46b_limitation_direct_clearance_unchecked | yes | Thm 0.9s | GaveUp | CSat | GaveUp | Thm 1.5s | TypeError |
| sumo | ROE47m_series61f_not_response_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE48_series61e_type_authorized | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE49c_response_requires_harassment | yes | CSat | GaveUp | Thm* 0.7s | GaveUp | CSat | TypeError |
| sumo | ROE50_rule4c_entity_measure_isolation_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE51a_dual_type_system_no_contradiction_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE51d_aws_manual_use_still_series84 | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE52_incidental_effect_not_target | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.2s | TypeError |
| sumo | ROE52b_target_and_incidental_contradictory | yes | TQ-CONTRA | GaveUp | GaveUp | GaveUp | TQ-CONTRA | TypeError |
| sumo | ROE54_article5_process_by_nato_member | yes | Thm 0.7s | GaveUp | Thm* 0.8s | GaveUp | Thm 1.0s | TypeError |
| sumo | ROE54b_article5_process_no_automatic_force_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE55_shadowing_is_surveillance | yes | CSat | GaveUp | Thm* 0.9s | GaveUp | CSat | TypeError |
| sumo | ROE56_request_gives_no_authorization_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE57_approval_is_content | yes | CSat | GaveUp | Thm* 1.0s | GaveUp | CSat | TypeError |
| sumo | ROE57c_denied_measure_not_approved_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE59_weapons_tight_no_pid_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE59b_weapons_safe_no_order_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE60a_roe_is_not_process | yes | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE60b_request_contains_roe | yes | Thm 1.1s | GaveUp | Thm* 1.0s | GaveUp | Thm 1.4s | TypeError |
| sumo | ROE60c_dormant_roe_in_authorization | yes | Thm 0.7s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.9s | TypeError |
| sumo | ROE60e_roe_has_policy_owner | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE63_guided_bomb_consistent_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE64_detention_ends_before_infinity | yes | CSat | GaveUp | CSat | GaveUp | Sat | TypeError |
| sumo | ROE64b_confining_may_be_unbounded | no | CSat | GaveUp | CSat | GaveUp | Sat | TypeError |
| sumo | ROE66b_authorization_without_request_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE67b_ship_target_not_state_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE67c_armed_attack_has_target | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.2s | TypeError |
| sumo | ROE77_series62_measure_conflict | yes | Thm 0.9s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE81n_series25a_other_person_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE85n_series25e_deadly_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE87n_series25f_other_person_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE88n_series25_measure_not_in_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE89_series25_restrictive_default | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE90_series25f_subsumes_25e | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 1.0s | TypeError |
| sumo | ROE96_series52f_reconnaissance_authorized | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE97n_series52f_not_other_surveillance_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE01_prohibition | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE04_restrictive_default | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE05_subsumption | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE08_disabling_fire | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE09_closure_guard_permissible | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE10_closure_conflict_detected | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | RZ01_repair_context_established | yes | Thm 0.5s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s | TypeError |
| sumo | RZ02_repair_context_has_witness | yes | Thm 0.5s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | RZ03_inner_repair_has_outer_context | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | SP01 | yes | Thm 5.6s | Thm 6.1s | Thm* 5.7s | Thm 0.5s | Thm 1.4s | Thm* 8.2s |
| sumo | SP03 | yes | Thm 7.1s | Thm 6.2s | Thm* 6.6s | Thm 1.3s | Thm 1.4s | Thm* 8.4s |
| sumo | SP26 | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.7s | TypeError |
| sumo | TQC2 | yes | Thm* 5.6s | GaveUp | Thm* 5.3s | GaveUp | Unknown | Thm* 5.5s |
| sumo | TQC2b | yes | Thm* 9.9s | GaveUp | Thm* 5.7s | GaveUp | Unknown | Thm* 5.9s |
| sumo | TQC2b2 | yes | Thm* 7.3s | GaveUp | Thm* 5.1s | GaveUp | Unknown | Thm* 4.6s |
| sumo | TQC3 | yes | Thm* 13.1s | GaveUp | Thm* 4.9s | GaveUp | Unknown | Thm* 4.7s |
| sumo | TQG1 | yes | CSat | CSat | GaveUp | CSat | CSat | T/O |
| sumo | TQG12 | yes | Thm 5.3s | Thm 5.4s | Thm* 5.0s | Thm 0.5s | Thm 0.9s | Thm* 5.0s |
| sumo | TQG13 | yes | Thm 5.3s | Thm 5.8s | Thm* 5.3s | Thm 0.5s | Thm 0.8s | Thm* 5.4s |
| sumo | TQG17 | yes | Thm 4.9s | Thm 5.0s | Thm* 4.5s | Thm 0.3s | Thm 0.4s | Thm* 3.9s |
| sumo | TQG2 | yes | Thm 5.6s | Thm 5.9s | Thm* 5.1s | TQ-CONTRA | TQ-CONTRA | Thm* 5.2s |
| sumo | TQG20 | yes | Thm 3.5s | Thm* 3.5s | Thm* 3.1s | Thm 0.0s | Thm 0.1s | Thm* 0.9s |
| sumo | TQG21 | yes | Thm 3.5s | GaveUp | Thm* 3.0s | Thm 0.0s | Unknown | Inappropriate |
| sumo | TQG24 | yes | Thm 5.9s | Thm 5.9s | Thm* 5.2s | Thm 2.2s | Thm 1.0s | Thm* 5.1s |
| sumo | TQG26 | yes | Thm 7.0s | Thm 7.1s | Thm* 6.4s | Thm 0.4s | Thm 0.6s | Thm* 6.4s |
| sumo | TQG29 | yes | Thm 5.2s | Thm 5.2s | Thm* 5.0s | Thm 0.3s | Thm 0.2s | Thm* 4.8s |
| sumo | TQG3 | yes | Thm 5.0s | Thm 5.1s | Thm* 4.8s | Thm 0.3s | Thm 0.4s | Thm* 3.9s |
| sumo | TQG33 | yes | Hang | GaveUp | Thm* 6.0s | Thm 11.2s | T/O | T/O |
| sumo | TQG34 | yes | Thm 4.8s | Thm 4.8s | Thm* 4.4s | Thm 0.3s | Thm 0.1s | Thm* 3.4s |
| sumo | TQG35 | yes | Thm 5.5s | Thm 5.4s | Thm* 4.9s | Thm 0.5s | Thm 0.5s | Thm* 4.6s |
| sumo | TQG39 | yes | Thm 4.3s | GaveUp | Thm* 3.8s | GaveUp | Thm 0.9s | TypeError |
| sumo | TQG3_a | yes | Thm 5.5s | Thm 5.7s | Thm* 5.4s | Thm 0.5s | Thm 1.1s | Thm* 5.6s |
| sumo | TQG3_b | yes | Thm 5.4s | Thm 5.8s | Thm* 5.2s | Thm 1.0s | Thm 1.6s | Thm* 6.6s |
| sumo | TQG44 | yes | Thm 4.4s | GaveUp | Thm* 4.0s | GaveUp | Thm 2.2s | TypeError |
| sumo | TQG45 | yes | Thm 4.0s | GaveUp | Thm* 4.4s | Error | Error | Error |
| sumo | TQG47 | yes | Thm 3.8s | GaveUp | Thm* 3.5s | GaveUp | Thm 0.4s | TypeError |
| sumo | TQG49 | yes | Thm 3.8s | GaveUp | Thm* 3.6s | GaveUp | Thm 0.4s | TypeError |
| sumo | TQG5 | yes | Thm 5.3s | Thm 5.4s | Thm* 4.9s | Thm 1.5s | Thm 0.9s | Thm* 4.0s |
| sumo | TQG51b | no | Hang | GaveUp | GaveUp | TQ-CONTRA | T/O | Inappropriate |
| sumo | TQG6 | yes | Thm 6.3s | Thm 6.3s | Thm* 5.8s | Thm 1.1s | Thm 2.0s | Thm* 5.9s |
| sumo | TQG7 | yes | Thm 5.2s | Thm 5.3s | Thm* 4.9s | Thm 1.1s | Thm 1.0s | Thm* 5.6s |
| sumo | TQG8 | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| sumo | TQM3 | yes | Error | GaveUp | T/O | GaveUp | Unknown | TypeError |
| sumo | TQROW-BUILTIN | yes | CSat | GaveUp | Thm* 5.6s | T/O | T/O | T/O |
| sumo | TQROW_fixedArity | yes | Thm 5.0s | Thm 5.0s | Thm* 4.6s | Thm 0.3s | Thm 0.2s | Thm* 3.7s |
| sumo | ZRP02_unqualified_coagent | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ZRP04_closed_role_requirements_satisfied | yes | Thm 0.5s | GaveUp | GaveUp | GaveUp | Thm 0.1s | TypeError |
| sumo | listTest1 | yes | Thm 5.9s | Thm 6.0s | CSat | Thm 0.4s | Thm 0.3s | Thm* 5.6s |
| sumo | listTest3 | yes | CSat | CSat | Thm* 5.7s | T/O | T/O | T/O |
| sumo | partitionTest1 | yes | Thm 5.8s | Thm 6.0s | Thm* 4.9s | Thm 0.6s | Thm 0.3s | Thm* 6.3s |
| sumo | partitionTest2 | yes | T/O | T/O | Thm* 6.4s | T/O | T/O | T/O |
| sumo | rowVarTest1 | yes | Thm 4.0s | GaveUp | Thm* 3.7s | GaveUp | Thm 0.4s | TypeError |
| temporal | test_1600 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_1776 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_decade_r | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_mix_leap | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_year_r | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_add_week | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_back_M10_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M3_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M4_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M5_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_big_jump | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_back_dt | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_comb_jan_back_dt | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_comb_leap_dt | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_dec_bound | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_back_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_back_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_mix_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_feb_boundary_leap_vs_nonleap | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_feb_minus_30 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_first_monday | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_fwd_M10_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M1_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M2_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M4_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M5_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M7_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M9_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_june_july_boundary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_large_time | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_leap_back_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_back_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_back_5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_1600 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_1900 | yes | Thm 1.4s | Thm 1.2s | Thm* 1.2s | Thm 0.2s | Thm 0.2s | Thm* 3.6s |
| temporal | test_leap_def_2024 | yes | Thm 1.3s | Thm 1.2s | Thm* 1.2s | Thm 0.2s | Thm 0.2s | Thm* 3.6s |
| temporal | test_leap_def_2025 | yes | Thm 1.3s | Thm 1.3s | Thm* 1.1s | Thm 0.2s | Thm 0.2s | Thm* 3.7s |
| temporal | test_leap_def_2400 | yes | Thm 1.1s | Thm 1.1s | Thm* 1.2s | Thm 0.2s | Thm 0.2s | Thm* 3.0s |
| temporal | test_leap_def_3996 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_fwd_1 | yes | T/O | T/O | Thm* 1.4s | T/O | T/O | T/O |
| temporal | test_leap_fwd_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_fwd_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_no | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_ok | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_mar_back_leap | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mar_plus_200 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_may_back_100 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_may_boundary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_m_long_fwd | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_m_short_fwd | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_back_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_next_year | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_oct_back_sept | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_leap_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_norm_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_fwd_norm_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_fwd_norm_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_fwd_norm_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_100k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_1k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_50k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_fwd_100k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_fwd_1k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_fwd_5k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sch_1st_sun_may | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_1st_thu_may | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_4th_mon_nov | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_fri_mar | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_thu_mar | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_leap_4th_thu | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_simple_add | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sub_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sub_9 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_time_overflow | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_trap_calc_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_trap_wk | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_2024_jul4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_dec31_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_feb1_2025 | yes | Thm 1.2s | Thm 1.2s | Thm* 1.1s | Thm 0.3s | Thm 0.2s | Thm* 3.4s |
| temporal | test_wk_feb28_2025 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_jun15_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_mar1_2024 | yes | Thm 1.3s | Thm 1.4s | Thm* 1.3s | Thm 0.3s | Thm 0.2s | Thm* 5.2s |
| temporal | test_wk_oct31_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_year1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_year_back | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_zero | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q1_exists_friday13_2026 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q2_first_friday13_month_2026 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q5_feb1900_is_28 | yes | Thm 1.2s | Thm 1.2s | GaveUp | Thm 0.2s | Thm 0.2s | Thm 3.1s |
| temporal | q6_feb2000_is_29 | yes | Thm 1.2s | Thm 1.1s | GaveUp | Thm 0.2s | Thm 0.2s | Thm 2.7s |
| temporal | q10_last_weekday_always_valid | yes | Thm 1.8s | Thm 1.8s | GaveUp | Thm 13.6s | Thm 0.5s | Thm* 7.3s |
| temporal | q7_no_fifth_friday_feb2025 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q8_fifth_thursday_feb2024_unique | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | q9_nth_weekday_always_valid | yes | Thm 1.5s | Thm 1.5s | GaveUp | Thm 13.8s | Thm 0.5s | Thm* 6.8s |
| temporal | WP004_birthday_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP005_train_arrival | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP006_trial_period_end | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP007_meeting_lunch | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP009_leap_birthdays | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP010_memorial_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP011_labor_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP012_mothers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP014_movie_home | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP015_hundred_days_weekday | yes | Hang | GaveUp | GaveUp | Thm 11.1s | T/O | Inappropriate |
| temporal | WP016_christmas_2027_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP018_baby_checkup | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP022_dst_start_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP024_library_late | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP025_work_week_hours | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP026_february_2100 | yes | Thm 1.4s | GaveUp | Thm* 1.3s | Thm 0.2s | Unknown | Inappropriate |
| temporal | WP028_fathers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP037_marathon_finish | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP038_drive_arrival | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP041_end_of_february_2027 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP043_age_carl | yes | Hang | GaveUp | CSat | Thm 10.7s | T/O | Inappropriate |
| temporal | WP044_lease_last_day | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP052_free_trial_charge | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP054_slow_clock | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP055_tenth_watering | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP059_military_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP064_christmas_observed_2027 | yes | Hang | GaveUp | T/O | GaveUp | T/O | Error |
| temporal | WP065_payment_business_days | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP067_party_arrivals | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP068_soup_time | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP069_test_break | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP070_new_year_2030_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP071_first_quarter_days | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP073_mondays_in_2027 | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP077_turkey_start | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP078_dst_spring_sleep | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP079_dst_fall_party | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP080_dst_end_day_length | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP082_thousand_days | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP083_ann_birth_date | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP084_next_monday_christmas | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP086_same_calendar_as_2026 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP088_paydays_january_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP089_clock_chimes | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP091_binge_watching | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP094_days_to_valentines | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP095_leap_day_2028_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP099_night_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP003_assisted | yes | Hang | GaveUp | Thm* 1.7s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP006_assisted | yes | Hang | GaveUp | GaveUp | Thm 19.4s | T/O | Inappropriate |
| temporal | WP010_assisted | yes | Hang | GaveUp | Thm* 1.6s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP013_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP015_assisted | yes | Hang | GaveUp | GaveUp | Thm 11.2s | T/O | Inappropriate |
| temporal | WP019_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP020_assisted | yes | Thm 1.6s | GaveUp | Thm* 1.5s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP024_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP027_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP031_assisted | yes | Hang | GaveUp | Thm* 1.7s | Thm 46.3s | T/O | Inappropriate |
| temporal | WP035_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP039_assisted | yes | Hang | GaveUp | Thm* 1.2s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP040_assisted | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP042_assisted | yes | Hang | GaveUp | CSat | Thm 15.7s | T/O | Inappropriate |
| temporal | WP044_assisted | yes | Hang | GaveUp | GaveUp | Thm 41.0s | T/O | Inappropriate |
| temporal | WP045_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP047_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP050_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP051_assisted | yes | Hang | GaveUp | GaveUp | Thm 11.2s | T/O | Inappropriate |
| temporal | WP055_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP056_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP058_assisted | yes | Hang | GaveUp | Thm* 1.2s | Thm 4.3s | Unknown | Inappropriate |
| temporal | WP062_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP066_assisted | yes | Hang | GaveUp | Thm* 1.7s | GaveUp | T/O | Error |
| temporal | WP067_assisted | yes | Hang | GaveUp | Thm* 1.9s | Thm 10.8s | T/O | Inappropriate |
| temporal | WP070_assisted | yes | Hang | GaveUp | Thm* 1.5s | Thm 12.2s | T/O | Inappropriate |
| temporal | WP072_assisted | yes | Thm 1.5s | GaveUp | Thm* 1.5s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP074_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP075_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP079_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP080_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP081_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP082_assisted | yes | Hang | GaveUp | GaveUp | Thm 13.8s | T/O | Inappropriate |
| temporal | WP093_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP094_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP097_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP100_assisted | yes | Hang | GaveUp | GaveUp | Thm 10.6s | T/O | Inappropriate |
| temporal | WP001_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP004_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP005_core | yes | Hang | GaveUp | GaveUp | Thm 15.2s | T/O | Inappropriate |
| temporal | WP006_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP007_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP010_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP019_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP025_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP028_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP030_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP033_core | yes | Hang | GaveUp | GaveUp | Thm 15.2s | T/O | Inappropriate |
| temporal | WP034_core | yes | Hang | GaveUp | GaveUp | Thm 15.1s | T/O | Inappropriate |
| temporal | WP035_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP038_core | yes | Hang | GaveUp | GaveUp | Thm 12.6s | T/O | Inappropriate |
| temporal | WP040_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP041_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP043_core | yes | Thm 0.9s | Thm 0.9s | Thm* 0.8s | Thm 0.0s | Thm 0.1s | Thm 0.7s |
| temporal | WP045_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP049_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| temporal | WP050_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP051_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP052_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP057_core | yes | Thm 1.6s | GaveUp | Thm* 1.3s | Thm 0.2s | Unknown | Inappropriate |
| temporal | WP061_core | yes | Thm 1.1s | Thm 1.1s | Thm* 1.1s | Thm 0.0s | Thm 0.1s | Thm 0.9s |
| temporal | WP063_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP066_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP067_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 12.6s | T/O | Inappropriate |
| temporal | WP069_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP070_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP072_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP073_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP075_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP076_core | yes | Hang | GaveUp | GaveUp | Thm 15.2s | T/O | Inappropriate |
| temporal | WP077_core | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| temporal | WP078_core | yes | Hang | GaveUp | GaveUp | Thm 15.1s | T/O | Inappropriate |
| temporal | WP082_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP089_core | yes | Thm 1.0s | Thm 0.9s | Thm* 0.9s | Thm 0.0s | Thm 0.1s | Thm 0.7s |
| temporal | WP091_core | yes | Hang | GaveUp | GaveUp | Thm 15.5s | T/O | Inappropriate |
| temporal | WP093_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| winograd | WSC001_councilmen_feared_violence | yes | Thm 2.0s | Thm 1.9s | Thm* 1.7s | Thm 1.4s | Thm 1.6s | Thm* 5.7s |
| winograd | WSC002_councilmen_advocated_violence | yes | Thm 2.1s | Thm 16.9s | GaveUp | Thm 4.8s | Thm 10.1s | Thm* 18.5s |
| winograd | WSC003_trophy_too_large | yes | Thm 2.0s | Thm 2.8s | GaveUp | Thm 2.2s | Thm 17.9s | Thm* 9.6s |
| winograd | WSC004_suitcase_too_small | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 1.8s | Thm 21.9s | Thm* 9.0s |
| winograd | WSC006_susan_gave_help | yes | Thm 1.9s | Thm 16.2s | GaveUp | Thm 1.0s | Thm 23.3s | Thm* 17.6s |
| winograd | WSC007_paul_not_successful | yes | Thm 2.2s | Thm 2.7s | Thm* 2.1s | Thm 1.3s | Thm 3.3s | Thm* 7.1s |
| winograd | WSC009_lawyer_reluctant_to_repeat | yes | Thm 1.6s | Thm 3.4s | Thm* 1.3s | Thm 0.6s | Thm 2.2s | Thm* 6.6s |
| winograd | WSC010_witness_reluctant_to_answer | yes | Thm 2.2s | Thm 4.0s | Thm* 2.1s | Thm 1.4s | Thm 3.1s | Thm* 9.4s |
| winograd | WSC011_truck_going_fast | yes | Thm 1.8s | Thm 1.7s | Thm* 1.8s | Thm 1.1s | Thm 2.6s | Thm* 6.3s |
| winograd | WSC012_bus_going_slow | yes | Thm 2.0s | Thm 2.0s | Thm* 1.5s | Thm 1.0s | Thm 1.3s | Thm* 6.3s |
| winograd | WSC013_frank_vindicated_winner | yes | Thm 1.8s | Thm 2.3s | GaveUp | Thm 1.2s | Thm 5.5s | Thm* 10.1s |
| winograd | WSC015_man_so_weak | yes | Thm 2.1s | Thm 2.0s | Thm* 2.0s | Thm 1.7s | Thm 1.0s | Thm* 7.1s |
| winograd | WSC018_table_made_of_styrofoam | yes | Thm 2.0s | Thm 1.8s | GaveUp | Thm 1.3s | Thm 2.9s | Thm* 6.7s |
| winograd | WSC020_billy_so_tall | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.8s | Thm 0.9s | Thm* 6.4s |
| winograd | WSC021_tom_reached_top | yes | Thm 10.7s | Thm 3.5s | GaveUp | Thm 12.7s | Thm 12.6s | Thm* 11.2s |
| winograd | WSC022_ray_reached_bottom | yes | Thm 3.2s | Thm 3.9s | GaveUp | Thm 13.7s | Thm 33.9s | Thm* 13.8s |
| winograd | WSC023_sue_good_start | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 2.2s | Thm* 8.0s |
| winograd | WSC026_shelf_not_level | yes | Thm 3.0s | Thm 2.1s | Thm* 2.1s | Thm 1.4s | Thm 2.8s | Thm* 7.8s |
| winograd | WSC027_drawing_another_below | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 1.0s | Thm 4.6s | Thm* 6.5s |
| winograd | WSC029_anna_did_better_studied | yes | Thm 1.6s | Thm 1.9s | Thm* 1.7s | Thm 0.7s | Thm 1.3s | Thm* 4.5s |
| winograd | WSC033_frank_bought_toaster | yes | Thm 3.5s | Thm 17.3s | GaveUp | Thm 14.1s | Thm 21.0s | Thm* 18.5s |
| winograd | WSC034_tom_sold_toaster | yes | Thm 3.3s | Thm 33.9s | GaveUp | Thm 13.7s | Thm 28.6s | Thm* 33.9s |
| winograd | WSC035_jim_yelled_upset | yes | Thm 1.7s | Thm 1.8s | Thm* 1.5s | Thm 0.9s | Thm 1.6s | Thm* 5.7s |
| winograd | WSC037_sack_above_moved_first | yes | Thm 2.5s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 2.6s | Thm* 7.0s |
| winograd | WSC038_sack_below_bag_moved_first | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 0.6s | Thm* 6.0s |
| winograd | WSC039_pete_envies_although_successful | yes | Thm 1.7s | Thm 2.0s | Thm* 1.7s | Thm 1.1s | Thm 2.5s | Thm* 6.3s |
| winograd | WSC041_bullies_punished | yes | Thm 2.2s | Thm 4.4s | Thm* 1.8s | Thm 4.8s | Thm 5.7s | Thm* 28.6s |
| winograd | WSC043_bottle_empty | yes | Thm 2.1s | Thm 2.3s | Thm* 1.8s | Thm 1.4s | Thm 3.0s | Thm* 6.0s |
| winograd | WSC044_cup_full | yes | Thm 1.7s | Thm 1.7s | Thm* 1.4s | Thm 1.0s | Thm 2.5s | Thm* 5.8s |
| winograd | WSC045_susan_nosy | yes | Thm 1.3s | Thm 1.4s | Thm* 1.5s | Thm 0.6s | Thm 1.2s | Thm* 4.2s |
| winograd | WSC046_ann_indiscreet | yes | Thm 1.9s | Thm 1.7s | GaveUp | Thm 0.8s | Thm 0.7s | Thm* 4.8s |
| winograd | WSC047_sid_couldnt_convince | yes | Thm 2.3s | Thm 4.3s | Thm* 1.9s | Thm 1.0s | Thm 5.9s | Thm* 9.0s |
| winograd | WSC048_mark_couldnt_understand | yes | Thm 2.5s | Thm 9.2s | Thm* 1.8s | Thm 1.1s | Thm 3.3s | Thm* 23.0s |
| winograd | WSC050_susan_knew_because_told | yes | Thm 2.1s | Thm 3.9s | Thm* 1.6s | Thm 1.6s | Thm 3.0s | Thm* 8.1s |
| winograd | WSC051_joe_30_years_younger | yes | Thm 1.4s | Thm 1.7s | GaveUp | Thm 1.4s | Thm 2.3s | Thm* 6.8s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 2.0s | Thm 2.8s | Thm* 7.1s |
| winograd | WSC053_painting_right_of_bookcase | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 12.0s | Thm 7.6s | Thm* 6.7s |
| winograd | WSC056_see_garden_behind_wall | yes | Thm 1.5s | Thm 1.8s | GaveUp | Thm 0.7s | Thm 1.9s | Thm* 5.0s |
| winograd | WSC057_drain_cleaned | yes | Thm 2.0s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 1.4s | Thm* 6.0s |
| winograd | WSC058_hair_removed | yes | Thm 1.5s | Thm 1.7s | GaveUp | Thm 0.4s | Thm 0.7s | Thm* 3.8s |
| winograd | WSC059_meeting_was_short | yes | Thm 1.4s | Thm 1.7s | GaveUp | Thm 0.8s | Thm 0.5s | Thm* 5.0s |
| winograd | WSC060_train_was_delayed | yes | Thm 1.6s | Thm 1.7s | Thm* 1.4s | Thm 0.8s | Thm 1.4s | Thm* 4.7s |
| winograd | WSC063_cant_hear_announcement | yes | Thm 2.9s | Thm 3.0s | GaveUp | Thm 2.0s | Thm 50.3s | Thm* 15.4s |
| winograd | WSC065_concert_continued_but | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 0.6s | Thm 0.3s | Thm* 4.1s |
| winograd | WSC066_rain_continued_and | yes | Thm 2.0s | Thm 2.8s | GaveUp | Thm 0.5s | Thm 27.4s | Thm* 8.0s |
| winograd | WSC067_rag_in_trash | yes | Thm 2.3s | Thm 3.0s | GaveUp | Thm 13.9s | Thm 12.6s | Thm* 15.1s |
| winograd | WSC068_knife_in_drawer | yes | Thm 1.9s | Thm 2.2s | GaveUp | Thm 1.4s | Thm 20.6s | Thm* 14.7s |
| winograd | WSC069_ann_asked_because_forgot | yes | Thm 2.2s | Thm 2.6s | Thm* 1.6s | Thm 1.3s | Thm 2.4s | Thm* 15.6s |
| winograd | WSC071_bottle_handy | yes | Thm 2.4s | Thm 2.3s | Thm* 2.2s | Thm 1.8s | Thm 3.1s | Thm* 7.8s |
| winograd | WSC072_backpack_lighter | yes | Thm 1.9s | Thm 1.7s | Thm* 1.7s | Thm 1.6s | Thm 2.1s | Thm* 7.0s |
| winograd | WSC074_shelf_too_high | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 14.5s | Thm* 7.7s |
| winograd | WSC076_building_very_famous | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 0.9s | Thm 0.6s | Thm* 6.1s |
| winograd | WSC078_charlie_grateful | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 0.9s | Thm 0.6s | Thm* 5.8s |
| winograd | WSC079_bob_hurt | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.9s | Thm 0.7s | Thm* 4.9s |
| winograd | WSC081_bob_would_have_won | yes | Thm 1.9s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 0.9s | Thm* 6.1s |
| winograd | WSC082_adam_would_have_lost | yes | Thm 1.7s | Thm 2.1s | Thm* 1.9s | Thm 1.6s | Thm 2.1s | Thm* 8.0s |
| winograd | WSC083_adam_would_be_gone | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.5s | Thm 0.4s | Thm* 4.1s |
| winograd | WSC084_bob_would_be_here | yes | Thm 1.7s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 0.9s | Thm* 4.3s |
| winograd | WSC085_con_artist_gets_money | yes | Thm 1.7s | Thm 1.8s | Thm* 1.9s | Thm 1.3s | Thm 1.7s | Thm* 5.7s |
| winograd | WSC086_sam_loses_money | yes | Thm 2.0s | Thm 1.9s | Thm* 1.9s | Thm 1.5s | Thm 1.8s | Thm* 5.9s |
| winograd | WSC087_dog_was_hot | yes | Thm 1.5s | Thm 1.8s | GaveUp | Thm 1.1s | Thm 0.7s | Thm* 5.5s |
| winograd | WSC089_cat_too_impatient | yes | Thm 1.9s | Thm 2.4s | GaveUp | Thm 1.5s | Thm 13.0s | Thm* 8.0s |
| winograd | WSC091_anne_charming_woman | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 1.7s | Thm 2.0s | Thm* 5.9s |
| winograd | WSC092_daughter_charming_baby | yes | Thm 2.4s | Thm 2.4s | GaveUp | Thm 12.4s | Thm 2.6s | Thm* 8.4s |
| winograd | WSC093_alice_strange_chatting | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 0.9s | Thm 11.5s | Thm* 6.4s |
| winograd | WSC094_daughter_strange_barking | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 2.0s | Thm 13.9s | Thm* 6.2s |
| winograd | WSC096_guy_unknown_unhappy | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 0.4s | Thm 0.4s | Thm* 5.4s |
| winograd | WSC098_worm_was_tasty | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 2.6s | Thm* 7.4s |
| winograd | WSC099_key_couldnt_get_in | yes | Thm 2.2s | Thm 2.1s | GaveUp | Thm 1.6s | Thm 3.8s | Thm* 7.6s |
| winograd | WSC101_dog_waited_bottom | yes | Thm 5.0s | Thm 2.5s | GaveUp | Thm 13.4s | Thm 32.2s | Thm* 31.2s |
| winograd | WSC102_cat_waited_top | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 12.4s | Thm 6.9s | Thm* 9.1s |
| winograd | WSC103_tree_removed | yes | Thm 1.8s | Thm 2.6s | GaveUp | Thm 2.9s | Thm 19.4s | Thm* 7.4s |
| winograd | WSC104_roof_repaired | yes | Thm 2.0s | Thm 17.3s | GaveUp | Thm 15.3s | Thm 3.7s | Thm* 15.1s |
| winograd | WSC106_teller_to_hospital | yes | Thm 2.0s | T/O | Thm* 1.5s | Thm 0.7s | T/O | Thm* 56.8s |
| winograd | WSC107_john_annoyed | yes | Thm 1.8s | Thm 2.8s | Thm* 1.7s | Thm 0.4s | Thm 5.2s | Thm* 6.5s |
| winograd | WSC108_man_annoying | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 5.7s | Thm* 5.7s |
| winograd | WSC109_john_impressed | yes | Thm 2.2s | Thm 2.4s | Thm* 1.8s | Thm 1.8s | Thm 9.8s | Thm* 8.7s |
| winograd | WSC110_juggler_impressive | yes | Thm 2.1s | Thm 2.5s | GaveUp | Thm 1.7s | Thm 5.5s | Thm* 8.7s |
| winograd | WSC112_carl_very_concerned | yes | Thm 2.0s | Thm 1.8s | Thm* 1.6s | Thm 1.0s | Thm 1.8s | Thm* 5.7s |
| winograd | WSC113_couple_fifteen | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 0.9s | Thm 0.7s | Thm* 5.3s |
| winograd | WSC114_parents_snobs | yes | Thm 2.0s | Thm 2.0s | Thm* 1.8s | Thm 0.8s | Thm 1.4s | Thm* 5.2s |
| winograd | WSC115_mark_more_truthful | yes | Thm 2.6s | Thm 2.2s | Thm* 2.0s | Thm 1.7s | Thm 2.9s | Thm* 10.8s |
| winograd | WSC118_moving_into_new_house | yes | Thm 1.7s | Thm 1.9s | CSat | Thm 1.3s | Thm 11.5s | Thm* 5.3s |
| winograd | WSC120_books_popular | yes | Thm 1.9s | Thm 1.9s | Thm* 1.7s | Thm 1.3s | Thm 0.6s | Thm* 6.3s |
| winograd | WSC121_flute_had_since_child | yes | Thm 1.8s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 2.2s | Thm* 5.7s |
| winograd | WSC122_piece_loved_since_child | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 1.1s | Thm 1.8s | Thm* 5.2s |
| winograd | WSC123_chair_broken_stand | yes | Thm 2.2s | Thm 5.9s | GaveUp | Thm 1.7s | Thm 3.3s | Thm* 15.3s |
| winograd | WSC124_piano_broken_sing | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 12.8s | Thm 8.0s | Thm* 10.2s |
| winograd | WSC125_newspaper_in_backpack | yes | Thm 1.8s | Thm 1.9s | Thm* 1.7s | Thm 0.7s | Thm 2.5s | Thm* 12.5s |
| winograd | WSC127_sara_reads_book | yes | Thm 2.6s | Thm 2.6s | GaveUp | Thm 1.8s | Thm 2.3s | Thm* 14.1s |
| winograd | WSC129_tide_knocked_castle | yes | Thm 2.1s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 16.5s | Thm* 4.0s |
| winograd | WSC131_jane_disappointed | yes | Thm 1.8s | Thm 1.8s | Thm* 1.6s | Thm 0.8s | Thm 1.8s | Thm* 5.4s |
| winograd | WSC132_susan_was_out | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 1.1s | Thm 0.8s | Thm* 6.0s |
| winograd | WSC134_susan_invited_jane_in | yes | Thm 6.1s | Thm 2.3s | GaveUp | Thm 3.1s | Thm 13.1s | Thm* 7.6s |
| winograd | WSC136_adam_known_fluent | yes | Thm 1.4s | Thm 1.6s | Thm* 1.4s | Thm 0.5s | Thm 0.8s | Thm* 3.6s |
| winograd | WSC138_couldnt_reach_lake | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.5s | Thm 1.1s | Thm* 6.6s |
| winograd | WSC139_sun_was_out | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 0.7s | Thm 1.7s | Thm* 5.1s |
| winograd | WSC140_cloud_was_gone | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 0.7s | Thm 1.7s | Thm* 5.0s |
| winograd | WSC141_lake_safer | yes | Thm 1.9s | Thm 2.1s | Thm* 1.8s | Thm 1.6s | Thm 1.9s | Thm* 6.8s |
| winograd | WSC142_ocean_beach_dangerous | yes | Thm 2.0s | Thm 2.3s | GaveUp | Thm 1.9s | Thm 1.0s | Thm* 8.3s |
| winograd | WSC143_shepherds_like_golfers | yes | Thm 2.2s | Thm 2.8s | GaveUp | Thm 1.1s | Thm 17.3s | Thm* 9.8s |
| winograd | WSC144_sheep_like_dogs | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 0.7s | Thm* 5.8s |
| winograd | WSC147_couple_not_prepared | yes | Thm 2.2s | Thm 3.1s | GaveUp | Thm 2.9s | Thm 9.3s | Thm* 9.2s |
| winograd | WSC153_tree_too_thick | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.5s | Thm 0.3s | Thm* 4.0s |
| winograd | WSC154_axe_too_small | yes | Thm 1.9s | Thm 2.1s | Thm* 1.9s | Thm 1.7s | Thm 1.1s | Thm* 8.4s |
| winograd | WSC155_kill_foxes | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 5.6s | Thm* 4.3s |
| winograd | WSC156_guard_chickens | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 1.8s | Thm 15.5s | Thm* 13.5s |
| winograd | WSC157_foxes_bold | yes | Thm 1.7s | Thm 1.7s | Thm* 1.7s | Thm 0.6s | Thm 1.2s | Thm* 4.7s |
| winograd | WSC159_opened_eyes | yes | Thm 1.9s | Thm 2.5s | GaveUp | Thm 1.6s | Thm 5.7s | Thm* 7.4s |
| winograd | WSC160_lowered_hands | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.3s | Thm 3.8s | Thm* 6.6s |
| winograd | WSC161_terpsichore_hard | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.6s | Thm 0.3s | Thm* 4.4s |
| winograd | WSC164_george_got_back | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 0.6s | Thm 7.1s | Thm* 5.2s |
| winograd | WSC165_turned_on_dishwasher | yes | Thm 1.9s | Thm 2.4s | GaveUp | Thm 1.6s | Thm 59.8s | Thm* 14.1s |
| winograd | WSC168_great_grandfather_was_remarkable | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 3.0s | Thm* 6.1s |
| winograd | WSC170_father_twelve_months | yes | Thm 2.9s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 17.1s | Thm* 7.2s |
| winograd | WSC171_kamchatka_defeated | yes | Thm 2.3s | Thm 2.3s | GaveUp | Thm 13.2s | Thm 2.3s | Thm* 16.2s |
| winograd | WSC172_yakutsk_victorious | yes | Thm 2.4s | Thm 2.4s | GaveUp | Thm 13.1s | Thm 2.4s | Thm* 16.7s |
| winograd | WSC173_minnow_get_away | yes | Thm 1.8s | Thm 1.6s | GaveUp | Thm 1.6s | Thm 0.8s | Thm* 5.8s |
| winograd | WSC174_duck_get_away | yes | Thm 1.6s | Thm 2.4s | GaveUp | Thm 13.7s | Thm 7.0s | Thm* 16.3s |
| winograd | WSC176_humans_hunted_deer | yes | Thm 2.6s | Thm 1.9s | GaveUp | Thm 4.7s | Thm 14.3s | Thm* 7.5s |
| winograd | WSC177_scientists_began | yes | Thm 2.4s | Thm 1.9s | GaveUp | Thm 1.9s | Thm 10.5s | Thm* 9.5s |
| winograd | WSC179_journalists_persistent | yes | Thm 1.8s | Thm 2.1s | Thm* 2.0s | Thm 1.8s | Thm 2.1s | Thm* 9.3s |
| winograd | WSC180_stars_cooperative | yes | Thm 1.9s | Thm 1.9s | Thm* 1.9s | Thm 1.8s | Thm 2.1s | Thm* 8.5s |
| winograd | WSC182_gang_run_drug_trade | yes | Thm 2.4s | Thm 6.2s | GaveUp | Thm 2.2s | Thm 13.3s | Thm* 13.7s |
| winograd | WSC183_cake_has_butter | yes | Thm 1.6s | Thm 1.8s | GaveUp | Thm 0.8s | Thm 1.7s | Thm* 3.8s |
| winograd | WSC185_ankles_better | yes | Thm 1.7s | Thm 1.8s | GaveUp | Thm 1.4s | Thm 2.2s | Thm* 5.1s |
| winograd | WSC186_crutches_unnecessary | yes | Thm 1.5s | Thm 2.1s | GaveUp | Thm 12.4s | Thm 3.3s | Thm* 6.6s |
| winograd | WSC187_sponsors_minority | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 1.1s | Thm 1.4s | Thm* 4.8s |
| winograd | WSC188_opponents_majority | yes | Thm 1.9s | Thm 3.7s | GaveUp | Thm 1.3s | Thm 1.9s | Thm* 13.9s |
| winograd | WSC190_make_fewer_chocolate | yes | Thm 1.5s | Thm 1.9s | GaveUp | Thm 1.6s | Thm 0.8s | Thm* 6.3s |
| winograd | WSC194_carrot_had_hole | yes | Thm 1.4s | Thm 1.8s | GaveUp | Thm 1.1s | Thm 3.1s | Thm* 5.8s |
| winograd | WSC195_pen_full_of_coffee | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.8s | Thm 7.2s | Thm* 8.7s |
| winograd | WSC196_coffee_full_of_ink | yes | Thm 2.3s | Thm 2.5s | GaveUp | Thm 2.0s | Thm 5.7s | Thm* 7.4s |
| winograd | WSC197_steve_admires_fred | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 1.5s | Thm 1.9s | Thm* 7.3s |
| winograd | WSC198_fred_influences_steve | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 1.6s | Thm* 6.6s |
| winograd | WSC199_table_too_wide | yes | Thm 1.6s | Thm 1.9s | GaveUp | Thm 0.9s | Thm 0.4s | Thm* 4.9s |
| winograd | WSC201_sweater_dowdy | yes | Thm 11.8s | Thm 1.7s | GaveUp | Thm 2.6s | Thm 2.4s | Thm* 5.5s |
| winograd | WSC202_jacket_great | yes | Thm 12.6s | Thm 2.4s | GaveUp | Thm 1.6s | Thm 3.5s | Thm* 7.7s |
| winograd | WSC203_john_hired_bill | yes | Thm 1.5s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 8.4s | Thm* 8.6s |
| winograd | WSC204_john_hired_himself_out | yes | Thm 1.7s | Thm 2.2s | GaveUp | Thm 1.5s | Thm 8.6s | Thm* 8.2s |
| winograd | WSC205_john_promised_to_leave | yes | Thm 2.2s | Thm 4.6s | Thm* 1.8s | Thm 1.6s | Thm 9.5s | Thm* 19.8s |
| winograd | WSC206_bill_ordered_to_leave | yes | Thm 2.5s | Thm 7.1s | Thm* 1.9s | Thm 1.5s | Thm 9.3s | Thm* 14.1s |
| winograd | WSC208_xenophanes_childhood | yes | Thm 2.5s | Thm 6.2s | Thm* 1.8s | Thm 1.1s | Thm 3.8s | Thm* 11.3s |
| winograd | WSC210_mother_place_taken | yes | Thm 1.7s | Thm 2.2s | GaveUp | Thm 1.3s | Thm 2.0s | Thm* 6.7s |
| winograd | WSC212_susan_did_not_answer | yes | Thm 1.3s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.3s | Thm* 3.9s |
| winograd | WSC213_joe_received_report | yes | Thm 2.8s | Thm 3.2s | GaveUp | Thm 1.8s | Thm 35.6s | Thm* 9.8s |
| winograd | WSC215_beth_counted_to_ten | yes | Thm 2.3s | Thm 2.3s | Thm* 2.2s | Thm 1.8s | Thm 2.9s | Thm* 8.2s |
| winograd | WSC216_sally_apologized | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 2.2s | Thm* 6.2s |
| winograd | WSC217_jim_empty_glass | yes | Thm 3.3s | Thm 12.6s | Thm* 4.8s | Thm 1.4s | Thm 3.1s | Thm* 6.9s |
| winograd | WSC219_dan_dibs_slow | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.6s | Thm 3.4s | Thm* 7.0s |
| winograd | WSC220_bill_dibs_quicker | yes | Thm 2.0s | Thm 2.0s | GaveUp | Thm 1.6s | Thm 2.6s | Thm* 7.4s |
| winograd | WSC223_andrea_saw_strip | yes | Thm 3.1s | Thm 2.5s | GaveUp | Thm 1.2s | Thm 3.6s | Thm* 6.7s |
| winograd | WSC224_susan_saw_gear | yes | Thm 2.5s | Thm 2.3s | T/O | Thm 1.1s | Thm 40.3s | Thm* 7.0s |
| winograd | WSC225_tom_drive_alone | yes | Thm 1.8s | Thm 2.0s | Thm* 1.8s | Thm 0.6s | Thm 0.7s | Thm* 4.5s |
| winograd | WSC226_ralph_walk | yes | Thm 1.3s | Thm 1.6s | GaveUp | Thm 0.5s | Thm 0.3s | Thm* 4.1s |
| winograd | WSC228_john_hungry | yes | Thm 2.0s | Thm 2.1s | Thm* 1.9s | Thm 1.3s | Thm 2.0s | Thm* 8.2s |
| winograd | WSC229_bill_turn_over | yes | Thm 2.0s | Thm 2.6s | Thm* 1.6s | Thm 1.4s | Thm 1.8s | Thm* 14.2s |
| winograd | WSC232_boy_bunk_bed | yes | Thm 1.5s | Thm 1.7s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 5.8s |
| winograd | WSC235_billy_toy_not_accepted | yes | Thm 1.6s | Thm 1.7s | Thm* 2.6s | Thm 0.9s | Thm 7.7s | Thm* 5.2s |
| winograd | WSC238_donna_concentration | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.2s | Thm 3.1s | Thm* 6.8s |
| winograd | WSC240_timmy_stern_look | yes | Thm 3.3s | T/O | GaveUp | Thm 4.9s | Thm 6.8s | T/O |
| winograd | WSC241_ollie_legs_ached | yes | Thm 3.0s | Thm 14.4s | GaveUp | Thm 1.1s | Thm 3.7s | Thm* 15.3s |
| winograd | WSC243_father_arms | yes | Thm 2.5s | Thm 2.2s | GaveUp | Thm 1.2s | Thm 5.9s | Thm* 31.2s |
| winograd | WSC245_woman_chest | yes | Thm 1.4s | Thm 1.5s | GaveUp | Thm 0.5s | Thm 1.3s | Thm* 3.7s |
| winograd | WSC246_girl_will | yes | Thm 1.4s | Thm 1.3s | GaveUp | Thm 0.5s | Thm 0.3s | Thm* 3.9s |
| winograd | WSC247_parents_furious | yes | Thm 2.0s | Thm 1.8s | Thm* 1.8s | Thm 1.1s | Thm 1.8s | Thm* 5.4s |
| winograd | WSC249_doctor_retired | yes | Thm 2.3s | Thm 2.0s | Thm* 1.9s | Thm 1.6s | Thm 2.6s | Thm* 13.9s |
| winograd | WSC250_kate_cancer | yes | Thm 2.3s | Thm 2.4s | Thm* 1.9s | Thm 1.7s | Thm 3.6s | Thm* 14.4s |
| winograd | WSC251_dan_compassionate | yes | Thm 1.4s | Thm 1.6s | Thm* 1.4s | Thm 0.4s | Thm 1.0s | Thm* 4.3s |
| winograd | WSC252_bill_cruel | yes | Thm 1.5s | Thm 1.8s | Thm* 1.6s | Thm 0.6s | Thm 1.7s | Thm* 4.6s |
| winograd | WSC253_george_eager_though | yes | Thm 1.9s | Thm 2.2s | Thm* 1.9s | Thm 1.0s | Thm 1.5s | Thm* 6.1s |
| winograd | WSC254_eric_eager_because | yes | Thm 2.0s | Thm 2.1s | Thm* 2.1s | Thm 0.9s | Thm 1.6s | Thm* 5.7s |
| winograd | WSC255_george_not_eager | yes | Thm 1.8s | Thm 1.8s | Thm* 1.6s | Thm 0.7s | Thm 1.1s | Thm* 4.8s |
| winograd | WSC256_jane_not_hungry | yes | Thm 1.5s | Thm 1.5s | Thm* 1.6s | Thm 1.3s | Thm 1.6s | Thm* 8.1s |
| winograd | WSC257_joan_hungry | yes | Thm 2.0s | Thm 2.1s | Thm* 2.0s | Thm 1.4s | Thm 2.1s | Thm* 7.0s |
| winograd | WSC259_trees_like_poles | yes | Thm 1.3s | Thm 1.4s | GaveUp | Thm 0.7s | Thm 1.4s | Thm* 4.0s |
| winograd | WSC261_robert_refused | yes | Thm 2.2s | Thm 2.7s | Thm* 1.5s | Thm 4.7s | Thm 5.0s | Thm* 15.6s |
| winograd | WSC262_kirilov_less_popular | yes | Thm 2.5s | Thm 2.6s | Thm* 1.9s | Thm 1.6s | Thm 2.0s | Thm* 8.7s |
| winograd | WSC263_shatov_more_popular | yes | Thm 1.7s | Thm 2.0s | Thm* 1.6s | Thm 1.5s | Thm 1.9s | Thm* 7.3s |
| winograd | WSC264_emma_saw_open | yes | Thm 1.9s | Thm 1.7s | Thm* 1.9s | Thm 1.2s | Thm 0.7s | Thm* 5.7s |
| winograd | WSC267_table_broke | yes | Thm 9.5s | Thm 2.0s | GaveUp | Thm 1.4s | Thm 30.9s | Thm* 16.1s |
| winograd | WSC268_madonna_couldnt_stand | yes | Thm 2.4s | Thm 2.9s | Thm* 1.9s | Thm 1.4s | Thm 9.4s | Thm* 19.9s |
| winograd | WSC270_madonnas_boyfriend | yes | Thm 2.3s | Thm 6.0s | Thm* 8.3s | Thm 1.4s | Thm 9.3s | Thm* 18.4s |
| winograd | WSC271_trainers_boyfriend | yes | Thm 2.4s | Thm 3.1s | Thm* 3.3s | Thm 4.7s | Thm 29.6s | Thm* 21.2s |
| winograd | WSC272_rebecca_suspected | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 1.2s | Thm 19.1s | Thm* 7.9s |
| winograd | WSC274_ovid_influenced_shakespeare | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 1.3s | Thm 0.4s | Thm* 6.7s |
| winograd | WSC275_goethe_influenced | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.3s | Thm 0.7s | Thm* 6.5s |
| winograd | WSC277_selection_of_shakespeare | yes | Thm 1.6s | Thm 1.6s | GaveUp | Thm 3.0s | Thm 0.6s | Thm* 5.0s |
| winograd | WSC278_alice_good_luck | yes | Thm 2.7s | Thm 1.7s | Thm* 2.0s | Thm 0.9s | Thm 2.7s | Thm* 6.6s |
| winograd | WSC279_jade_red_turban | yes | Thm 2.6s | Thm 2.1s | Thm* 2.0s | Thm 1.3s | Thm 2.7s | Thm* 6.5s |
| winograd | WSC280_ethan_was_it | yes | Thm 1.4s | Thm 1.6s | Thm* 1.4s | Thm 1.2s | Thm 1.5s | Thm* 5.4s |
| winograd | WSC281_luke_was_it | yes | Thm 1.8s | Thm 1.7s | GaveUp | Thm 1.2s | Thm 0.5s | Thm* 5.5s |
| winograd | WSC282_judges_stupid | yes | Thm 2.1s | Thm 2.5s | Thm* 2.0s | Thm 1.2s | Thm 2.7s | Thm* 7.2s |
| winograd | WSC283_chatbots_advanced | yes | Thm 1.7s | Thm 1.7s | GaveUp | Thm 1.0s | Thm 0.6s | Thm* 5.7s |
| winograd | WSC285_new_password_memorable | yes | Thm 1.6s | Thm 1.6s | Thm* 1.6s | Thm 1.2s | Thm 0.6s | Thm* 6.7s |
