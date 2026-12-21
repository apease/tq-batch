# TQ batch report 20261221-003949

Started 2026-12-21 00:39, finished 2026-12-21 05:56; budget 5h18m, used 5h17m.  485 TQs, provers: Vampire (embedded), E, SUPr, cvc5, iProver, Leo-III.

Stopped because: the time budget was spent (5h17m used).

Added afterwards: 26 TQs from run 20261221-081316 (modal).  The times above are this run's own.

Axiom selection: Sigma-rs's SInE selects the axioms; every prover gets that selection.

## Summary

| prover | runs | agree with expected answer | proved | proved, unverified | not proved | wrong verdict | KB contradictions | TQ contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 485 | 292 | 275 | 7 | 210 | 0 | 0 | 0 |
| E | 485 | 254 | 237 | 1 | 248 | 0 | 0 | 0 |
| SUPr | 485 | 210 | 193 | 193 | 292 | 0 | 0 | 0 |
| cvc5 | 485 | 289 | 272 | 0 | 213 | 0 | 0 | 0 |
| iProver | 485 | 269 | 252 | 0 | 232 | 0 | 0 | 1 |
| Leo-III | 485 | 269 | 252 | 246 | 233 | 0 | 0 | 0 |

### By source

| source | TQs | Vampire (embedded) agrees | E agrees | SUPr agrees | cvc5 agrees | iProver agrees | Leo-III agrees |
|---|---:|---:|---:|---:|---:|---:|---:|
| modal | 26 | 14 | 7 | 12 | 7 | 7 | 21 |
| spatial | 101 | 97 | 96 | 84 | 96 | 97 | 97 |
| sumo | 126 | 61 | 35 | 56 | 50 | 52 | 35 |
| temporal | 121 | 10 | 7 | 17 | 26 | 7 | 7 |
| winograd | 111 | 110 | 109 | 41 | 110 | 106 | 109 |

### By proof characteristics

Each TQ that some prover proved is placed by one proof of it: of the proofs that used the conjecture, the one with the fewest steps.  A cell is the number of those TQs the prover agreed on.  Steps are the steps of the proof as printed; symbols are the distinct relations, functions and constants in its axioms and the conjecture; higher-order means a relation takes a formula as an argument; arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, $sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  SUPr prints no proof, and Leo-III's proofs that E closed list every input, so neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have no step count.

164 TQs were proved by no prover, and 22 only by provers without a readable proof (SUPr, or Leo-III through E); neither group is in this table.

| characteristic | value | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| proof steps | 1–10 | 48 | 48 | 39 | 42 | 46 | 40 | 40 |
| proof steps | 11–25 | 172 | 172 | 163 | 112 | 163 | 170 | 165 |
| proof steps | 26–50 | 49 | 49 | 34 | 19 | 34 | 41 | 35 |
| proof steps | 51–100 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| proof steps | > 100 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| proof steps | unknown (cvc5 core only) | 28 | 0 | 0 | 6 | 28 | 0 | 0 |
| symbols | 1–5 | 60 | 59 | 52 | 50 | 56 | 53 | 55 |
| symbols | 6–10 | 151 | 147 | 139 | 102 | 146 | 144 | 139 |
| symbols | 11–20 | 85 | 62 | 45 | 27 | 69 | 53 | 46 |
| symbols | 21–40 | 3 | 3 | 1 | 0 | 1 | 2 | 1 |
| higher-order relations | yes | 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| higher-order relations | no | 297 | 269 | 237 | 179 | 272 | 252 | 239 |
| numbers | yes | 42 | 14 | 8 | 18 | 42 | 8 | 8 |
| numbers | no | 257 | 257 | 229 | 161 | 230 | 244 | 233 |
| arithmetic | yes | 27 | 4 | 2 | 5 | 27 | 2 | 2 |
| arithmetic | no | 272 | 267 | 235 | 174 | 245 | 250 | 239 |
| all axioms Horn | yes | 208 | 180 | 148 | 160 | 182 | 166 | 152 |
| all axioms Horn | no | 91 | 91 | 89 | 19 | 90 | 86 | 89 |

### Proofs each prover found

Over each prover's own readable proofs: how many, their median steps and symbols, and how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.

| prover | readable proofs | median steps | median symbols | higher-order | numbers | arithmetic | all Horn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Vampire (embedded) | 268 | 24 | 8 | 0 | 16 | 4 | 176 |
| E | 237 | 17 | 8 | 0 | 8 | 2 | 148 |
| SUPr | 0 | - | - | 0 | 0 | 0 | 0 |
| cvc5 | 272 | - | 8 | 0 | 43 | 27 | 190 |
| iProver | 252 | 17 | 8 | 0 | 9 | 4 | 165 |
| Leo-III | 6 | 10 | 2 | 2 | 3 | 2 | 6 |

### By knowledge-base size

Every TQ runs against the knowledge base its `(file F)` lines (or its source's default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its distinct relations, functions and constants.

| KB formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–1000 | 11 | 8 | 0 | 7 | 0 | 4 | 0 |
| 1001–10000 | 31 | 21 | 9 | 17 | 10 | 21 | 9 |
| 10001–20000 | 405 | 232 | 218 | 165 | 249 | 217 | 233 |
| 20001–50000 | 18 | 18 | 18 | 6 | 18 | 17 | 18 |
| > 50000 | 20 | 13 | 9 | 15 | 12 | 10 | 9 |

| KB symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1–500 | 11 | 8 | 0 | 7 | 0 | 4 | 0 |
| 501–2000 | 31 | 21 | 9 | 17 | 10 | 21 | 9 |
| 2001–5000 | 420 | 247 | 233 | 171 | 264 | 231 | 248 |
| 5001–10000 | 3 | 3 | 3 | 0 | 3 | 3 | 3 |
| > 10000 | 20 | 13 | 9 | 15 | 12 | 10 | 9 |

Each knowledge base, sorted by formulas:

| knowledge base | formulas | symbols | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| full.sources | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 9 | 15 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| ZoneRepairPolicy.kif | 15 | 16 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| NetworkRelations.kif | 23 | 15 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| tinySUMO.kif + tinyHOL.kif | 374 | 155 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| COLREG.kif | 616 | 202 | 6 | 6 | 0 | 4 | 0 | 2 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 2100 | 571 | 23 | 19 | 7 | 15 | 7 | 19 | 7 |
| Merge | 5718 | 1311 | 4 | 0 | 0 | 0 | 1 | 0 | 0 |
| Merge + Animals.kif | 6157 | 1382 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + FinancialOntology.kif | 6971 | 1679 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + Food.kif | 7038 | 1756 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 15910 | 3753 | 85 | 72 | 66 | 63 | 64 | 66 | 78 |
| Merge + MILO + modal_terms.kif | 15928 | 3756 | 3 | 2 | 1 | 1 | 1 | 1 | 3 |
| Merge + MILO + background.kif | 15932 | 3753 | 12 | 12 | 12 | 11 | 12 | 12 | 12 |
| Merge + MILO + proposed_sumo_additions.kif | 16089 | 3756 | 5 | 5 | 4 | 3 | 5 | 5 | 5 |
| Merge + MILO + Objects.kif | 16153 | 3790 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 16175 | 3790 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 16311 | 3773 | 73 | 7 | 7 | 8 | 18 | 7 | 7 |
| Merge + MILO + MilitaryDevices.kif | 16311 | 3836 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif | 16313 | 3782 | 27 | 3 | 1 | 2 | 8 | 1 | 1 |
| Merge + MILO + Astronomy.kif | 16350 | 3857 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 16418 | 3789 | 43 | 3 | 0 | 8 | 7 | 0 | 0 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif + DateTimeWordProblems.kif | 16427 | 3799 | 18 | 0 | 0 | 2 | 5 | 0 | 0 |
| Merge + MILO + Trees.kif | 16430 | 3872 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif | 17230 | 4135 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Transportation.kif | 17386 | 4174 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + Transportation.kif + background.kif | 17408 | 4174 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 17409 | 4137 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif | 17473 | 4172 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 17495 | 4172 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 17515 | 4387 | 3 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 17652 | 4174 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + temporal-structural.kif + 4 more | 17671 | 4134 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + FinancialOntology.kif + DateTime.kif + 2 more | 17680 | 4144 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Economy.kif | 18374 | 4765 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Geography.kif | 18900 | 4499 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| Merge + MILO + Geography.kif + background.kif | 18922 | 4499 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 18956 | 4226 | 68 | 67 | 66 | 24 | 67 | 66 | 66 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 19112 | 4244 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Geography.kif | 19143 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 19165 | 4534 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 19199 | 4263 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 19471 | 4402 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 19574 | 4353 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 19587 | 4381 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 19803 | 4466 | 12 | 12 | 12 | 4 | 12 | 11 | 12 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 19995 | 4421 | 7 | 7 | 7 | 4 | 7 | 7 | 7 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 20109 | 4493 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 20209 | 4567 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 20276 | 4598 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 20398 | 4904 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 20432 | 4644 | 5 | 5 | 5 | 2 | 5 | 5 | 5 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 20626 | 4576 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 21082 | 4560 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 21279 | 4884 | 2 | 2 | 2 | 0 | 2 | 1 | 2 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 21420 | 5232 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 22740 | 5562 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| all SUMO ontologies (56 files) | 148851 | 26049 | 20 | 13 | 9 | 15 | 12 | 10 | 9 |

Sorted by symbols:

| knowledge base | symbols | formulas | TQs | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| full.sources | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| RepairInZone.kif | 15 | 9 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| NetworkRelations.kif | 15 | 23 | 1 | 1 | 0 | 1 | 0 | 1 | 0 |
| ZoneRepairPolicy.kif | 16 | 15 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tinySUMO.kif + tinyHOL.kif | 155 | 374 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| COLREG.kif | 202 | 616 | 6 | 6 | 0 | 4 | 0 | 2 | 0 |
| ROE_Master.kif + ROE_Supplementary.kif + ROE_Series.kif | 571 | 2100 | 23 | 19 | 7 | 15 | 7 | 19 | 7 |
| Merge | 1311 | 5718 | 4 | 0 | 0 | 0 | 1 | 0 | 0 |
| Merge + Animals.kif | 1382 | 6157 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + FinancialOntology.kif | 1679 | 6971 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + Food.kif | 1756 | 7038 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO | 3753 | 15910 | 85 | 72 | 66 | 63 | 64 | 66 | 78 |
| Merge + MILO + background.kif | 3753 | 15932 | 12 | 12 | 12 | 11 | 12 | 12 | 12 |
| Merge + MILO + modal_terms.kif | 3756 | 15928 | 3 | 2 | 1 | 1 | 1 | 1 | 3 |
| Merge + MILO + proposed_sumo_additions.kif | 3756 | 16089 | 5 | 5 | 4 | 3 | 5 | 5 | 5 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 2 more | 3773 | 16311 | 73 | 7 | 7 | 8 | 18 | 7 | 7 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif | 3782 | 16313 | 27 | 3 | 1 | 2 | 8 | 1 | 1 |
| Merge + MILO + temporal-structural.kif + temporal-core.kif + 3 more | 3789 | 16418 | 43 | 3 | 0 | 8 | 7 | 0 | 0 |
| Merge + MILO + Objects.kif | 3790 | 16153 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + background.kif | 3790 | 16175 | 4 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + DateTime.kif + DateTimeReasoning.kif + DateTimeWordProblems.kif | 3799 | 16427 | 18 | 0 | 0 | 2 | 5 | 0 | 0 |
| Merge + MILO + MilitaryDevices.kif | 3836 | 16311 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Astronomy.kif | 3857 | 16350 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Trees.kif | 3872 | 16430 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + temporal-structural.kif + 4 more | 4134 | 17671 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Food.kif | 4135 | 17230 | 6 | 6 | 6 | 5 | 6 | 6 | 6 |
| Merge + MILO + Food.kif + proposed_sumo_additions.kif | 4137 | 17409 | 3 | 3 | 3 | 2 | 3 | 3 | 3 |
| Merge + MILO + FinancialOntology.kif + DateTime.kif + 2 more | 4144 | 17680 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + Objects.kif + Food.kif | 4172 | 17473 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + Food.kif + background.kif | 4172 | 17495 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Transportation.kif | 4174 | 17386 | 4 | 4 | 4 | 2 | 4 | 4 | 4 |
| Merge + MILO + Transportation.kif + background.kif | 4174 | 17408 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Merge + MILO + Objects.kif + Food.kif + proposed_sumo_additions.kif | 4174 | 17652 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + winograd_terms.kif + background.kif | 4226 | 18956 | 68 | 67 | 66 | 24 | 67 | 66 | 66 |
| Merge + MILO + Law.kif + winograd_terms.kif + background.kif | 4244 | 19112 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Merge + MILO + Objects.kif + winograd_terms.kif + background.kif | 4263 | 19199 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + HouseholdAppliances.kif + winograd_terms.kif + background.kif | 4353 | 19574 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| Merge + MILO + MilitaryProcesses.kif + winograd_terms.kif + background.kif | 4381 | 19587 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + Media.kif + temporal-structural.kif + 4 more | 4387 | 17515 | 3 | 0 | 0 | 1 | 1 | 0 | 0 |
| Merge + MILO + Sports.kif + winograd_terms.kif + background.kif | 4402 | 19471 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + emotion.kif + winograd_terms.kif + background.kif | 4421 | 19995 | 7 | 7 | 7 | 4 | 7 | 7 | 7 |
| Merge + MILO + QoSontology.kif + winograd_terms.kif + background.kif | 4466 | 19803 | 12 | 12 | 12 | 4 | 12 | 11 | 12 |
| Merge + MILO + Weather.kif + winograd_terms.kif + background.kif | 4493 | 20109 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Geography.kif | 4499 | 18900 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| Merge + MILO + Geography.kif + background.kif | 4499 | 18922 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif | 4534 | 19143 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Objects.kif + Geography.kif + background.kif | 4534 | 19165 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + ComputingBrands.kif + winograd_terms.kif + background.kif | 4560 | 21082 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + FinancialOntology.kif + winograd_terms.kif + background.kif | 4567 | 20209 | 2 | 2 | 2 | 1 | 2 | 2 | 2 |
| Merge + MILO + emotion.kif + MilitaryProcesses.kif + 2 more | 4576 | 20626 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + winograd_terms.kif + background.kif | 4598 | 20276 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| Merge + MILO + Transportation.kif + winograd_terms.kif + background.kif | 4644 | 20432 | 5 | 5 | 5 | 2 | 5 | 5 | 5 |
| Merge + MILO + Economy.kif | 4765 | 18374 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Merge + MILO + QoSontology.kif + Transportation.kif + 2 more | 4884 | 21279 | 2 | 2 | 2 | 0 | 2 | 1 | 2 |
| Merge + MILO + Geography.kif + Transportation.kif + background.kif | 4904 | 20398 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Merge + MILO + Economy.kif + winograd_terms.kif + background.kif | 5232 | 21420 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| Merge + MILO + Food.kif + Economy.kif + 2 more | 5562 | 22740 | 2 | 2 | 2 | 0 | 2 | 2 | 2 |
| all SUMO ontologies (56 files) | 26049 | 148851 | 20 | 13 | 9 | 15 | 12 | 10 | 9 |

## TQs whose own assertions contradict the knowledge base

A prover found the TQ's assertions inconsistent with the KB without using the conjecture.  This does not halt the run: it is intended in tests of inconsistency detection (e.g. TQG2), but otherwise means the test, or the KB axioms it meets, need a look.  The TQ assertions each proof used:

- `sumo/SYN015+1` (iProver): `(testPred49-1 Entity49-1 Entity49-2 Entity49-4 Entity49-3)`; `(testPred49-1 Entity49-1 Entity49-2 Entity49-3 Entity49-4)`

## Every TQ

Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed (SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, iProver's with its proof; CONTRA = proof without the conjecture from KB axioms alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.

| source | TQ | expected | Vampire (embedded) | E | SUPr | cvc5 | iProver | Leo-III |
|---|---|---|---|---|---|---|---|---|
| modal | M01_necessity_implies_truth | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 7.7s |
| modal | M02_possibility_not_truth | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M03_knowledge_is_factive | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 8.0s |
| modal | M04_belief_not_factive | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M05_knowledge_distributes_over_and | yes | Thm* 26.9s | GaveUp | Thm* 1.5s | GaveUp | Unknown | Thm* 7.3s |
| modal | M06_obligation_implies_permission | yes | Thm* 8.2s | GaveUp | Thm* 1.9s | GaveUp | Unknown | Thm* 7.9s |
| modal | M07_holds_during_not_now | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M08_nested_knowledge | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 20.6s |
| modal | M09_knowledge_closed_under_known_rules | yes | Thm* 27.3s | GaveUp | GaveUp | GaveUp | Unknown | Thm* 9.4s |
| modal | M11_TQM10_area51_obligation | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M12_likely_negation_not_likely | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M13_likely_not_unlikely | yes | T/O | GaveUp | Thm* 5.4s | GaveUp | Unknown | T/O |
| modal | M14_likely_not_truth | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M15_likely_does_not_aggregate | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | M16_likely_is_monotone | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 33.9s |
| modal | M17_doubts_not_believes | yes | T/O | GaveUp | Thm* 1.6s | GaveUp | Unknown | T/O |
| modal | M18_doubts_is_intensional | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | MP01_fitch_knowability | yes | Thm* 1.7s | GaveUp | CSat | GaveUp | Unknown | Thm 4.2s |
| modal | MP02_ortcutt_de_re | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | MP03_necessity_of_identity | yes | Thm* 1.5s | GaveUp | GaveUp | GaveUp | Unknown | Thm 4.4s |
| modal | MP04_hesperus_belief_transparency | yes | Thm* 7.5s | GaveUp | Thm* 1.6s | GaveUp | Unknown | Thm* 6.3s |
| modal | MP05_barcan_formula | yes | Thm* 1.4s | GaveUp | GaveUp | GaveUp | Unknown | Thm 4.5s |
| modal | MP06_muddy_children_two | yes | T/O | GaveUp | CSat | GaveUp | Unknown | Thm* 15.1s |
| modal | MP07_chisholm_contrary_to_duty | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| modal | MP08_ross_paradox | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 7.6s |
| modal | MP09_aqvist_epistemic_obligation | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | Thm* 7.2s |
| spatial | H1_scene_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | H2_two_openings_perforation | yes | Thm 1.9s | Thm 2.2s | Thm* 1.8s | Thm 1.0s | Thm 13.1s | Thm* 6.2s |
| spatial | H3_perforation_not_cavity | yes | Thm 1.6s | Thm 1.6s | Thm* 1.6s | Thm 0.9s | Thm 1.3s | Thm* 4.7s |
| spatial | H4_cavity_untouched_from_outside | yes | Thm 5.2s | Thm 2.3s | GaveUp | Thm 2.4s | Thm 6.8s | Thm* 7.7s |
| spatial | H6_cavity_has_no_opening | yes | Thm 2.0s | Thm 2.1s | Thm* 2.0s | Thm 1.2s | Thm 2.8s | Thm* 5.8s |
| spatial | L1_water_below_air | yes | Thm 2.2s | Thm 11.6s | GaveUp | Thm 13.1s | Thm 5.7s | Thm* 16.6s |
| spatial | L2_oil_floats_on_water | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | L3_coffee_touches_cup | yes | Thm 2.3s | Thm 12.2s | Thm* 2.0s | Thm 2.9s | Thm 7.3s | Thm* 17.2s |
| spatial | L4_liquid_not_above_open_mouth | yes | Thm 2.0s | T/O | GaveUp | Thm 3.1s | Thm 19.4s | Thm* 36.0s |
| spatial | L5_layers_consistent | no | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP001_book_on_table | yes | Thm 1.5s | Thm 1.7s | Thm* 1.6s | Thm 0.5s | Thm 1.0s | Thm* 4.1s |
| spatial | SP002_candle_above_table | yes | Thm 1.7s | Thm 1.6s | Thm* 1.7s | Thm 0.5s | Thm 1.1s | Thm* 4.4s |
| spatial | SP003_three_shelves | yes | Thm 2.3s | Thm 2.1s | Thm* 1.9s | Thm 1.9s | Thm 3.0s | Thm* 7.4s |
| spatial | SP004_dog_under_table | yes | Thm 1.8s | Thm 2.0s | Thm* 1.8s | Thm 0.8s | Thm 1.5s | Thm* 4.9s |
| spatial | SP005_stacked_books | yes | Thm 2.2s | Thm 2.0s | Thm* 1.8s | Thm 1.8s | Thm 2.9s | Thm* 7.2s |
| spatial | SP006_mug_on_coaster | yes | Thm 2.1s | Thm 2.3s | Thm* 2.1s | Thm 2.2s | Thm 3.0s | Thm* 12.1s |
| spatial | SP007_plane_above_cloud | yes | Thm 2.0s | Thm 2.2s | Thm* 2.0s | Thm 1.6s | Thm 3.1s | Thm* 6.7s |
| spatial | SP008_bunk_bed | yes | Thm 2.0s | Thm 2.5s | GaveUp | Thm 12.6s | Thm 3.7s | Thm* 8.4s |
| spatial | SP010_falling_apple | yes | Thm 2.6s | Thm 2.6s | Thm* 2.2s | Thm 2.2s | Thm 3.3s | Thm* 9.0s |
| spatial | SP011_vase_on_shelf_above_desk | yes | Thm 2.1s | Thm 2.0s | Thm* 1.9s | Thm 1.2s | Thm 2.6s | Thm* 13.9s |
| spatial | SP012_fly_above_cake_on_plate | yes | Thm 2.6s | Thm 2.3s | Thm* 2.2s | Thm 1.4s | Thm 3.5s | Thm* 15.0s |
| spatial | SP013_shower_above_floor | yes | Thm 1.6s | Thm 2.0s | Thm* 1.5s | Thm 1.0s | Thm 1.7s | Thm* 5.7s |
| spatial | SP014_hammock_above_ground | yes | Thm 1.7s | Thm 1.5s | Thm* 1.6s | Thm 0.5s | Thm 0.7s | Thm* 4.0s |
| spatial | SP016_fork_left_of_plate | yes | Thm 1.7s | Thm 2.0s | Thm* 1.7s | Thm 1.0s | Thm 2.5s | Thm* 5.8s |
| spatial | SP017_knife_right_of_plate | yes | Thm 1.8s | Thm 2.0s | Thm* 1.7s | Thm 1.6s | Thm 2.8s | Thm* 6.9s |
| spatial | SP018_books_in_a_row | yes | Thm 2.3s | Thm 2.1s | Thm* 1.7s | Thm 1.8s | Thm 3.0s | Thm* 14.6s |
| spatial | SP019_plate_between_fork_and_knife | yes | Thm 2.0s | Thm 2.0s | Thm* 1.9s | Thm 1.0s | Thm 3.0s | Thm* 5.6s |
| spatial | SP020_between_is_symmetric | yes | Thm 1.9s | Thm 1.8s | Thm* 1.9s | Thm 0.7s | Thm 1.2s | Thm* 4.6s |
| spatial | SP021_left_is_antisymmetric | yes | Thm 1.7s | Thm 1.8s | Thm* 1.7s | Thm 1.1s | Thm 1.2s | Thm* 5.0s |
| spatial | SP022_not_both_left_and_right | yes | Thm 1.3s | Thm 1.4s | Thm* 1.2s | Thm 0.5s | Thm 0.8s | Thm* 3.6s |
| spatial | SP023_right_of_and_left_of | yes | Thm 1.8s | Thm 1.8s | Thm* 1.7s | Thm 1.0s | Thm 1.4s | Thm* 5.5s |
| spatial | SP024_middle_floor_between | yes | Thm 2.1s | Thm 1.9s | Thm* 1.7s | Thm 1.2s | Thm 2.6s | Thm* 6.0s |
| spatial | SP025_cars_in_a_queue | yes | Thm 2.3s | Thm 2.1s | Thm* 2.0s | Thm 2.2s | Thm 3.4s | Thm* 7.7s |
| spatial | SP026_north_and_south | yes | Thm 1.9s | Thm 2.1s | Thm* 1.9s | Thm 0.8s | Thm 1.4s | Thm* 6.0s |
| spatial | SP027_east_and_west | yes | Thm 2.3s | Thm 2.3s | Thm* 2.3s | Thm 2.9s | Thm 3.8s | Thm* 7.7s |
| spatial | SP028_three_towns_north | yes | Thm 2.6s | Thm 2.7s | Thm* 2.5s | Thm 2.4s | Thm 3.9s | Thm* 15.6s |
| spatial | SP029_north_is_transitive | yes | Thm 2.5s | Thm 2.4s | Thm* 2.2s | Thm 1.8s | Thm 2.0s | Thm* 7.6s |
| spatial | SP030_south_to_north | yes | Thm 1.7s | Thm 2.2s | Thm* 1.8s | Thm 1.3s | Thm 2.3s | Thm* 6.0s |
| spatial | SP032_pole_vertical_not_horizontal | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP033_near_houses_not_touching | yes | Thm 1.8s | Thm 1.9s | Thm* 1.8s | Thm 0.6s | Thm 1.2s | Thm* 5.0s |
| spatial | SP035_adjacent_not_touching_is_near | yes | Thm 1.9s | Thm 1.9s | Thm* 1.7s | Thm 0.6s | Thm 1.5s | Thm* 4.8s |
| spatial | SP036_painting_meets_door | yes | Thm 2.0s | Thm 2.0s | Thm* 2.0s | Thm 1.8s | Thm 2.8s | Thm* 6.5s |
| spatial | SP037_connected_not_overlapping_meets | yes | Thm 1.4s | Thm 1.5s | Thm* 1.4s | Thm 0.8s | Thm 1.9s | Thm* 4.6s |
| spatial | SP038_meeting_is_not_overlapping | yes | Thm 2.1s | Thm 2.3s | Thm* 2.2s | Thm 2.0s | Thm 3.1s | Thm* 7.0s |
| spatial | SP039_shared_wall_overlap | yes | Thm 1.8s | Thm 1.8s | Thm* 1.6s | Thm 1.0s | Thm 1.1s | Thm* 4.6s |
| spatial | SP040_bridge_connects_banks | yes | Thm 2.7s | Thm 7.5s | Thm* 2.0s | Thm 12.5s | Thm 6.7s | Thm* 8.6s |
| spatial | SP041_painting_on_fridge | yes | Thm 3.6s | Thm 2.2s | GaveUp | Thm 13.1s | Thm 4.0s | Thm* 11.7s |
| spatial | SP043_box_surrounded_by_cloth | yes | Thm 2.0s | Thm 2.2s | Thm* 2.0s | Thm 1.8s | Thm 3.8s | Thm* 8.5s |
| spatial | SP044_shore_meets_water | yes | Thm 1.8s | Thm 2.0s | Thm* 1.6s | Thm 1.9s | Thm 2.9s | Thm* 7.1s |
| spatial | SP045_island_neighbor_not_land | yes | Thm 1.8s | Thm 1.9s | Thm* 1.8s | Thm 1.9s | Thm 4.8s | Thm* 7.5s |
| spatial | SP046_ball_in_box | yes | Thm 2.3s | Thm 5.1s | GaveUp | Thm 14.0s | Thm 4.3s | Thm* 13.2s |
| spatial | SP047_apple_in_bag_in_box | yes | Thm 3.7s | Thm 18.8s | GaveUp | Thm 29.2s | Thm 12.9s | Thm* 18.4s |
| spatial | SP048_box_has_a_hole | yes | Thm 1.7s | Thm 2.0s | Thm* 1.8s | Thm 1.2s | Thm 2.6s | Thm* 6.2s |
| spatial | SP049_bird_in_cave | yes | Thm 2.4s | Thm 2.5s | Thm* 2.3s | Thm 1.2s | Thm 3.3s | Thm* 8.8s |
| spatial | SP050_wheel_of_toy_in_box | yes | Thm 4.9s | Thm 5.4s | GaveUp | Thm 14.8s | Thm 10.6s | Thm* 13.1s |
| spatial | SP051_backpack_bigger_than_book | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP052_truck_box_pencil_size | yes | Thm 2.2s | Thm 2.1s | Thm* 1.9s | Thm 2.1s | Thm 1.6s | Thm* 9.2s |
| spatial | SP053_one_car_per_bay | yes | Thm 2.6s | Thm 2.4s | GaveUp | Thm 2.2s | Thm 3.6s | Thm* 10.8s |
| spatial | SP054_key_in_coat_pocket | yes | Thm 2.8s | Thm 4.9s | GaveUp | Thm 14.0s | Thm 5.0s | Thm* 12.4s |
| spatial | SP055_cow_outside_paddock | yes | Thm 1.8s | Thm 1.9s | Thm* 1.6s | Thm 1.3s | Thm 3.0s | Thm* 6.2s |
| spatial | SP056_fish_inside_lake | yes | Thm 2.4s | Thm 2.5s | Thm* 2.5s | Thm 1.6s | Thm 3.5s | Thm* 7.6s |
| spatial | SP057_nested_regions_inside | yes | Thm 2.0s | Thm 2.4s | Thm* 1.7s | Thm 0.8s | Thm 1.6s | Thm* 9.2s |
| spatial | SP059_host_is_not_a_hole | yes | Thm 2.1s | Thm 2.0s | Thm* 1.7s | Thm 1.7s | Thm 3.0s | Thm* 6.4s |
| spatial | SP060_hole_does_not_overlap_host | yes | Thm 1.2s | Thm 1.4s | Thm* 15.6s | Thm 0.5s | Thm 1.0s | Thm* 4.0s |
| spatial | SP061_hole_connected_to_host | yes | Thm 2.0s | Thm 2.2s | Thm* 2.0s | Thm 2.0s | Thm 3.1s | Thm* 6.7s |
| spatial | SP062_hole_in_principal_host | yes | Thm 1.8s | Thm 1.9s | Thm* 1.8s | Thm 0.8s | Thm 1.9s | Thm* 5.0s |
| spatial | SP063_handle_part_of_host | yes | Thm 1.7s | Thm 1.9s | Thm* 1.9s | Thm 0.9s | Thm 2.0s | Thm* 5.1s |
| spatial | SP064_holes_in_cheese | yes | Thm 1.6s | Thm 1.6s | Thm* 1.5s | Thm 0.6s | Thm 0.2s | Thm* 4.6s |
| spatial | SP065_cork_tip_fills_neck | yes | Thm 2.3s | Thm 2.4s | Thm* 2.2s | Thm 0.9s | Thm 3.2s | Thm* 8.0s |
| spatial | SP066_plug_fills_drain | yes | Thm 1.9s | Thm 1.9s | Thm* 1.8s | Thm 0.8s | Thm 2.3s | Thm* 6.2s |
| spatial | SP067_soup_in_bowl | yes | Thm 2.4s | Thm 2.2s | Thm* 1.8s | Thm 1.1s | Thm 3.7s | Thm* 9.0s |
| spatial | SP068_nail_completely_fills_hole | yes | Thm 1.8s | Thm 1.8s | Thm* 1.6s | Thm 0.9s | Thm 2.6s | Thm* 7.5s |
| spatial | SP069_filler_touch_reaches_hole | yes | Thm 2.1s | Thm 2.2s | Thm* 1.9s | Thm 1.0s | Thm 3.2s | Thm* 7.8s |
| spatial | SP070_lake_water_fills_basin | yes | Thm 2.2s | Thm 2.2s | Thm* 1.9s | Thm 16.4s | Thm 4.2s | Thm* 7.4s |
| spatial | SP072_nail_penetrates_board | yes | Thm 1.3s | Thm 1.6s | Thm* 1.5s | Thm 0.9s | Thm 1.7s | Thm* 4.3s |
| spatial | SP073_coin_inside_piggy_bank | yes | Thm 1.5s | Thm 1.8s | Thm* 1.7s | Thm 0.5s | Thm 1.1s | Thm* 4.4s |
| spatial | SP074_key_in_keyhole | yes | Thm 2.0s | Thm 1.9s | Thm* 1.8s | Thm 0.9s | Thm 2.6s | Thm* 8.5s |
| spatial | SP075_tunnel_holes_overlap | yes | Thm 2.3s | Thm 2.6s | Thm* 2.0s | Thm 2.5s | Thm 3.1s | Thm* 10.6s |
| spatial | SP076_water_in_glass | yes | Thm 2.3s | Thm 2.2s | Thm* 2.0s | Thm 1.8s | Thm 3.9s | Thm* 8.5s |
| spatial | SP077_sand_is_not_corpuscular | yes | Thm 2.2s | Thm 2.1s | Thm* 1.7s | Thm 12.3s | Thm 9.0s | Thm* 7.9s |
| spatial | SP078_coffee_in_cup_on_saucer | yes | Thm 4.2s | Thm 14.1s | GaveUp | Thm 15.3s | Thm 5.8s | Thm* 13.9s |
| spatial | SP079_sand_bucket_size | yes | Thm 1.9s | Thm 1.9s | Thm* 2.0s | Thm 1.3s | Thm 1.1s | Thm* 6.3s |
| spatial | SP080_honey_jar | yes | Thm 2.3s | Thm 2.3s | Thm* 2.4s | Thm 1.2s | Thm 3.5s | Thm* 8.6s |
| spatial | SP081_milk_partly_fills_glass | yes | Thm 1.9s | Thm 1.9s | Thm* 1.9s | Thm 0.8s | Thm 2.6s | Thm* 5.4s |
| spatial | SP082_oil_on_water | yes | Thm 1.9s | Thm 2.1s | Thm* 1.7s | Thm 16.0s | Thm 3.1s | Thm* 13.9s |
| spatial | SP083_smoke_above_candle | yes | Thm 2.3s | Thm 2.4s | GaveUp | Thm 2.0s | Thm 3.4s | Thm* 7.9s |
| spatial | SP084_air_in_ball | yes | Thm 1.5s | Thm 1.5s | Thm* 1.6s | Thm 0.8s | Thm 2.3s | Thm* 4.8s |
| spatial | SP085_mud_on_boot | yes | Thm 1.8s | Thm 1.7s | Thm* 1.7s | Thm 0.7s | Thm 1.0s | Thm* 4.9s |
| spatial | SP086_label_below_lid | yes | Thm 2.1s | Thm 4.4s | Thm* 1.8s | Thm 0.9s | Thm 2.8s | Thm* 11.4s |
| spatial | SP087_cap_above_bottle_bottom | yes | Thm 1.9s | Thm 6.8s | Thm* 1.8s | Thm 0.7s | Thm 2.8s | Thm* 12.1s |
| spatial | SP088_paint_part_of_surface | yes | Thm 1.6s | Thm 1.8s | Thm* 1.6s | Thm 0.7s | Thm 1.7s | Thm* 6.9s |
| spatial | SP089_shell_not_interior | yes | Thm 1.7s | Thm 1.7s | Thm* 1.8s | Thm 1.8s | Thm 2.0s | Thm* 5.5s |
| spatial | SP090_seed_and_wax | yes | Thm 2.2s | Thm 1.9s | Thm* 1.9s | Thm 1.6s | Thm 3.7s | Thm* 7.7s |
| spatial | SP091_book_meets_tabletop | yes | Thm 2.0s | Thm 1.7s | Thm* 1.8s | Thm 1.1s | Thm 2.6s | Thm* 7.7s |
| spatial | SP092_finger_overlaps_hand | yes | Thm 3.9s | Thm 2.4s | Thm* 2.3s | T/O | Thm 22.2s | Thm* 19.8s |
| spatial | SP093_lid_has_container | yes | Thm 1.6s | Thm 1.9s | Thm* 1.6s | Thm 1.5s | Thm 1.7s | Thm* 5.3s |
| spatial | SP094_elephant_horse_dog | yes | Thm 2.0s | Thm 2.0s | Thm* 1.8s | Thm 1.1s | Thm 2.1s | Thm* 7.6s |
| spatial | SP095_mouse_smaller_than_cat | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| spatial | SP096_size_is_asymmetric | yes | Thm 1.8s | Thm 1.9s | Thm* 1.9s | Thm 2.3s | Thm 2.3s | Thm* 7.5s |
| spatial | SP097_box_ball_marble | yes | Thm 2.3s | Thm 2.2s | Thm* 1.8s | Thm 12.4s | Thm 3.3s | Thm* 10.3s |
| spatial | SP100_tray_carries_glass | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 0.8s | Thm 2.8s | Thm* 9.6s |
| sumo | ARI029_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | ARI033_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | ARI040_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | ARI043_1 | yes | Thm 5.2s | GaveUp | Thm* 4.6s | Thm 0.3s | T/O | Inappropriate |
| sumo | ARI045_1 | yes | Thm 9.4s | GaveUp | Thm* 5.8s | Thm 0.2s | Unknown | Error |
| sumo | MGT012_1 | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Inappropriate |
| sumo | TQG20 | yes | Thm 4.6s | Thm* 4.5s | Thm* 4.0s | Thm 0.0s | Thm 0.1s | Thm* 1.6s |
| sumo | COLREG_D12_CQ2_standOnVessel_LKC_MCB | yes | Thm 0.8s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_Deontic_3_disjoint_class_prohibited | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.1s | TypeError |
| sumo | COLREG_Rule16_1_action_due_maneuver_obligatory | yes | Thm 0.7s | GaveUp | Thm* 0.7s | GaveUp | Thm 0.2s | TypeError |
| sumo | COLREG_S1_3_CQ1_isStarboardOf_LKC_MCB | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | COLREG_S2_1_CQ1_overtakingSituation_LKC_MCB | yes | Thm 0.7s | GaveUp | GaveUp | GaveUp | Unknown | TypeError |
| sumo | COLREG_S2_5_CQ1_not_overtakingSituation_LKC_MCB | yes | Thm 0.8s | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | BIO025+1 | yes | Thm 1.3s | Thm 1.7s | Thm* 1.3s | Thm 16.1s | Thm 7.2s | Thm* 14.3s |
| sumo | TQG12 | yes | Thm 6.0s | Thm 6.0s | Thm* 5.8s | Thm 0.6s | Thm 1.0s | Thm* 5.7s |
| sumo | TQG3 | yes | Thm 5.7s | Thm 5.9s | Thm* 5.3s | Thm 0.4s | Thm 0.8s | Thm* 5.0s |
| sumo | TQG5 | yes | Thm 4.9s | Thm 4.9s | Thm* 4.4s | Thm 0.6s | Thm 0.4s | Thm* 2.7s |
| sumo | test_accel_back_century | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | test_add_week | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_april_minus_10 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_back_M7_N5 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_back_M9_N5 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_first_monday | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_leap_fwd_4 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_mar_back_leap | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_may_back_100 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_mix_yr_back_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | test_sch_last_mon_mar_2 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | test_sub_2 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | test_trap_calc_4 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | test_wk_2027_jul4 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | test_wk_jan1_2025 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | q11_date_result_unique | yes | Thm 2.1s | GaveUp | Thm* 2.0s | Thm 0.6s | T/O | Inappropriate |
| sumo | q5_feb1900_is_28 | yes | Thm 2.0s | GaveUp | GaveUp | Thm 0.4s | T/O | Inappropriate |
| sumo | WP005_assisted | yes | Hang | GaveUp | Thm* 4.7s | Thm 15.3s | T/O | Inappropriate |
| sumo | WP006_assisted | yes | Hang | GaveUp | GaveUp | Thm 12.5s | T/O | Inappropriate |
| sumo | WP032_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP036_assisted | yes | Hang | GaveUp | GaveUp | Thm 11.0s | T/O | Inappropriate |
| sumo | WP045_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | WP066_assisted | yes | Hang | GaveUp | Thm* 1.8s | GaveUp | T/O | Error |
| sumo | WP080_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | WP087_assisted | yes | Hang | GaveUp | GaveUp | T/O | Unknown | Inappropriate |
| sumo | WP093_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP100_assisted | yes | Hang | GaveUp | GaveUp | Thm 10.6s | T/O | Inappropriate |
| sumo | WP004_core | yes | Hang | GaveUp | GaveUp | T/O | Unknown | Inappropriate |
| sumo | WP009_core | yes | Hang | GaveUp | CSat | Thm 11.1s | T/O | Inappropriate |
| sumo | WP011_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP027_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | WP030_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP043_core | yes | Thm 1.2s | Thm 1.3s | Thm* 1.1s | Thm 0.0s | Thm 0.1s | Thm 1.1s |
| sumo | WP058_core | yes | Hang | GaveUp | CSat | Thm 11.1s | T/O | Inappropriate |
| sumo | WP067_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| sumo | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 13.2s | T/O | Inappropriate |
| sumo | WP090_core | yes | Hang | GaveUp | GaveUp | Thm 13.0s | T/O | Inappropriate |
| sumo | WP001_loan_due | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | WP004_birthday_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP020_thousand_minutes | yes | Hang | GaveUp | GaveUp | Thm 18.5s | T/O | Inappropriate |
| sumo | WP044_lease_last_day | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP045_bus_wait | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | WP052_free_trial_charge | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | WP063_july4_observed_2027 | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| sumo | WP086_same_calendar_as_2026 | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | WP096_cold_weekdays | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| sumo | TQM10 | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| sumo | ZRP01_missing_required_role | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | TQG14 | yes | Thm 7.3s | Thm 7.5s | Thm* 6.4s | Thm 1.1s | Thm 4.5s | Thm* 13.8s |
| sumo | DAT001+1 | yes | Thm 6.3s | Thm 6.6s | GaveUp | Thm 1.1s | Thm 1.3s | Thm* 6.8s |
| sumo | DAT002+1 | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| sumo | listTest2 | yes | CSat | CSat | Thm* 6.1s | T/O | T/O | T/O |
| sumo | ARI053_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | ARI055_1 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| sumo | TQG33 | yes | Hang | GaveUp | Thm* 5.9s | Thm 44.1s | T/O | Error |
| sumo | M10_belief_does_not_imply_knowledge | no | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| sumo | TQC1 | yes | Error | GaveUp | Thm* 0.7s | GaveUp | Unknown | TypeError |
| sumo | BIO010+1 | yes | Thm 1.3s | Thm 1.6s | Thm* 1.4s | Thm 14.2s | Thm 6.0s | Thm* 8.6s |
| sumo | BIO012+1 | yes | Thm 2.3s | Thm 2.1s | Thm* 1.5s | Thm 12.9s | Thm 5.8s | Thm* 8.7s |
| sumo | BIO004+1 | yes | CSat | T/O | GaveUp | T/O | T/O | T/O |
| sumo | CSR013+1 | yes | Thm 2.3s | Thm 2.1s | Thm* 3.5s | Thm 17.0s | Thm 20.7s | Thm* 15.2s |
| sumo | ROE03_permissible | yes | Thm 0.9s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.5s | TypeError |
| sumo | ROE105n_series63e_other_element_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE115_series92f_mine_removed_from_area_authorized | yes | Thm 1.0s | GaveUp | CSat | GaveUp | Thm 0.5s | TypeError |
| sumo | ROE116_series92f_neutralized_in_area_authorized | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE119_series52a_takeoff_from_area_prohibited | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE120_series52a_partly_over_area_prohibited | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE130_series60e_63a_conflict | yes | CSat | GaveUp | Thm* 0.9s | GaveUp | CSat | TypeError |
| sumo | ROE139n_series93b_noncompliant_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE147n_complete_pair_not_potential_conflict_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE18_series60_warning_authorized | yes | Thm 0.8s | GaveUp | Thm* 0.9s | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE19_series60_specified_element | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Thm 0.5s | TypeError |
| sumo | ROE44_means_closure_names_purpose_series | yes | Thm 1.0s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE54b_article5_process_no_automatic_force_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE57c_denied_measure_not_approved_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE60e_roe_has_policy_owner | yes | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE61_military_of_nation_friendly | yes | Thm 0.8s | GaveUp | Thm* 0.8s | GaveUp | Thm 0.3s | TypeError |
| sumo | ROE67_article5_roles | yes | CSat | GaveUp | CSat | GaveUp | Sat | TypeError |
| sumo | ROE70_series62b_shadowing_specified_unit | yes | Thm 0.9s | GaveUp | CSat | GaveUp | Thm 0.8s | TypeError |
| sumo | ROE80_series25a_search_prohibited | yes | Thm 0.9s | GaveUp | Thm* 1.0s | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE83n_series25g_other_person_no | no | CSat | GaveUp | CSat | GaveUp | CSat | TypeError |
| sumo | ROE85n_series25e_deadly_force_no | no | CSat | GaveUp | GaveUp | GaveUp | CSat | TypeError |
| sumo | ROE86_series25f_deadly_disarming | yes | Thm 0.8s | GaveUp | CSat | GaveUp | Thm 0.4s | TypeError |
| sumo | ROE93_series52b_against_force_prohibited | yes | Thm 1.0s | GaveUp | Thm* 1.0s | GaveUp | Thm 0.3s | TypeError |
| sumo | AGT003+1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| sumo | NET01_transitive_subnetwork | yes | Thm 0.6s | GaveUp | Thm* 0.5s | GaveUp | Thm 0.1s | TypeError |
| sumo | RZ01_repair_context_established | yes | Thm 0.6s | GaveUp | Thm* 0.6s | GaveUp | Thm 0.1s | TypeError |
| sumo | TQG23 | yes | Thm 7.3s | Thm 7.2s | Thm* 6.8s | Thm 33.4s | Thm 0.5s | Thm* 6.9s |
| sumo | SYN015+1 | yes | Thm 4.7s | GaveUp | Thm* 4.4s | GaveUp | TQ-CONTRA | TypeError |
| sumo | TQROW-BUILTIN | yes | CSat | GaveUp | Thm* 7.0s | T/O | T/O | T/O |
| sumo | rowVarTest1 | yes | Thm 4.5s | GaveUp | Thm* 4.2s | GaveUp | Thm 0.5s | TypeError |
| sumo | Astronomy_5 | yes | CSat | CSat | GaveUp | CSat | CSat | T/O |
| sumo | GEG010^1 | yes | T/O | GaveUp | CSat | GaveUp | Unknown | GaveUp |
| sumo | SP015_attic_above_basement | yes | Thm 3.4s | Thm 2.3s | Thm* 1.6s | Thm 1.9s | Thm 3.2s | Thm* 15.8s |
| sumo | SP020_between_is_symmetric | yes | Thm 1.6s | Thm 1.6s | Thm* 1.7s | Thm 0.6s | Thm 1.1s | Thm* 4.8s |
| sumo | SP03 | yes | Thm 6.8s | Thm 7.0s | Thm* 6.3s | Thm 1.7s | Thm 1.5s | Thm* 8.0s |
| sumo | SP04 | johnscarry | Thm 6.2s | Thm 6.4s | Thm* 6.0s | Thm 2.1s | Thm 1.3s | Thm* 8.0s |
| sumo | SP041_painting_on_fridge | yes | Thm 3.6s | Thm 2.4s | GaveUp | Thm 13.0s | Thm 3.9s | Thm* 11.6s |
| sumo | SP042_garden_beside_house | yes | Thm 1.2s | Thm 1.5s | Thm* 1.4s | Thm 0.5s | Thm 1.0s | Thm* 3.9s |
| sumo | SP053_one_car_per_bay | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.8s | Thm 3.1s | Thm* 11.1s |
| sumo | SP055_cow_outside_paddock | yes | Thm 1.8s | Thm 2.0s | Thm* 1.9s | Thm 1.2s | Thm 2.9s | Thm* 6.1s |
| sumo | SP056_fish_inside_lake | yes | Thm 1.9s | Thm 2.4s | Thm* 2.1s | Thm 1.4s | Thm 3.0s | Thm* 7.2s |
| sumo | SP058_inside_has_interior_part | yes | Thm 2.0s | Thm 2.2s | Thm* 2.1s | Thm 2.1s | Thm 3.5s | Thm* 7.2s |
| sumo | SP066_plug_fills_drain | yes | Thm 1.9s | Thm 1.9s | Thm* 1.5s | Thm 0.7s | Thm 2.2s | Thm* 6.2s |
| sumo | SP075_tunnel_holes_overlap | yes | Thm 2.1s | Thm 2.4s | Thm* 1.9s | Thm 2.4s | Thm 3.1s | Thm* 10.8s |
| sumo | SP083_smoke_above_candle | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 1.9s | Thm 3.1s | Thm* 7.3s |
| sumo | SP087_cap_above_bottle_bottom | yes | Thm 2.0s | Thm 6.5s | Thm* 1.7s | Thm 0.8s | Thm 2.7s | Thm* 12.0s |
| sumo | SP092_finger_overlaps_hand | yes | Thm 3.7s | Thm 2.5s | Thm* 2.5s | T/O | Thm 22.9s | Thm* 17.6s |
| sumo | TIM003_1 | yes | Hang | GaveUp | GaveUp | Thm 11.0s | T/O | Inappropriate |
| temporal | test_1900 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_century_r | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_accel_leap_skip | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_aug_sept_boundary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_back_M8_N5 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_cent_100_plus_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_comb_sch_1 | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_dec_bound | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_back_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_back_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_fwd_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_decade_mix_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M10_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M2_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_fwd_M8_35 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_july_plus_20 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_large_add | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_back_1 | yes | T/O | T/O | Thm* 1.6s | T/O | T/O | T/O |
| temporal | test_leap_def_1900 | yes | Thm 1.3s | Thm 1.5s | Thm* 1.4s | Thm 0.2s | Thm 0.2s | Thm* 3.9s |
| temporal | test_leap_def_1903 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_1904 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_def_2025 | yes | Thm 1.5s | Thm 1.4s | Thm* 1.5s | Thm 0.3s | Thm 0.2s | Thm* 4.0s |
| temporal | test_leap_def_2100 | yes | Thm 1.9s | Thm 2.0s | Thm* 2.0s | Thm 0.4s | Thm 0.4s | Thm* 5.4s |
| temporal | test_leap_def_2400 | yes | Thm 1.3s | Thm 1.4s | Thm* 1.3s | Thm 0.2s | Thm 0.2s | Thm* 4.0s |
| temporal | test_leap_fwd_4 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_leap_no | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_mix_yr_fwd_3 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_ny_fwd | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_leap_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_back_leap_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_quad_fwd_leap_2 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_10k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_scale_back_1k | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_sch_1st_sun_may | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_4th_mon_nov | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_last_sat_mar | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_leap_4th_thu | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sch_leap_5th_thu_end | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_simple_add | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_sub_1 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_time_overflow | yes | T/O | T/O | CSat | T/O | T/O | T/O |
| temporal | test_wk_feb1_2025 | yes | Thm 1.6s | Thm 1.6s | Thm* 1.4s | Thm 0.3s | Thm 0.2s | Thm* 4.7s |
| temporal | test_wk_feb29_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_wk_jun15_2024 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | test_zero | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | q5_feb1900_is_28 | yes | Thm 1.4s | Thm 1.4s | GaveUp | Thm 0.2s | Thm 0.2s | Thm 3.4s |
| temporal | q7_no_fifth_friday_feb2025 | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| temporal | WP001_loan_due | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP006_trial_period_end | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP007_meeting_lunch | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP018_baby_checkup | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP026_february_2100 | yes | Thm 1.5s | GaveUp | Thm* 1.5s | Thm 0.2s | Unknown | Inappropriate |
| temporal | WP028_fathers_day_2027 | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP031_halloween_2027_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP032_flight_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP033_sleep_length | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP052_free_trial_charge | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP053_fiscal_quarter | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP056_swim_together | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP059_military_time | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP060_pizza_deadline | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP061_blinks_per_day | yes | Hang | GaveUp | Thm* 1.5s | GaveUp | T/O | Error |
| temporal | WP064_christmas_observed_2027 | yes | Hang | GaveUp | T/O | GaveUp | T/O | Error |
| temporal | WP066_halfway_time | yes | Hang | GaveUp | CSat | GaveUp | T/O | Error |
| temporal | WP072_july4_1776_weekday | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP073_mondays_in_2027 | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP081_london_to_new_york | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP090_snooze_alarm | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP091_binge_watching | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP092_event_chain | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP097_tea_kettle | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP001_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP002_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP016_assisted | yes | Hang | GaveUp | Thm* 1.9s | Thm 14.0s | T/O | Inappropriate |
| temporal | WP020_assisted | yes | Thm 2.0s | GaveUp | Thm* 1.5s | Thm 0.4s | T/O | Inappropriate |
| temporal | WP021_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP024_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP031_assisted | yes | Hang | GaveUp | Thm* 2.0s | Thm 46.6s | T/O | Inappropriate |
| temporal | WP048_assisted | yes | Thm 1.8s | GaveUp | Thm* 1.5s | Thm 0.3s | T/O | Inappropriate |
| temporal | WP052_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP053_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP055_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP061_assisted | yes | Hang | GaveUp | Thm* 1.4s | GaveUp | T/O | Error |
| temporal | WP064_assisted | yes | Hang | GaveUp | T/O | GaveUp | T/O | Error |
| temporal | WP065_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP070_assisted | yes | Hang | GaveUp | Thm* 1.9s | Thm 12.4s | T/O | Inappropriate |
| temporal | WP074_assisted | yes | T/O | GaveUp | GaveUp | GaveUp | Unknown | T/O |
| temporal | WP076_assisted | yes | Hang | GaveUp | Thm* 3.1s | GaveUp | T/O | Error |
| temporal | WP077_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP080_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | Unknown | Error |
| temporal | WP081_assisted | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP082_assisted | yes | Hang | GaveUp | GaveUp | Thm 14.0s | T/O | Inappropriate |
| temporal | WP089_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP091_assisted | yes | Hang | GaveUp | GaveUp | GaveUp | T/O | Error |
| temporal | WP098_assisted | yes | Hang | GaveUp | GaveUp | Thm 16.4s | T/O | Inappropriate |
| temporal | WP016_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP017_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP018_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP021_core | yes | Thm 1.3s | Thm 1.6s | Thm* 1.5s | Thm 0.0s | Thm 0.1s | Thm 1.2s |
| temporal | WP025_core | yes | Hang | GaveUp | GaveUp | Thm 12.9s | T/O | Inappropriate |
| temporal | WP026_core | yes | Hang | GaveUp | Thm* 2.0s | Thm 10.7s | T/O | Inappropriate |
| temporal | WP031_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP039_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP041_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP046_core | yes | Hang | GaveUp | GaveUp | Thm 15.7s | T/O | Inappropriate |
| temporal | WP049_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| temporal | WP050_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP051_core | yes | Hang | GaveUp | CSat | T/O | T/O | Inappropriate |
| temporal | WP052_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP064_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP068_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| temporal | WP072_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP076_core | yes | Hang | GaveUp | GaveUp | Thm 15.8s | T/O | Inappropriate |
| temporal | WP078_core | yes | Hang | GaveUp | GaveUp | Thm 15.7s | T/O | Inappropriate |
| temporal | WP082_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP086_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP090_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| temporal | WP091_core | yes | Hang | GaveUp | GaveUp | Thm 15.9s | T/O | Inappropriate |
| temporal | WP096_core | yes | Hang | GaveUp | GaveUp | T/O | T/O | Inappropriate |
| temporal | WP097_core | yes | Hang | GaveUp | GaveUp | Thm 12.8s | T/O | Inappropriate |
| temporal | WP099_core | yes | Hang | GaveUp | GaveUp | Thm 15.5s | T/O | Inappropriate |
| winograd | WSC003_trophy_too_large | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 1.3s | Thm 18.5s | Thm* 10.3s |
| winograd | WSC005_joan_received_help | yes | Thm 1.8s | Thm 8.7s | GaveUp | Thm 0.6s | Thm 8.1s | Thm* 10.2s |
| winograd | WSC007_paul_not_successful | yes | Thm 2.1s | Thm 2.5s | Thm* 1.9s | Thm 1.9s | Thm 2.6s | Thm* 6.9s |
| winograd | WSC009_lawyer_reluctant_to_repeat | yes | Thm 2.2s | Thm 2.8s | Thm* 2.2s | Thm 0.7s | Thm 2.6s | Thm* 7.3s |
| winograd | WSC010_witness_reluctant_to_answer | yes | Thm 2.6s | Thm 8.4s | Thm* 2.4s | Thm 4.8s | Thm 2.5s | Thm* 20.7s |
| winograd | WSC011_truck_going_fast | yes | Thm 1.7s | Thm 1.7s | Thm* 1.5s | Thm 0.4s | Thm 0.9s | Thm* 3.8s |
| winograd | WSC012_bus_going_slow | yes | Thm 1.8s | Thm 1.9s | Thm* 1.7s | Thm 0.5s | Thm 0.5s | Thm* 4.6s |
| winograd | WSC016_son_so_heavy | yes | Thm 2.6s | Thm 2.4s | Thm* 2.0s | Thm 1.9s | Thm 2.4s | Thm* 6.7s |
| winograd | WSC026_shelf_not_level | yes | Thm 2.9s | Thm 2.5s | Thm* 2.0s | Thm 1.8s | Thm 3.1s | Thm* 7.0s |
| winograd | WSC027_drawing_another_below | yes | Thm 1.6s | Thm 2.0s | GaveUp | Thm 1.3s | Thm 3.1s | Thm* 7.1s |
| winograd | WSC028_drawing_another_above | yes | Thm 2.1s | Thm 2.5s | GaveUp | Thm 1.6s | Thm 3.6s | Thm* 7.3s |
| winograd | WSC029_anna_did_better_studied | yes | Thm 2.6s | Thm 2.3s | Thm* 2.0s | Thm 1.2s | Thm 2.5s | Thm* 6.5s |
| winograd | WSC036_jim_comforted_upset | yes | Thm 2.0s | Thm 2.2s | Thm* 1.9s | Thm 0.8s | Thm 1.8s | Thm* 6.8s |
| winograd | WSC037_sack_above_moved_first | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 1.4s | Thm 3.0s | Thm* 8.1s |
| winograd | WSC038_sack_below_bag_moved_first | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.1s | Thm 0.6s | Thm* 5.0s |
| winograd | WSC040_pete_envies_because_successful | yes | Thm 2.0s | Thm 2.3s | Thm* 1.9s | Thm 1.1s | Thm 5.7s | Thm* 7.1s |
| winograd | WSC042_victims_rescued | yes | Thm 2.1s | Thm 3.6s | Thm* 1.8s | Thm 1.1s | Thm 8.5s | Thm* 6.0s |
| winograd | WSC048_mark_couldnt_understand | yes | Thm 2.5s | Thm 4.6s | Thm* 2.2s | Thm 1.0s | Thm 2.4s | Thm* 16.3s |
| winograd | WSC049_susan_knew_so_told | yes | Thm 1.9s | Thm 3.5s | Thm* 1.5s | Thm 0.7s | Thm 1.0s | Thm* 14.2s |
| winograd | WSC052_uncle_30_years_older | yes | Thm 2.2s | Thm 2.6s | GaveUp | Thm 1.8s | Thm 2.3s | Thm* 8.5s |
| winograd | WSC053_painting_right_of_bookcase | yes | Thm 2.4s | Thm 2.7s | GaveUp | Thm 12.3s | Thm 13.2s | Thm* 7.8s |
| winograd | WSC055_see_garden_through_gap | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 0.5s | Thm* 4.9s |
| winograd | WSC058_hair_removed | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.2s | Thm 2.4s | Thm* 7.0s |
| winograd | WSC059_meeting_was_short | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 1.1s | Thm 0.6s | Thm* 6.4s |
| winograd | WSC062_cant_see_stage | yes | Thm 3.5s | Thm 2.9s | GaveUp | Thm 2.0s | Thm 3.0s | Thm* 8.4s |
| winograd | WSC063_cant_hear_announcement | yes | Thm 2.8s | Thm 3.0s | GaveUp | Thm 1.4s | T/O | Thm* 15.4s |
| winograd | WSC064_cant_hear_over_subway | yes | Thm 2.4s | Thm 2.3s | GaveUp | Thm 1.3s | Thm 3.0s | Thm* 8.2s |
| winograd | WSC067_rag_in_trash | yes | Thm 3.2s | Thm 4.7s | GaveUp | Thm 14.5s | Thm 27.6s | Thm* 15.3s |
| winograd | WSC069_ann_asked_because_forgot | yes | Thm 2.6s | Thm 3.3s | Thm* 2.3s | Thm 1.0s | Thm 8.1s | Thm* 15.5s |
| winograd | WSC072_backpack_lighter | yes | Thm 1.8s | Thm 2.0s | Thm* 1.9s | Thm 0.9s | Thm 0.8s | Thm* 6.1s |
| winograd | WSC074_shelf_too_high | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 2.0s | Thm 2.5s | Thm* 7.6s |
| winograd | WSC075_map_very_good | yes | Thm 2.3s | Thm 2.9s | Thm* 2.5s | Thm 1.9s | Thm 2.5s | Thm* 14.5s |
| winograd | WSC077_bob_generous | yes | Thm 1.9s | Thm 2.1s | Thm* 2.0s | Thm 0.6s | Thm 2.0s | Thm* 5.5s |
| winograd | WSC078_charlie_grateful | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.0s | Thm 0.8s | Thm* 6.0s |
| winograd | WSC082_adam_would_have_lost | yes | Thm 2.0s | Thm 2.2s | Thm* 2.0s | Thm 1.4s | Thm 2.0s | Thm* 7.0s |
| winograd | WSC083_adam_would_be_gone | yes | Thm 1.5s | Thm 1.8s | GaveUp | Thm 0.5s | Thm 0.3s | Thm* 4.5s |
| winograd | WSC085_con_artist_gets_money | yes | Thm 2.0s | Thm 2.4s | Thm* 2.0s | Thm 0.8s | Thm 1.7s | Thm* 5.3s |
| winograd | WSC091_anne_charming_woman | yes | Thm 1.4s | Thm 1.6s | GaveUp | Thm 0.8s | Thm 1.2s | Thm* 4.3s |
| winograd | WSC094_daughter_strange_barking | yes | Thm 2.9s | Thm 2.4s | GaveUp | Thm 2.8s | Thm 35.3s | Thm* 7.6s |
| winograd | WSC095_jim_yelling_unhappy | yes | Thm 2.2s | Thm 2.8s | GaveUp | Thm 2.2s | Thm 3.5s | Thm* 8.1s |
| winograd | WSC096_guy_unknown_unhappy | yes | Thm 1.5s | Thm 1.6s | GaveUp | Thm 0.4s | Thm 0.5s | Thm* 4.9s |
| winograd | WSC100_gum_couldnt_get_out | yes | Thm 2.8s | Thm 4.8s | GaveUp | Thm 2.1s | T/O | Thm* 12.7s |
| winograd | WSC104_roof_repaired | yes | Thm 3.1s | Thm 3.8s | GaveUp | Thm 16.9s | Thm 4.8s | Thm* 15.8s |
| winograd | WSC105_customer_to_police | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 0.5s | Thm 10.5s | Thm* 5.1s |
| winograd | WSC107_john_annoyed | yes | Thm 2.1s | Thm 5.9s | Thm* 2.3s | Thm 1.3s | Thm 18.6s | Thm* 15.5s |
| winograd | WSC111_bob_very_ill | yes | Thm 2.1s | Thm 2.1s | Thm* 2.1s | Thm 1.4s | Thm 1.9s | Thm* 7.9s |
| winograd | WSC112_carl_very_concerned | yes | Thm 2.2s | Thm 2.2s | Thm* 1.8s | Thm 0.6s | Thm 1.5s | Thm* 5.0s |
| winograd | WSC114_parents_snobs | yes | Thm 2.4s | Thm 2.5s | Thm* 2.1s | Thm 1.7s | Thm 2.5s | Thm* 8.7s |
| winograd | WSC118_moving_into_new_house | yes | Thm 1.8s | Thm 2.5s | GaveUp | Thm 1.5s | Thm 12.0s | Thm* 8.0s |
| winograd | WSC121_flute_had_since_child | yes | Thm 1.9s | Thm 2.1s | GaveUp | Thm 0.9s | Thm 1.7s | Thm* 5.7s |
| winograd | WSC123_chair_broken_stand | yes | Thm 2.3s | Thm 6.6s | GaveUp | Thm 1.4s | Thm 2.8s | Thm* 9.1s |
| winograd | WSC127_sara_reads_book | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 11.7s | Thm* 5.7s |
| winograd | WSC129_tide_knocked_castle | yes | Thm 3.4s | Thm 2.9s | GaveUp | Thm 1.7s | T/O | Thm* 9.0s |
| winograd | WSC140_cloud_was_gone | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.2s | Thm 3.3s | Thm* 7.0s |
| winograd | WSC141_lake_safer | yes | Thm 2.0s | Thm 2.1s | Thm* 1.9s | Thm 0.9s | Thm 2.2s | Thm* 7.6s |
| winograd | WSC145_mary_could_work | yes | Thm 2.3s | Thm 2.6s | GaveUp | Thm 1.7s | Thm 16.8s | Thm* 9.7s |
| winograd | WSC149_thomson_travelling | yes | Thm 1.6s | Thm 1.5s | GaveUp | Thm 0.4s | Thm 0.4s | Thm* 3.4s |
| winograd | WSC155_kill_foxes | yes | Thm 2.2s | Thm 2.2s | GaveUp | Thm 0.7s | Thm 6.7s | Thm* 6.3s |
| winograd | WSC162_tina_easier | yes | Thm 2.2s | Thm 2.4s | Thm* 2.0s | Thm 1.6s | Thm 5.5s | Thm* 8.8s |
| winograd | WSC163_fred_got_up | yes | Thm 2.2s | Thm 4.8s | GaveUp | Thm 12.4s | Thm 15.7s | Thm* 9.7s |
| winograd | WSC164_george_got_back | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.8s | Thm 7.3s | Thm* 6.3s |
| winograd | WSC165_turned_on_dishwasher | yes | Thm 2.3s | Thm 2.8s | GaveUp | Thm 1.3s | T/O | Thm* 14.9s |
| winograd | WSC168_great_grandfather_was_remarkable | yes | Thm 2.2s | Thm 2.0s | GaveUp | Thm 1.1s | Thm 2.4s | Thm* 6.6s |
| winograd | WSC169_fred_twelve_years | yes | Thm 1.6s | Thm 2.0s | GaveUp | Thm 0.6s | Thm 1.4s | Thm* 5.2s |
| winograd | WSC172_yakutsk_victorious | yes | Thm 2.8s | Thm 2.6s | GaveUp | Thm 14.2s | Thm 23.0s | Thm* 17.0s |
| winograd | WSC173_minnow_get_away | yes | Thm 1.8s | Thm 1.9s | GaveUp | Thm 1.2s | Thm 0.9s | Thm* 6.8s |
| winograd | WSC174_duck_get_away | yes | Thm 2.3s | Thm 3.1s | GaveUp | Thm 2.8s | Thm 11.5s | Thm* 16.1s |
| winograd | WSC175_archaeologists_hunted_evidence | yes | Thm 2.6s | Thm 2.6s | GaveUp | Thm 2.5s | Thm 16.1s | Thm* 10.5s |
| winograd | WSC176_humans_hunted_deer | yes | Thm 2.9s | Thm 2.8s | GaveUp | Thm 4.9s | Thm 13.3s | Thm* 7.8s |
| winograd | WSC178_fish_appeared | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.3s | Thm 11.6s | Thm* 8.2s |
| winograd | WSC180_stars_cooperative | yes | Thm 2.2s | Thm 2.1s | Thm* 2.0s | Thm 1.3s | Thm 6.2s | Thm* 7.2s |
| winograd | WSC182_gang_run_drug_trade | yes | Thm 3.0s | Thm 11.4s | GaveUp | Thm 4.9s | Thm 3.7s | Thm* 18.2s |
| winograd | WSC186_crutches_unnecessary | yes | T/O | T/O | GaveUp | T/O | T/O | T/O |
| winograd | WSC187_sponsors_minority | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.6s | Thm 2.3s | Thm* 8.5s |
| winograd | WSC189_make_more_oatmeal | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 6.7s |
| winograd | WSC190_make_fewer_chocolate | yes | Thm 2.1s | Thm 2.4s | GaveUp | Thm 1.3s | Thm 0.8s | Thm* 8.4s |
| winograd | WSC191_not_enough_copies | yes | Thm 1.7s | Thm 1.9s | GaveUp | Thm 0.6s | Thm 1.1s | Thm* 6.1s |
| winograd | WSC192_too_many_chairs | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 0.5s | Thm 2.3s | Thm* 7.3s |
| winograd | WSC194_carrot_had_hole | yes | Thm 2.4s | Thm 2.6s | GaveUp | Thm 2.0s | Thm 3.8s | Thm* 9.2s |
| winograd | WSC197_steve_admires_fred | yes | Thm 2.9s | Thm 2.5s | GaveUp | Thm 1.9s | Thm 2.5s | Thm* 9.3s |
| winograd | WSC198_fred_influences_steve | yes | Thm 2.5s | Thm 2.5s | GaveUp | Thm 1.8s | Thm 2.3s | Thm* 8.1s |
| winograd | WSC200_doorway_too_narrow | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 1.9s | Thm 1.2s | Thm* 7.6s |
| winograd | WSC201_sweater_dowdy | yes | Thm 3.7s | Thm 2.5s | GaveUp | Thm 2.2s | Thm 8.6s | Thm* 7.5s |
| winograd | WSC204_john_hired_himself_out | yes | Thm 2.1s | Thm 2.0s | GaveUp | Thm 0.5s | Thm 4.9s | Thm* 6.1s |
| winograd | WSC216_sally_apologized | yes | Thm 2.0s | Thm 2.2s | GaveUp | Thm 1.0s | Thm 2.4s | Thm* 6.1s |
| winograd | WSC218_barman_bathroom_key | yes | Thm 2.8s | Thm 17.0s | GaveUp | Thm 1.3s | Thm 2.8s | T/O |
| winograd | WSC220_bill_dibs_quicker | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.4s | Thm 9.5s | Thm* 8.0s |
| winograd | WSC223_andrea_saw_strip | yes | Thm 2.0s | Thm 2.1s | GaveUp | Thm 0.5s | Thm 0.9s | Thm* 5.3s |
| winograd | WSC224_susan_saw_gear | yes | Thm 1.8s | Thm 2.1s | GaveUp | Thm 0.4s | Thm 0.9s | Thm* 4.7s |
| winograd | WSC229_bill_turn_over | yes | Thm 2.5s | Thm 3.0s | Thm* 2.1s | Thm 1.5s | Thm 2.7s | Thm* 15.3s |
| winograd | WSC230_john_turn_next | yes | Thm 2.6s | Thm 3.1s | Thm* 2.3s | Thm 1.7s | Thm 4.0s | Thm* 15.2s |
| winograd | WSC231_man_shoulders | yes | Thm 2.1s | Thm 2.3s | GaveUp | Thm 1.3s | Thm 14.6s | Thm* 8.0s |
| winograd | WSC232_boy_bunk_bed | yes | Thm 2.1s | Thm 1.9s | GaveUp | Thm 1.4s | Thm 0.9s | Thm* 6.8s |
| winograd | WSC234_girl_patted_back | yes | Thm 2.2s | Thm 2.3s | GaveUp | Thm 1.8s | Thm 10.9s | Thm* 8.9s |
| winograd | WSC236_toby_toy_not_shared | yes | Thm 2.3s | Thm 4.4s | Thm* 2.0s | Thm 1.0s | Thm 1.8s | Thm* 9.5s |
| winograd | WSC237_lily_silence | yes | Thm 2.5s | Thm 3.2s | Thm* 2.1s | Thm 1.8s | Thm 2.5s | Thm* 20.5s |
| winograd | WSC240_timmy_stern_look | yes | Thm 2.8s | T/O | GaveUp | Thm 1.6s | Thm 1.4s | Thm* 17.2s |
| winograd | WSC248_couple_embarrassed | yes | Thm 2.1s | Thm 2.6s | Thm* 2.0s | Thm 1.0s | Thm 2.8s | Thm* 10.0s |
| winograd | WSC250_kate_cancer | yes | Thm 2.8s | Thm 2.8s | Thm* 2.7s | Thm 2.0s | Thm 2.8s | Thm* 15.2s |
| winograd | WSC252_bill_cruel | yes | Thm 1.9s | Thm 2.6s | Thm* 2.3s | Thm 1.2s | Thm 19.5s | Thm* 13.2s |
| winograd | WSC254_eric_eager_because | yes | Thm 1.8s | Thm 1.9s | Thm* 1.6s | Thm 0.5s | Thm 0.9s | Thm* 4.6s |
| winograd | WSC256_jane_not_hungry | yes | Thm 2.2s | Thm 2.4s | Thm* 2.3s | Thm 1.9s | Thm 2.4s | Thm* 12.0s |
| winograd | WSC257_joan_hungry | yes | Thm 2.4s | Thm 2.5s | Thm* 2.3s | Thm 1.7s | Thm 2.4s | Thm* 8.2s |
| winograd | WSC263_shatov_more_popular | yes | Thm 2.1s | Thm 2.3s | Thm* 1.9s | Thm 1.4s | Thm 2.0s | Thm* 7.1s |
| winograd | WSC266_butterfly_wing_broke | yes | Thm 2.2s | Thm 4.3s | Thm* 2.0s | Thm 0.6s | Thm 3.7s | Thm* 6.1s |
| winograd | WSC270_madonnas_boyfriend | yes | Thm 1.8s | Thm 5.3s | GaveUp | Thm 0.6s | Thm 13.0s | Thm* 11.2s |
| winograd | WSC272_rebecca_suspected | yes | Thm 2.2s | Thm 2.4s | GaveUp | Thm 1.3s | Thm 13.4s | Thm* 9.1s |
| winograd | WSC278_alice_good_luck | yes | Thm 2.5s | Thm 2.2s | Thm* 1.9s | Thm 1.6s | Thm 1.9s | Thm* 8.7s |
| winograd | WSC280_ethan_was_it | yes | Thm 2.1s | Thm 2.4s | Thm* 2.2s | Thm 1.6s | Thm 1.9s | Thm* 7.4s |
| winograd | WSC284_old_password_forgettable | yes | Thm 1.9s | Thm 1.9s | GaveUp | Thm 0.8s | Thm 0.6s | Thm* 5.2s |
| winograd | WSC285_new_password_memorable | yes | Thm 1.7s | Thm 1.6s | Thm* 1.7s | Thm 0.6s | Thm 0.4s | Thm* 4.6s |
