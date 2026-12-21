# Contradiction found by tq_batch.py

Prover **cvc5** proved the test question `/home/apease/workspace/sumo/tests/DateTime/Ground/test_wk_feb29_2024.kif.tq` (source `sumo`) with a proof that does **not** use the negated conjecture: the axioms given to the prover are inconsistent on their own.  The batch was halted.

Task: find which axioms (SUMO files, or the project's own .kif files) are inconsistent with each other, decide which one is wrong, and propose a fix (a corrected axiom, or a corrected test).  The proof below lists every axiom it uses with its source file and line.

## Reproduce

```bash
/home/apease/Programs/CVC5/cvc5---1.3.0/cvc5-tptp-to-smt2 -o raw-benchmark --parse-only --lang=tptp --output-lang=smt2 /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.p > /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.smt2
/home/apease/Programs/CVC5/cvc5---1.3.0/cvc5 --lang=smt2 --no-type-checking --no-interactive -q --produce-unsat-cores --dump-unsat-cores --tlimit=12000 --decision=internal --simplification=none --no-inst-no-entail --no-cbqi --full-saturate-quant /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.smt2
```

The database was built from these files, in this order:

```
/home/apease/workspace/sumo/Merge.kif
/home/apease/workspace/sumo/Mid-level-ontology.kif
/home/apease/workspace/sumo/DateTime.kif
/home/apease/workspace/sumo/development/DateTimeReasoning.kif
```

## Axioms the proof cites

None with a source line: the proof's axioms are the test question's own assertions or axioms Sigma-rs derives itself (e.g. from subrelation).

The axioms cvc5 used (its proof or unsat core, mapped back to KIF; the conjecture is not among them):

```lisp
(=> (gregorianYearSpanDays ?Y ?N ?DAYS) (and (greaterThan ?Y 0) (greaterThan ?N 0)))
(=> (and (instance ?Y Integer) (equal (RemainderFn ?Y 4) 0) (or (not (equal (RemainderFn ?Y 100) 0)) (equal (RemainderFn ?Y 400) 0))) (daysInYear ?Y 366))
(=> (weekdayZellerCode ?ROW2 ?ROW3) (instance ?ROW3 Integer))
(=> (daysInYear ?Y ?L) (gregorianYearSpanDays ?Y 1 ?L))
(weekdayZellerCode Saturday 0)
```

The TPTP problem it was given is saved as `/home/apease/workspace/tq-batch/runs/20261221-001709/sumo__test_wk_feb29_2024.p`.

## The test question

```lisp
;; Converted from pstanica/temporal_vampire ground_200_corrected.tff
;; tff(test_wk_feb29_2024, conjecture, ?[N:day_name]: (weekday(ymd(2024, 2, 29), N) & N=thursday)).
(note test_wk_feb29_2024)
(minLang tff)
(time 60)
(file Merge.kif)
(file Mid-level-ontology.kif)
(file DateTime.kif)
(file DateTimeReasoning.kif)
(query
  (exists (?N)
    (and
      (dayOfWeek (DayFn 29 (MonthFn February (YearFn 2024))) ?N)
      (equal ?N Thursday))))
(answer yes)
```

## The proof (prover output)

```
# /home/apease/Programs/CVC5/cvc5---1.3.0/cvc5-tptp-to-smt2 -o raw-benchmark --parse-only --lang=tptp --output-lang=smt2 /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.p > /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.smt2
/home/apease/Programs/CVC5/cvc5---1.3.0/cvc5 --lang=smt2 --no-type-checking --no-interactive -q --produce-unsat-cores --dump-unsat-cores --tlimit=12000 --decision=internal --simplification=none --no-inst-no-entail --no-cbqi --full-saturate-quant /tmp/tqb-tptp-v25z7jf2/test_wk_feb29_2024.smt2
--- --finite-model-find --decision=internal (9000 ms): cvc5 interrupted by timeout.
--- --decision=internal --simplification=none --no-inst-no-entail --no-cbqi --full-saturate-quant (12000 ms): unsat
unsat core: kb_1233285954412354655 kb_12624656268353319627 kb_14604485149907979033 kb_15443599532457095104 kb_16280259572176486279

# Axioms used (KIF):
#   (=> (gregorianYearSpanDays ?Y ?N ?DAYS) (and (greaterThan ?Y 0) (greaterThan ?N 0)))
#   (=> (and (instance ?Y Integer) (equal (RemainderFn ?Y 4) 0) (or (not (equal (RemainderFn ?Y 100) 0)) (equal (RemainderFn ?Y 400) 0))) (daysInYear ?Y 366))
#   (=> (weekdayZellerCode ?ROW2 ?ROW3) (instance ?ROW3 Integer))
#   (=> (daysInYear ?Y ?L) (gregorianYearSpanDays ?Y 1 ?L))
#   (weekdayZellerCode Saturday 0)
```
