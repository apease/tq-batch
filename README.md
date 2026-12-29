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
0 22 * * 1-5 cd $HOME/workspace/tq-batch && ./tq_batch.py --budget 9h --publish > runs/cron.out 2>&1
```

## Provers

| `--provers` name | prover | how it is run | conjecture-use check |
|---|---|---|---|
| `embedded` | Vampire linked into Sigma-rs | `sumo test --backend embedded` | proof has a `negated_conjecture` step |
| `e` | E | `sumo test --backend e` | same |
| `native` | SUPr | `sumo test --backend native` | none: SUPr prints no proof (`Thm*`) |
| `cvc5` | cvc5 (CASC package, `~/Programs/CVC5/cvc5---*`) | on `sumo translate --test` output: converted to SMT2 with every assertion named after its TPTP formula, then the package's own strategy schedule (`do_THM_NAR`, `do_THM_ARI` for TFF with arithmetic, or `do_THM_THF` with `--force-logic=HO_ALL` for THF) | the unsat core contains the conjecture |
| `iprover` | iProver (`iproveropt`, PATH or `~/workspace/iprover`) | on the same TPTP problem | the proof has a `negated_conjecture` step |
| `leo3` | Leo-III (newest `leo3*.jar` in `~/Programs/LEO-III-STC` or `~/workspace/Leo-III`, or `--leo3`; needs `java`) | on the same TPTP problem, with E as its first-order back end (`-a e=...`) and its own axiom selection off (`--noaxiomselection`) | the proof has a `negated_conjecture` step, but only when Leo-III found the proof itself: when E closed it, the proof cites every clause handed to E, so it is reported unchecked (`Thm*`) |
| `subprocess` | standalone Vampire, the `vampire` on PATH | `sumo test --backend subprocess`: Sigma-rs's problem and SInE selection, Vampire's default strategy (its CASC portfolio with `--selection prover`) | proof has a `negated_conjecture` step |
| `tha` | THA-Vampire, Vampire with THF arithmetic (`vampire-tha` on PATH, or `--tha-vampire`) | `sumo test --backend tha` with a sumo that has that backend (`--sumo-tha`, default `~/workspace/sigma-rs-tha/target/release/sumo`): THF with THF arithmetic, Vampire's portfolio | none yet: `sumo test` prints no proof for Vampire's portfolio output, so its proofs are reported unchecked (`Thm*`) |

### Modal THF

The provers that read THF -- cvc5, Leo-III and THA-Vampire, and the `subprocess`
and `embedded` Vampires when `--lang thf` or the TQ's `minLang` is `thf` -- get
Sigma-rs's modal (possible-worlds) THF translation (`--modal true`) whenever the
problem has a modal operator such as `holdsDuring`, `knows` or `modalAttribute`:
in the conjecture, in the TQ's assertions, or in a selected axiom.  In plain THF
a formula argument is a bare truth value, so `(holdsDuring T F)` ignores `T`: a
formula false now makes `holdsDuring` of False true at some time, and an axiom
with a `holdsDuring` antecedent then yields a contradiction.  The modal
translation keeps the formula relative to its time or world.  tq-batch decides
per TQ by writing the modal problem (`sumo translate --test --modal true`) and
looking for the accessibility, neighborhood or guard predicates it declares only
for a modal operator; without them the TQ gets the usual problem.  iProver, E
and SUPr do not read THF and are unaffected.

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
  `sources.conf` for `exclude=`, `weight=`, `root=`, `default_kb=` and `base_kb=`.
- A TQ whose text is identical to one already run in the session is skipped,
  so a test copied into two sources (e.g. `modal/tests` and
  `sumo/tests/Modals`) runs once a night.

Each TQ runs against a knowledge base of exactly the files its `(file F)` lines
name.  A name is looked up in the TQ's own directory and its parents (up to
`~/workspace`), then in `--kb-path` (default `~/workspace/sumo`, its
`development/`, and `~/.sigmakee/KBs`).  A TQ that names no files uses its
source's `default_kb`: `config` means the SUMO KB of
`~/.sigmakee/KBs/config.xml`, with each file taken from `~/workspace/sumo`
when it is there.  A source with `base_kb=config` loads that SUMO KB under
every TQ, and the TQ's `(file F)` lines add to it (the `energy` source works
this way, since its TQs need all of SUMO plus `EnergySystems.kif`).  Knowledge bases are built once and cached in `cache/`; a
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
| `report.md` | the machine the run used, then a summary per prover, per source and per proof characteristic, each prover's own proofs, then one row per TQ with each prover's result |
| `results.jsonl` | one line per TQ and prover, written as each finishes (survives a crash) |
| `results.csv` | the same as a table, with each proof's characteristics |
| `logs/SOURCE__TQ.PROVER.log` | the full output of each run, with its command line |
| `contradiction.md` | only after a contradiction: the TQ, its files, the command to reproduce it, the cited axioms with file and line, and the whole proof |
| `tptp/` | every TQ of the run as TPTP problems (see **TPTP archive** below); only the newest three runs keep theirs |
| `graphs/*.jpg` | prover performance by knowledge-base formulas, knowledge-base symbols and problem size, and a cactus graph of TQs proved against time, drawn with ImageMagick (`magick` or `convert`); `report.md` shows them |
| `leaderboard.html` | the CASC-style results page (see **Leaderboard on github.io** below) |
| `machine.json` | the computer the run used: CPU model, sockets, cores, threads and top clock speed, the CPUs the run may use, memory (total and free at the start), the type, size and free space of the file systems holding the run, the KB cache and the scratch directory, the OS, and the Slurm allocation when there is one.  Host and device names are left out, since reports are published.  `report.md` and the leaderboard show it |
| `comparison.md`, `prover-selection/` | the axiom-selection comparison (see **Who selects the axioms** below): the last quarter of the budget re-runs the run's TQs with `--selection prover` in `prover-selection/`, and `comparison.md` compares the two; `report.md` and the leaderboard show its summary |
| `run.json` | the settings that decide which TQs run and for how long (budget and its split, time limits, random seed, category weights, whether `--tq-list` was used) and each category's number of TQs.  A run from before it was recorded gets one counted when its report is rebuilt or published |
| `previous.md` | this run compared with the previous one (see **Leaderboard** below) |
| `methods.html` | how the run was conducted, linked from the leaderboard |

Each run's `report.md`, `results.csv`, `contradiction.md`, `comparison.md`, `previous.md`, `run.json`, `machine.json`, `graphs/` and `prover-selection/`'s `report.md`, `results.csv` and `machine.json` are kept in git (see `.gitignore`); the logs, `tptp/`, `leaderboard.html` and `results.jsonl` are not.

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

## Who selects the axioms: `--selection`

By default (`--selection sigma`) Sigma-rs's SInE picks the axioms relevant to
each TQ, and every prover is given that selection.  With `--selection prover`,
Sigma-rs sends the whole knowledge base (`sumo test --full-kb`, and
`sumo translate --test --full-kb` for the external provers), and each prover
that can select axioms does so itself:

| prover | its own selection |
|---|---|
| Vampire, standalone (`subprocess`) | yes: its CASC portfolio (`--vampire-portfolio`), whose strategies apply SInE |
| E | yes: Sigma-rs runs it with `--auto`, which includes `--sine=Auto` |
| Leo-III | yes: its relevance filter (`--noaxiomselection` is dropped) |
| Vampire, embedded | no: Sigma-rs runs it with `sine_selection off` |
| SUPr, cvc5, iProver | no |

The report's header names the mode.  Compare a `--selection prover` run with a
default one to see how each prover's own selection does against SInE's.

Every default run does this comparison itself.  It spends the first 75% of
its budget as usual, with Sigma-rs's SInE, then the rest re-running its TQs,
in the order it ran them, with `--selection prover` (in the run's
`prover-selection/`; no TPTP archive).  Since a prover-selection TQ takes
longer, the re-run covers the first part of the run's TQs, and the comparison
counts only those.  It then writes the run's `comparison.md` (as `--compare`
does), and `report.md` and the leaderboard show its summary table.
`--compare-share F` sets the share (default 0.25); `--compare-share 0` turns
it off and gives the run its whole budget.  The comparison is skipped when the
share would be under 20 minutes, after a contradiction halts the run, and when
the run is interrupted.  A run of `--selection prover` does not compare.

## Knowledge-base and problem size

Each result records the size of the TQ's whole knowledge base (`kb`: files,
top-level formulas and distinct symbols, counted from the KIF files and cached
in `cache/`) and the number of axioms in the TPTP problem the provers were
given (`problem_axioms`).  The report has a **By knowledge-base size** table,
sorted by formulas and again by symbols, and a **By problem size** table.
`--report` fills in the KB size of older runs from the cached KB their logs
name.

## Merge only, Merge + MILO, all ontologies: `--make-variants`

    ./tq_batch.py --make-variants [RUN_DIR ...]     # default: every run in runs/

For every TQ some run proved with a KIF proof (Vampire or E, whose proofs cite
each axiom's file and line), this writes three versions to `variants/`:

| version | loads | carries in the TQ itself |
|---|---|---|
| `merge/` | Merge.kif | every axiom the proof cites from other files, plus the declarations (`instance`, `subclass`, `domain`, ...) of their symbols that Merge lacks |
| `milo/` | Merge.kif, Mid-level-ontology.kif | the same, for files other than these two |
| `all/` | every ontology of config.xml, and the TQ's own files | nothing extra |

So an axiom from Economy.kif is written into the Merge and Merge + MILO
versions, and found in Economy.kif in the all-ontologies one.  The versions
show how well SInE (or a prover's own selection) copes when most of the
knowledge base is irrelevant to the proof.  `variants/manifest.json` lists,
for each TQ, the run and proof it came from, the axioms cited per file, how
many were written in per version, and how many proof axioms Sigma-rs derived
itself (these cannot be written in, so a Merge-only version can fail for want
of one).  `sources.conf` lists `variants/` as the grouped source `sine`: the
three versions of a TQ run one after another, as sources `sine-merge`,
`sine-milo` and `sine-all`, and the report compares them in **Merge only, Merge
+ MILO, all ontologies**.  Paths in the generated `(file "...")` lines are
absolute and quoted.  Run `--make-variants` again after new runs to cover more
TQs.

## TPTP archive: `runs/STAMP/tptp/`

Every run archives its TQs as TPTP problems in its own `tptp/`, as each TQ
finishes.  After the run, the `tptp/` of all runs but the newest three are
deleted (`--keep-tptp N` keeps N; `0` keeps all).  Archiving a TQ takes a few
seconds (most of it the whole-KB version), and the time budget allows for it;
`--no-archive` turns it off.  To archive an older run afterwards:

    ./tq_batch.py --archive runs/STAMP/tptp --archive-from runs/STAMP

`--archive DIR` writes to DIR instead, and DIR is never pruned:


    ./tq_batch.py --archive DIR [--archive-from RUN_DIR ...] [--archive-limit N]
    ./tq_batch.py --budget 8h --archive DIR          # archive each TQ as it runs

writes TQs as TPTP problems laid out like the TPTP library:

| path | contents |
|---|---|
| `Problems/SOURCE/NAME+1.p` | the whole knowledge base by `include('Axioms/...')`, then the TQ's own assertions and its conjecture |
| `Problems/SOURCE/NAME+2.p` | self-contained: the axioms Sigma-rs's SInE selected, as the provers are given them |
| `Axioms/STEM+N.ax` | one file per ontology file (a project's own files are prefixed with the project, e.g. `winograd_background+0.ax`), one of axioms Sigma-rs derives (`SUMO_derived`), and for tff/thf one of type declarations (`SUMO_types`) |
| `Axioms/index.json` | which axiom files hold which ontology file's formulas |

`+` is TPTP's form character for fof; tff uses `_` and thf `^`.  Problems share
axiom files: one is reused when it holds all but a few of a problem's formulas
from that ontology file (compared without their names, which Sigma-rs numbers
per knowledge base), and the few it lacks go into the problem; a new version
is written only when that fails.  Each problem's header gives its domain (the
source), the TQ's comments as `% English`, its source path and `% Status`
(`Theorem` for `(answer yes)`).  Set `$TPTP` to DIR, or give a prover
`--include DIR`, so the includes resolve.  Without `--budget` nothing is
proved: the TQs of every source (or of the `--archive-from` runs) are archived,
about 2 s each on a Merge + MILO knowledge base.

## Leaderboard on github.io: `--publish`

    ./tq_batch.py --publish                    # runs/latest
    ./tq_batch.py --publish runs/STAMP --dry-run   # build it in runs/STAMP/site, push nothing
    ./tq_batch.py --budget 8h --publish        # publish the new run when it finishes

Every run writes `leaderboard.html`, laid out like CASC's division summaries
(tptp.org/CASC): a table for all TQs and one per source, provers ranked by TQs
solved (1st, 2nd and 3rd place in blue, green and yellow), with rows
`Solved/N` (TQs expected yes that it proved), `Solutions/N` (of those, proofs
checked to use the conjecture), the average time over solved TQs and
`Wrong/M` (TQs expected no that it proved).  Then the graphs, and one row per
TQ, with each prover's time or status and links to its SInE and whole-KB TPTP
problems.

The page also has:

- at the top, a link to `methods.html`, which describes how the run was
  conducted: how TQs were drawn from the categories, how each TQ's time limit
  was set for every prover, how the budget was spent, and how results are
  checked, with the run's own settings and random seed;
- a table of the TQs each category holds and how many the run selected;
- a histogram of each prover's share of TQs proved on `sine-merge`,
  `sine-milo` and `sine-all`, in that order, above those three tables.  Every
  table and list orders the three versions the same way;
- the changes since the previous run: the summary of `previous.md` (the
  newest earlier run in the same `runs/` directory that shares a TQ with this
  one, so a short test run that shares none is passed over, compared on the
  TQs both ran, as `--compare` does) and every TQ where a prover's agreement with the
  expected answer flipped.  `report.md` has the same sections.

`--publish` pushes the page, its graphs and the run's TPTP problems to the
repository's `gh-pages` branch, and turns on GitHub Pages for it the first
time: https://apease.github.io/tq-batch/.  Publishing a new run replaces the
branch with a single commit, so older runs' problems do not pile up in the
repository.  Republishing the run the site already shows (after changing the
page, say) is a partial commit on top of it: tq-batch fetches only the live
branch's file list, and git uploads only the files whose content changed,
usually `index.html` and a few small files, in seconds instead of the many
minutes a full upload of the problems takes.  The gzipped problems are built
byte for byte the same each time, so they are not sent again.
`--publish-mode partial` makes any publish a partial commit (useful when a new
run's problems mostly match the live ones), `--publish-mode full` always
replaces the branch, and the default `auto` chooses as above.  The site is
still built in full locally, which takes a couple of minutes for a large run.
A push that stays under 10 KB/s for a minute is abandoned and retried, up to
three times.  It keeps
well under GitHub's limits (1 GB per Pages site, repositories ideally under 1
GB, files under 100 MB):

- problems and axiom files are published gzipped (`.p.gz`, `.ax.gz`).
- the site is capped at `--site-cap` (250 MB), compressed.  Every TQ's SInE problem (what
  the provers were given) goes in first, then whole-KB problems with the axiom
  files they include, while they fit; the page says how many were left out.
- it refuses to push when the repository's size on GitHub (`gh repo view
  --json diskUsage`) plus the site would pass `--repo-cap` (500 MB), or when
  any file is over 50 MB.

Pushing needs `git push` access to `origin`; turning on Pages needs `gh`.

## Running on hamming (the fsg partition)

`hamming/` installs tq-batch and its provers on NPS's hamming cluster and runs
it nightly on the fsg node (compute-3-12: 256 CPUs, 1.5 TB of memory) as a
Slurm job.  hamming's nodes run CentOS 7, whose glibc (2.17) is too old for
binaries built on a current laptop, so the provers are built there, with
conda-forge compilers that target glibc 2.17.

| file | what it does |
|---|---|
| `hamming/install.sh` | `fetch` (needs internet): a conda environment from `hamming/environment.yml`, Rust (rustup), OCaml (opam) for iProver, and clones of sumo, the test projects, Sigma-rs (`main`, and `feat/thf-arith` for THA-Vampire), Vampire, THA-Vampire and iProver.  `build` (offline): `sumo`, its THA build, Vampire, THA-Vampire and iProver.  `check`: runs one TQ on every prover and lists what is missing.  No argument does all three |
| `hamming/stage.sh` | run on the laptop: copies what cannot be downloaded (cvc5's CASC package, Leo-III's jar, E, the THA test corpus) and `config.xml`, with the laptop's home directory replaced by hamming's |
| `hamming/env.sh` | sourced before running tq-batch: activates the environment and puts the knowledge-base cache (`$TQB_CACHE`) and the provers' scratch files (`$TMPDIR`) on the node's local disk |
| `hamming/tq-batch.sbatch` | a night's run on fsg (16 CPUs, 96 GB, 10 hours, `--budget 9h`); it queues the next weeknight's run at 22:00 before it starts |

Home directories on hamming are small, so `~/workspace`, `~/Programs` and
`~/.sigmakee` are links into `/data/$USER`, which is backed up.  Setup, once:

```bash
# on hamming's submit node (ssh USER@SUBMIT-NODE)
git clone https://github.com/apease/tq-batch /data/$USER/workspace/tq-batch
srun --partition=fsg --cpus-per-task=64 --mem=64G --time=6:00:00 --pty bash
/data/$USER/workspace/tq-batch/hamming/install.sh fetch
/data/$USER/workspace/tq-batch/hamming/install.sh build
```

The first build takes an hour or more (opam compiles Z3 for iProver).  If fsg
cannot reach the internet, run `install.sh fetch` on the submit node instead
and only `build` on fsg.  Then, on the laptop and back on hamming:

```bash
hamming/stage.sh USER@SUBMIT-NODE                 # laptop
~/workspace/tq-batch/hamming/install.sh check     # hamming, inside srun
sbatch --begin=22:00 ~/workspace/tq-batch/hamming/tq-batch.sbatch
```

`squeue --me` shows the queued run, `scancel --name=tq-batch` stops the
chain, and each night's log is in `/data/$USER/tq-batch-logs/`.  To publish
each run to github.io from hamming, run `gh auth login` once and submit with
`sbatch --export=ALL,TQB_PUBLISH=1 ...`.  Settings such as `TQB_DATA`,
`SUMO_BRANCH` and `VAMPIRE_REF` are described at the top of `install.sh`; the
first run saves them in `~/.tq-batch.conf`.

## Comparing two runs: `--tq-list` and `--compare`

    ./tq_batch.py --budget 6h --selection prover --no-halt          # run B: random TQs
    ./tq_batch.py --budget 3h --tq-list runs/B --no-halt            # run A: the same TQs, with SInE
    ./tq_batch.py --compare runs/A runs/B                           # writes runs/B/comparison.md

`--tq-list` runs exactly the TQs of a run directory, in the order it ran them
(or those of a file of TQ paths, one per line), instead of picking at random.
`--compare` counts only the TQs both runs ran, and gives each prover's results
in A and in B: overall with median times, by source, by knowledge-base size,
by version (Merge only, Merge + MILO, all ontologies) and by the size of A's
problem, then lists every TQ whose result changed.  Run the slower setting
first (`--selection prover` takes several times longer per TQ), so the
faster one can repeat all of its TQs.
