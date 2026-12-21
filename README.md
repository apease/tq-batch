# tq-batch: overnight SUMO test-question runs

`tq_batch.py` picks SUMO test questions (`.kif.tq`) at random from the
projects listed in `sources.conf`, runs each on every available prover, and
stops before a time budget runs out.  It then writes a report comparing every TQ across the
provers.  If a prover proves a TQ without using the negated conjecture, the
axioms are inconsistent: the run halts and writes `contradiction.md`, which is
ready to hand to an assistant for diagnosis.

```bash
./tq_batch.py --budget 8h                 # a night's run
./tq_batch.py --list                      # sources and how many TQs each has
./tq_batch.py --budget 30m --timeout 20   # a quick run
```

Overnight, detached from the terminal:

```bash
nohup ./tq_batch.py --budget 8h > runs/nohup.out 2>&1 &
```

Or every weeknight at 22:00 (`crontab -e`):

```
0 22 * * 1-5 cd $HOME/workspace/tq-batch && ./tq_batch.py --budget 9h > runs/cron.out 2>&1
```

## Provers

| `--provers` name | prover | how it is run | conjecture-use check |
|---|---|---|---|
| `embedded` | Vampire linked into Sigma-rs | `sumo test --backend embedded` | proof has a `negated_conjecture` step |
| `e` | E | `sumo test --backend e` | same |
| `native` | SUPr | `sumo test --backend native` | none: SUPr prints no proof (`Thm*`) |
| `cvc5` | cvc5 (CASC package, `~/Programs/CVC5/cvc5---*`) | on `sumo translate --test` output: converted to SMT2 with every assertion named after its TPTP formula, then the package's own strategy schedule (`do_THM_NAR`, or `do_THM_ARI` for TFF with arithmetic) | the unsat core contains the conjecture |
| `iprover` | iProver (`iproveropt`, PATH or `~/workspace/iprover`) | on the same TPTP problem | the proof has a `negated_conjecture` step |
| `leo3` | Leo-III (newest `leo3*.jar` in `~/Programs/LEO-III-STC` or `~/workspace/Leo-III`, or `--leo3`; needs `java`) | on the same TPTP problem, with E as its first-order back end (`-a e=...`) and its own axiom selection off (`--noaxiomselection`) | the proof has a `negated_conjecture` step, but only when Leo-III found the proof itself: when E closed it, the proof cites every clause handed to E, so it is reported unchecked (`Thm*`) |
| `subprocess` | Vampire on PATH (not in the default list) | `sumo test --backend subprocess` | proof has a `negated_conjecture` step |

Leo-III gets a copy of the problem with each negated equality written
`~ (X = Y)` instead of `~X = Y`: both are valid TPTP, but Leo-III's TFF parser
rejects the second.

cvc5, iProver and Leo-III are not Sigma-rs backends.  They get exactly the problem
Sigma-rs would give its own provers: the same SInE selection, the TQ's
assertions and the negated conjecture.  When one of them finds a contradiction, the
axioms it used (from its proof or unsat core) are listed in KIF in
`contradiction.md`, and the TPTP problem is saved next to it.  A proof that
cites no axioms at all (a conjecture Sigma-rs already reduced to, e.g.,
`36 = 36`) is not a contradiction.  Missing provers are skipped, with a note.

## Adding TQs and projects

- New TQs in a listed directory are picked up automatically.
- A new topic project: add one line `NAME DIRECTORY` to `sources.conf`, or
  uncomment its `discover ~/workspace ...` line to add every project under
  `~/workspace` that holds `.kif.tq` files.  See the comments in
  `sources.conf` for `exclude=`, `weight=`, `root=` and `default_kb=`.
- A TQ whose text is identical to one already run in the session is skipped,
  so a test copied into two sources (e.g. `modal/tests` and
  `sumo/tests/Modals`) runs once a night.

Each TQ runs against a knowledge base of exactly the files its `(file F)` lines
name.  A name is looked up in the TQ's own directory and its parents (up to
`~/workspace`), then in `--kb-path` (default `~/workspace/sumo`, its
`development/`, and `~/.sigmakee/KBs`).  A TQ that names no files uses its
source's `default_kb`: `config` means the SUMO KB of
`~/.sigmakee/KBs/config.xml`, with each file taken from `~/workspace/sumo`
when it is there.  Knowledge bases are built once and cached in `cache/`; a
changed file invalidates its cache entry automatically.  Delete `cache/` to
reclaim the space.

## Time budget

Before each TQ the script checks the elapsed time, and starts the TQ only if
its worst case still fits: its time limit (`(time N)` in the TQ, else
`--timeout`, capped by `--max-timeout`) plus a 30 s margin for killing a
prover that ignores its limit.  A TQ too long for what is left is skipped and
others are tried.  The first build of the full config.xml knowledge base
takes about 20 s.

## Output: `runs/STAMP/` (`runs/latest` points to the newest)

| file | contents |
|---|---|
| `report.md` | summary per prover, per source and per proof characteristic, each prover's own proofs, then one row per TQ with each prover's result |
| `results.jsonl` | one line per TQ and prover, written as each finishes (survives a crash) |
| `results.csv` | the same as a table, with each proof's characteristics |
| `logs/SOURCE__TQ.PROVER.log` | the full output of each run, with its command line |
| `contradiction.md` | only after a contradiction: the TQ, its files, the command to reproduce it, the cited axioms with file and line, and the whole proof |

Each run's `report.md`, `results.csv` and `contradiction.md` are kept in git (see `.gitignore`); the logs, saved problems and `results.jsonl` are not.

Statuses: `Thm` = proved with a proof that uses the conjecture; `Thm*` = proved
with no checkable proof (SUPr prints none; Leo-III's proofs closed by E cite
every clause), so not checked; `CONTRA` = proof
without the conjecture from knowledge-base axioms alone; `TQ-CONTRA` = proof
without the conjecture that uses the TQ's own assertions; `WRONG` = proved a
TQ whose `(answer no)` says it must not be.

Only `CONTRA` halts the run: the knowledge base itself is inconsistent.  A
`TQ-CONTRA` means the test's assertions contradict the KB.  Some tests do that
on purpose (`sumo/tests/TQG2` asserts one entity is both mother and father, to
test inconsistency detection), so these are listed in a section of the report
instead.  A proof axiom counts as the TQ's when it matches one of the TQ's
assertions after variables, `-`/`_` and spacing are made uniform.  Exit status 0 = finished, 2 = halted on a contradiction
(`--no-halt` records contradictions and keeps going).

## Proof characteristics

Every proof a prover prints is characterized, and the characteristics are stored
in `results.jsonl` (the `features` field) and in `results.csv`:

| field | meaning |
|---|---|
| `steps` | steps of the proof as printed (Sigma-rs's KIF proof for Vampire and E; the TPTP derivation for iProver and Leo-III; none for cvc5, which gives only its unsat core) |
| `axioms` | inputs the proof uses other than the conjecture, the TQ's own assertions included |
| `symbols` | distinct relations, functions and constants in those axioms and the conjecture |
| `higher_order` | a relation (not a connective) takes a formula as an argument; a list headed by a connective or a lowerCamelCase name counts as a formula, since SUMO names functions in UpperCamelCase |
| `numbers` | a numeric literal appears |
| `arithmetic` | an arithmetic function or comparison appears (`AdditionFn`, `RemainderFn`, `greaterThan`, ..., or TPTP's `$sum`, `$less`, ...) |
| `horn` | every axiom clausifies to clauses with at most one positive literal (worked out without expanding the CNF; true when there are no axioms) |

SUPr prints no proof, and a proof E closes inside Leo-III cites every input,
so neither has characteristics.

The report's **By proof characteristics** matrix places each TQ by one proof
of it: the proof with the fewest steps among those that used the conjecture,
with cvc5's step-less cores coming last. Each cell counts the TQs in that row
that the prover agreed on. **Proofs each prover found** summarizes each
prover's own proofs.

`./tq_batch.py --report runs/STAMP` recomputes the characteristics from a
finished run's logs and rewrites its `report.md`, `results.csv` and
`results.jsonl`. It works on runs made before characteristics were recorded.
Add `--add-from runs/OTHER` (repeatable) to merge another run's results for TQs
the report lacks (matched by TQ text, so a copy under another source counts as
present); their logs are copied in and the report notes what was added.
