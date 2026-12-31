#!/usr/bin/env python3
"""tq_batch.py -- run randomly chosen SUMO test questions on every Sigma-rs prover
until a time budget is spent; meant to run overnight.

  ./tq_batch.py --budget 8h [options]

Provers: Sigma-rs's own backends (embedded Vampire, E, SUPr, Vampire on PATH
as "subprocess", and THA-Vampire, Vampire with THF arithmetic, as "tha"), plus cvc5, iProver and Leo-III, which Sigma-rs does not drive: they
are given the TPTP problem Sigma-rs would send (`sumo translate --test`: the same
SInE selection, assertions and negated conjecture) and run directly.  cvc5 runs
the strategy schedule of its CASC package (do_THM_NAR, or do_THM_ARI for TFF
with arithmetic) with every assertion named, so its unsat core shows whether the
conjecture was used; iProver's proof shows it by the negated_conjecture role.
Leo-III runs with E as its first-order back end and its own axiom selection off;
a proof that E closed lists every clause it was given, so only a proof Leo-III
found itself is checked for use of the conjecture.

Each round picks a source from sources.conf (by weight), then a TQ in it that
has not been run yet this session (when every TQ of a source has run, that
source starts over in a new random order).  The TQ runs on every available
prover at once, each with its own copy of the knowledge base.  Before each TQ
the elapsed time is checked: a TQ is started only if its worst case (its time
limit plus a kill margin) still fits in the budget.

Every TQ is run against a knowledge base of exactly the files its (file F)
lines name (resolved against its project, then the SUMO directory), or the
source's default_kb when it names none.  Knowledge bases are built once and
cached in cache/, keyed by their files and the files' modification times.

Results go to runs/STAMP/ (and runs/latest):
  results.jsonl   one line per TQ and prover, written as it finishes
  results.csv     the same, as a table
  logs/           each run's full output
  report.md       the comparison tables (per prover, per source, per proof
                  characteristic), written at the end
  contradiction.md
                  written, and the batch halted, when a prover proves a TQ
                  with a proof that does not use the negated conjecture: the
                  axioms are inconsistent.  It holds the TQ, the knowledge base,
                  the command to reproduce it and the whole proof, with the
                  source line of every axiom.

Other modes (see README.md): --selection prover sends the whole KB and lets
provers select their own axioms; --make-variants writes Merge-only,
Merge+MILO and all-ontologies versions of proved TQs; --archive DIR writes TQs
as TPTP problems with shared axiom files; --report RUN_DIR rewrites a report.

Exit status: 0 when the budget ran out or every TQ ran, 2 on a contradiction,
1 on an error.
"""
import argparse, csv, datetime, glob, hashlib, json, os, random, re, shlex, shutil
import signal, subprocess, sys, tempfile, threading, time
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tqkb  # noqa: E402
import tqsite  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")
# Built knowledge bases; $TQB_CACHE moves them (e.g. to a compute node's local disk).
CACHE = os.environ.get("TQB_CACHE") or os.path.join(HERE, "cache")
SHORT = {"Theorem": "Thm", "Unsatisfiable": "Unsat", "ContradictoryAxioms": "CONTRA",
         "TQContradiction": "TQ-CONTRA",
         "CounterSatisfiable": "CSat", "Satisfiable": "Sat", "Timeout": "T/O",
         "GaveUp": "GaveUp", "Hang": "Hang", "Error": "Error"}
PROVER_NAMES = {"embedded": "Vampire (embedded)", "subprocess": "Vampire (subprocess)",
                "e": "E", "native": "SUPr", "cvc5": "cvc5", "iprover": "iProver",
                "leo3": "Leo-III", "tha": "THA-Vampire"}
# Provers Sigma-rs does not drive itself: they get the TPTP problem Sigma-rs
# would send (`sumo translate --test`, same SInE selection) and run directly.
EXTERNAL = ("cvc5", "iprover", "leo3")
# Provers that read THF: they get Sigma-rs's modal (possible-worlds) THF when the
# problem has a modal operator.  Sigma-rs's own Vampire backends read THF only
# when the run or the TQ's minLang asks for it.
THF_READERS = ("cvc5", "leo3", "tha")
SIGMA_VAMPIRES = ("subprocess", "embedded")
PROVED = ("Theorem", "Unsatisfiable")
SELECTION_TEXT = {
    "sigma": "Sigma-rs's SInE selects the axioms; every prover gets that selection",
    "prover": "Sigma-rs sends the whole KB (--full-kb, no SInE); Vampire's portfolio (the "
              "subprocess backend), E (--auto, which includes --sine=Auto) and Leo-III (its "
              "relevance filter) select their own axioms; embedded Vampire (SInE off inside "
              "Sigma-rs), SUPr, cvc5 and iProver get the whole KB"}
VARIANTS = tqsite.VARIANTS
COMPARE_SHARE = 0.25     # of the budget, for the --selection prover comparison
COMPARE_MIN = 20 * 60    # a smaller share is not worth a comparison
COMPARE_DIR = "prover-selection"
# Options a comparison run inherits from its parent run.
INHERITED = ("sources", "provers", "tha_vampire", "sumo_tha", "cvc5_dir", "iprover", "leo3", "timeout",
             "max_timeout", "lang", "sumo", "kbdir", "kb_path", "config", "eprover")
tqsite.PROVER_NAMES.update(PROVER_NAMES)
tqsite.SHORT.update(SHORT)


# ------------------------------------------------------------------ helpers

def log(msg):
    print(f"[{datetime.datetime.now():%H:%M:%S}] {msg}", flush=True)


def parse_duration(text):
    """'8h', '90m', '2h30m', '45s' or plain seconds -> seconds."""
    if re.fullmatch(r"\d+(\.\d+)?", text):
        return float(text)
    parts = re.findall(r"(\d+(?:\.\d+)?)([hms])", text)
    if not parts or "".join(a + b for a, b in parts) != text:
        raise argparse.ArgumentTypeError(f"bad duration {text!r} (use e.g. 8h, 90m, 2h30m)")
    return sum(float(n) * {"h": 3600, "m": 60, "s": 1}[u] for n, u in parts)


def fmt_dur(s):
    s = int(s)
    return f"{s // 3600}h{s % 3600 // 60:02d}m" if s >= 3600 else f"{s // 60}m{s % 60:02d}s"


def expand(p):
    return os.path.abspath(os.path.expanduser(p))


# ------------------------------------------------------------------ machine

def _read(path):
    try:
        with open(path) as fh:
            return fh.read()
    except OSError:
        return ""


def _cpu():
    model, sockets, cores, mhz = None, set(), set(), []
    phys = None
    for line in _read("/proc/cpuinfo").splitlines():
        key, _, val = (s.strip() for s in line.partition(":"))
        if key in ("model name", "Processor") and not model:
            model = val
        elif key == "physical id":
            phys = val
            sockets.add(val)
        elif key == "core id":
            cores.add((phys, val))
        elif key == "cpu MHz":
            mhz.append(float(val))
    max_khz = _read("/sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq").strip()
    try:
        usable = len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        usable = None
    return {"model": model or "unknown", "sockets": len(sockets) or None,
            "cores": len(cores) or None, "threads": os.cpu_count(), "usable": usable,
            "max_mhz": int(max_khz) // 1000 if max_khz.isdigit() else (round(max(mhz)) if mhz else None)}


def _memory():
    info = {}
    for line in _read("/proc/meminfo").splitlines():
        key, _, val = line.partition(":")
        if key in ("MemTotal", "MemAvailable") and val.split():
            info[key] = int(val.split()[0]) * 1024
    return {"total": info.get("MemTotal"), "available": info.get("MemAvailable")}


def _block_kind(dev):
    """'SSD', 'HDD' or None for the block device holding a mount (a partition's parent disk)."""
    name = os.path.basename(os.path.realpath(dev)) if dev.startswith("/dev/") else ""
    if not name:
        return None
    sys_dir = os.path.realpath(f"/sys/class/block/{name}")
    for d in (sys_dir, os.path.dirname(sys_dir)):
        rota = _read(os.path.join(d, "queue", "rotational")).strip()
        if rota:
            return "HDD" if rota == "1" else "SSD"
    return None


def _storage(path):
    """File-system type, size, free space and disk kind for the file system holding path."""
    path = os.path.realpath(path)
    best = ("", "", "")
    for line in _read("/proc/mounts").splitlines():
        parts = line.split()
        if len(parts) < 3:
            continue
        dev, mnt, fstype = parts[0], parts[1].replace("\\040", " "), parts[2]
        if (path == mnt or path.startswith(mnt.rstrip("/") + "/")) and len(mnt) >= len(best[1]):
            best = (dev, mnt, fstype)
    try:
        st = os.statvfs(path)
        total, free = st.f_blocks * st.f_frsize, st.f_bavail * st.f_frsize
    except OSError:
        total = free = None
    return {"fstype": best[2] or None, "kind": _block_kind(best[0]), "total": total, "free": free}


def _os_name():
    for line in _read("/etc/os-release").splitlines():
        if line.startswith("PRETTY_NAME="):
            return line.split("=", 1)[1].strip().strip('"')
    return None


def machine_info(dirs):
    """The hardware and OS a run uses: CPU, memory, the storage holding each of dirs
    ({label: path}), and the Slurm allocation when there is one.  No host or device
    names, since reports are published."""
    u = os.uname()
    info = {"cpu": _cpu(), "memory": _memory(),
            "storage": {label: _storage(p) for label, p in dirs.items() if os.path.exists(p)},
            "os": {"name": _os_name() or u.sysname, "kernel": f"{u.sysname} {u.release}",
                   "arch": u.machine, "python": ".".join(map(str, sys.version_info[:3]))}}
    if os.environ.get("SLURM_JOB_ID"):
        mem = os.environ.get("SLURM_MEM_PER_NODE")
        info["slurm"] = {"partition": os.environ.get("SLURM_JOB_PARTITION"),
                         "cpus": os.environ.get("SLURM_CPUS_PER_TASK") or os.environ.get("SLURM_CPUS_ON_NODE"),
                         "mem": int(mem) * 2**20 if mem and mem.isdigit() else None}
    return info


def load_machine(run_dir):
    """The machine.json a run recorded, or None for runs from before it was recorded."""
    try:
        with open(os.path.join(run_dir, "machine.json")) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


# ------------------------------------------------------------------ sources

class Source:
    def __init__(self, name, directory, opts):
        self.name, self.dir, self.opts = name, expand(directory), opts
        self.exclude = set(filter(None, opts.get("exclude", "").split(",")))
        self.include = set(filter(None, opts.get("include", "").split(",")))
        self.weight = float(opts.get("weight", 1))
        # grouped=yes: the directory holds one subdirectory per version of each
        # TQ (e.g. variants/merge, variants/milo, variants/all); when one is
        # picked the others run right after it, and each version is reported
        # as a source of its own, NAME-SUBDIR.
        self.grouped = opts.get("grouped", "no").lower() in ("yes", "true", "1")
        self.tqs, self.queue = [], []

    def label(self, tq):
        if not self.grouped:
            return self.name
        rel = os.path.relpath(tq, self.dir).split(os.sep)
        return f"{self.name}-{rel[0]}" if len(rel) > 1 else self.name

    def siblings(self, tq):
        rel = os.path.relpath(tq, self.dir).split(os.sep)
        if len(rel) < 2:
            return []
        tail = os.path.join(*rel[1:])
        return [p for p in (os.path.join(self.dir, d, tail) for d in sorted(os.listdir(self.dir)))
                if p != tq and os.path.isfile(p)]

    def scan(self):
        out = []
        for d, subdirs, files in os.walk(self.dir):
            top = d == self.dir and self.include
            subdirs[:] = sorted(s for s in subdirs if s not in self.exclude and not s.startswith(".")
                                and (not top or s in self.include))
            if not top:
                out += [os.path.join(d, f) for f in files if f.endswith(".kif.tq")]
        self.tqs = sorted(out)
        return self.tqs

    def next_tq(self, rng):
        if not self.queue:
            self.queue = self.tqs[:]
            rng.shuffle(self.queue)
        return self.queue.pop()


def read_sources(path):
    sources, discovers = [], []
    for n, line in enumerate(open(path), 1):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        words = shlex.split(line)
        opts = dict(w.split("=", 1) for w in words if "=" in w)
        args = [w for w in words if "=" not in w]
        if args[0] == "discover" and len(args) == 2:
            discovers.append((args[1], opts))
        elif len(args) == 2:
            sources.append(Source(args[0], args[1], opts))
        else:
            sys.exit(f"{path}:{n}: expected 'NAME DIRECTORY [key=value ...]' or 'discover PARENT ...'")
    listed = {s.dir for s in sources}
    for parent, opts in discovers:
        skip = set(filter(None, opts.get("exclude", "").split(",")))
        sub = {k: v for k, v in opts.items() if k != "exclude"}
        for d in sorted(glob.glob(os.path.join(expand(parent), "*"))):
            name = os.path.basename(d)
            if not os.path.isdir(d) or name in skip or name.startswith("."):
                continue
            if any(d == l or l.startswith(d + os.sep) or d.startswith(l + os.sep) for l in listed):
                continue
            if Source(name, d, sub).scan():
                sources.append(Source(name, d, sub))
                listed.add(d)
    return sources


# ------------------------------------------------------------------ test questions

META = re.compile(r"^\((file|include|time|answer|minLang|note)\s+([^)]*)\)", re.M)


def tq_meta(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    meta = {"files": [], "time": None, "answer": None, "lang": None}
    for key, val in META.findall(text):
        val = val.strip().strip('"')
        if key in ("file", "include"):
            meta["files"].append(val)
        elif key == "time":
            try:
                meta["time"] = float(val)
            except ValueError:
                pass
        elif key == "answer":
            meta["answer"] = val.split()[0].lower()
        elif key == "minLang":
            meta["lang"] = val
    return meta


TQ_META_HEADS = {"note", "time", "file", "include", "answer", "category", "minLang", "query",
                 "status", "documentation"}


def norm_kif(text):
    """Comparable form of a KIF formula: variables, '-' versus '_' (Sigma-rs
    renames Entity2-1 to Entity2_1) and spacing are made uniform."""
    text = re.sub(r"\?[A-Za-z0-9_-]+", "?V", text)
    return re.sub(r"\s+", " ", text.replace("-", "_")).replace("( ", "(").replace(" )", ")").strip()


def tq_assertions(path):
    """The normalized top-level assertions of a TQ (no meta-predicates, no query)."""
    text = re.sub(r";[^\n]*", "", open(path, encoding="utf-8", errors="replace").read())
    out, depth, start = set(), 0, None
    for i, c in enumerate(text):
        if c == "(":
            if depth == 0:
                start = i
            depth += 1
        elif c == ")" and depth:
            depth -= 1
            if depth == 0:
                form = text[start:i + 1]
                head = re.match(r"\(\s*([^\s()]+)", form)
                if head and head.group(1) not in TQ_META_HEADS:
                    out.add(norm_kif(form))
    return out


def sigma_proof_axioms(text):
    """The formulas of the [axiom] steps of a Sigma-rs proof (SUO-KIF form)."""
    body = text[text.find("Proof (SUO-KIF)"):] if "Proof (SUO-KIF)" in text else ""
    steps = re.split(r"\n\s*\d+\. \[", body)
    out = []
    for st in steps[1:]:
        tag, _, rest = st.partition("]")
        if tag == "axiom":
            out.append(rest.split("\n        ->")[0].strip())
    return out


# ------------------------------------------------------------------ proof characteristics

LOGICAL = {"and", "or", "not", "=>", "<=>", "forall", "exists", "equal"}
QUANT = {"forall", "exists"}
ARITH_KIF = {"AdditionFn", "SubtractionFn", "MultiplicationFn", "DivisionFn", "RemainderFn",
             "FloorFn", "CeilingFn", "RoundFn", "AbsoluteValueFn", "ExponentiationFn",
             "SquareRootFn", "MaxFn", "MinFn", "SuccessorFn", "PredecessorFn", "ReciprocalFn",
             "greaterThan", "lessThan", "greaterThanOrEqualTo", "lessThanOrEqualTo"}
KIF_TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()"]+')
NUMBER = re.compile(r"-?\d+(\.\d+)?([eE]-?\d+)?$")


def kif_parse(text):
    """Every top-level form of a KIF text as nested lists of token strings."""
    out, stack = [], [[]]
    for tok in KIF_TOKEN.findall(re.sub(r";[^\n]*", "", text)):
        if tok == "(":
            stack.append([])
        elif tok == ")":
            if len(stack) > 1:
                f = stack.pop()
                stack[-1].append(f)
        else:
            stack[-1].append(tok)
    return [f for f in stack[0] if isinstance(f, list)]


def _atoms(form):
    """The symbol tokens of a parsed form."""
    if isinstance(form, str):
        return [form]
    return [t for x in form for t in _atoms(x)]


def kif_symbols(form):
    """The non-logical constants of a form: relations, functions and instances;
    no variables, connectives, numbers or strings."""
    return {t for t in _atoms(form) if t[0] not in "?@\"" and t not in LOGICAL and not NUMBER.match(t)}


def _is_formula(x):
    """Is this argument a formula?  SUMO names relations in lowerCamelCase and
    functions in UpperCamelCase, so a list headed by a connective or a lowercase
    constant is a formula, and one headed by an uppercase name is a term."""
    return isinstance(x, list) and bool(x) and isinstance(x[0], str) and (
        x[0] in LOGICAL or (x[0][0].islower() and x[0][0] not in "?@"))


def kif_higher_order(form, top=True):
    """Does a relation (not a connective) take a formula as an argument?"""
    if not isinstance(form, list) or not form:
        return False
    head = form[0]
    if isinstance(head, str) and head in QUANT:
        return any(kif_higher_order(x) for x in form[2:])
    if isinstance(head, str) and head in LOGICAL and head != "equal":
        return any(kif_higher_order(x) for x in form[1:])
    return any(_is_formula(x) or kif_higher_order(x, False) for x in form[1:])


def _max_pos(f, pos=True):
    """The most positive literals in any clause of the CNF of f (under the given
    polarity), computed without expanding the CNF.  f is Horn when this is <= 1."""
    if not isinstance(f, list) or not f or not isinstance(f[0], str) or f[0] not in LOGICAL - {"equal"}:
        return 1 if pos else 0
    h, a = f[0], f[1:]
    if h in QUANT:
        return max((_max_pos(x, pos) for x in a[1:]), default=0)
    if h == "not":
        return _max_pos(a[0], not pos) if a else 0
    if h == "and":
        vals = [_max_pos(x, pos) for x in a]
        return (max(vals, default=0) if pos else sum(vals))
    if h == "or":
        vals = [_max_pos(x, pos) for x in a]
        return (sum(vals) if pos else max(vals, default=0))
    if h == "=>" and len(a) == 2:
        return (_max_pos(a[0], False) + _max_pos(a[1], True) if pos
                else max(_max_pos(a[0], True), _max_pos(a[1], False)))
    if h == "<=>" and len(a) == 2:
        p, q = a
        if pos:
            return max(_max_pos(p, False) + _max_pos(q, True), _max_pos(q, False) + _max_pos(p, True))
        return max(_max_pos(p, True), _max_pos(q, False)) + max(_max_pos(p, False), _max_pos(q, True))
    return 1 if pos else 0


def kif_horn(form):
    return _max_pos(form) <= 1


def tq_query(path):
    """The (query ...) form of a TQ, parsed, or None."""
    for f in kif_parse(open(path, encoding="utf-8", errors="replace").read()):
        if f and f[0] == "query" and len(f) > 1:
            return f[1]
    return None


ARITH_OP = re.compile(r"\$(sum|difference|product|quotient(_[eft])?|remainder_[eft]|less|lesseq|greater"
                      r"|greatereq|uminus|floor|ceiling|truncate|round|to_int|to_rat|to_real)\b")


def proof_text(text):
    """The TPTP proof section of a log (iProver, Leo-III), or ''."""
    return text[text.find("SZS output start"):text.find("SZS output end")] if "SZS output start" in text else ""


TPTP_STEP = re.compile(r"^\s*(?:fof|cnf|tff|thf)\(\s*[\w']+\s*,\s*(\w+)\s*,", re.M)


def proof_record(backend, text):
    """(steps, axiom KIF texts) of the proof in a prover's log, or (None, None)
    when the log holds no proof that can be read.  steps is None when the prover
    gives only the axioms (cvc5's unsat core)."""
    if "Proof (SUO-KIF)" in text:                                  # Sigma-rs: Vampire, E
        body = text[text.find("Proof (SUO-KIF)"):]
        steps = len(re.findall(r"^\s*\d+\. \[", body, re.M))
        return steps, sigma_proof_axioms(text)
    used = []
    if "# Axioms used (KIF):" in text:
        for line in text.split("# Axioms used (KIF):", 1)[1].splitlines():
            if line.startswith("#   "):
                used.append(line[4:].strip())
    if "SZS output start" in text:                                 # iProver, Leo-III
        proof = text[text.find("SZS output start"):text.find("SZS output end")]
        if "inference(e," in proof:                                 # closed by E inside Leo-III
            return None, None
        steps = sum(1 for role in TPTP_STEP.findall(proof) if role != "type")
        return steps, used
    if "unsat core:" in text:                                      # cvc5
        return None, used
    return None, None


def proof_features(backend, text, query):
    """The characteristics of the proof in a log, or None if there is none.
    Axioms are the proof's inputs other than the conjecture (the TQ's own
    assertions included); symbols, numbers, arithmetic and higher-order use are
    taken over the axioms and the conjecture; Horn over the axioms alone."""
    steps, used = proof_record(backend, text)
    if used is None:
        return None
    forms = [f for a in used for f in kif_parse(a)[:1]]
    allf = forms + ([query] if query is not None else [])
    toks = [t for f in allf for t in _atoms(f)]
    return {"steps": steps, "axioms": len(used),
            "symbols": len(set().union(*[kif_symbols(f) for f in allf])) if allf else None,
            "higher_order": any(kif_higher_order(f) for f in allf),
            "numbers": any(NUMBER.match(t) for t in toks),
            "arithmetic": any(t in ARITH_KIF for t in toks) or bool(ARITH_OP.search(proof_text(text))),
            "horn": all(kif_horn(f) for f in forms)}          # vacuously true with no axioms


def config_kb_files(config_path, kbdir):
    """The SUMO KB constituents of config.xml, each taken from KBDIR when a file of
    that name is there (the working copy), else from the path config.xml gives."""
    root = ET.parse(config_path).getroot()
    out = []
    for kb in root.iter("kb"):
        if kb.get("name") != "SUMO":
            continue
        for c in kb.iter("constituent"):
            p = c.get("filename")
            local = os.path.join(kbdir, os.path.basename(p))
            out.append(local if os.path.exists(local) else p)
    return [p for p in out if os.path.exists(p)]


def resolve_files(tq, names, source, kbpath):
    """Absolute paths for a TQ's (file F) names, or (None, missing-name).  A name
    is looked up in the source's root, then in the TQ's directory and its
    ancestors up to ~/workspace, then in each directory of kbpath."""
    root = expand(source.opts["root"]) if "root" in source.opts else None
    stop = os.path.join(HOME, "workspace")
    out = []
    for name in names:
        if os.path.isabs(expand(name)):
            # Variants name files by absolute path; on another machine the
            # same tree is under that machine's home directory.
            here = next((p for p in (expand(name), re.sub(r"^/home/[^/]+", HOME, expand(name)))
                         if os.path.exists(p)), None)
            if here:
                out.append(here); continue
        cands = []
        if root:
            cands.append(os.path.join(root, name))
        d = os.path.dirname(tq)
        while True:
            cands.append(os.path.join(d, name))
            if d in (stop, "/") or os.path.dirname(d) == d:
                break
            d = os.path.dirname(d)
        cands += [os.path.join(k, name) for k in kbpath]
        hit = next((c for c in cands if os.path.isfile(c)), None)
        if hit is None:
            return None, name
        out.append(hit)
    return out, None


class KBCache:
    def __init__(self, sumo, cachedir):
        self.sumo, self.dir, self.lock = sumo, cachedir, threading.Lock()
        os.makedirs(cachedir, exist_ok=True)

    def get(self, files):
        key = hashlib.sha1("\n".join(f"{f}\t{os.path.getmtime(f)}" for f in files).encode()).hexdigest()[:16]
        db = os.path.join(self.dir, key + ".lmdb")
        with self.lock:
            if os.path.exists(os.path.join(db, "data.mdb")):
                return db, None
            shutil.rmtree(db, ignore_errors=True)
            args = [self.sumo, "-q", "--db", db, "load"]
            for f in files:
                args += ["-f", f]
            t = time.time()
            r = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, text=True)
            if r.returncode != 0 or not os.path.exists(os.path.join(db, "data.mdb")):
                shutil.rmtree(db, ignore_errors=True)
                return None, (r.stdout + r.stderr)[-3000:]
            with open(db + ".files", "w") as fh:
                fh.write("\n".join(files) + "\n")
            log(f"  built knowledge base {key} ({len(files)} files, {time.time() - t:.0f}s)")
            return db, None


# ------------------------------------------------------------------ provers

def find_eprover(arg):
    cands = [arg] if arg else []
    try:
        root = ET.parse(os.path.join(HOME, ".sigmakee", "KBs", "config.xml")).getroot()
        for p in root.iter("preference"):
            if p.get("name") == "eproverExec":
                cands.append(p.get("value"))
    except (OSError, ET.ParseError):
        pass
    cands += [os.path.join(HOME, "Programs", "E", "PROVER", "eprover"), shutil.which("eprover") or ""]
    return next((c for c in cands if c and os.path.isfile(c) and os.access(c, os.X_OK)), None)


def find_iprover(arg):
    cands = [arg] if arg else []
    cands += [shutil.which("iproveropt") or "", os.path.join(HOME, "workspace", "iprover", "iproveropt")]
    return next((c for c in cands if c and os.path.isfile(c) and os.access(c, os.X_OK)), None)


def find_leo3(arg):
    """Leo-III's jar: --leo3, else the newest leo3*.jar in ~/Programs/LEO-III-STC
    or ~/workspace/Leo-III.  Needs java on PATH."""
    if not shutil.which("java"):
        return None
    cands = [arg] if arg else []
    def version(path):
        return [int(x) for x in re.findall(r"\d+", os.path.basename(path))]
    for d in ("Programs/LEO-III-STC", "workspace/Leo-III"):
        cands += sorted(glob.glob(os.path.join(HOME, d, "leo3*.jar")), key=version, reverse=True)
    return next((c for c in cands if c and os.path.isfile(c)), None)


def find_cvc5(arg):
    """The directory of cvc5's CASC package: cvc5, cvc5-tptp-to-smt2, do_THM_NAR."""
    cands = [arg] if arg else []
    cands += sorted(glob.glob(os.path.join(HOME, "Programs", "CVC5", "cvc5---*")), reverse=True)
    for c in cands:
        if c and all(os.path.isfile(os.path.join(c, f)) for f in ("cvc5", "cvc5-tptp-to-smt2", "do_THM_NAR")):
            return c
    return None


def find_sumo_tha(arg, sumo):
    """A sumo with the tha backend: --sumo-tha, else --sumo, else the sigma-rs THA build."""
    cands = [arg] if arg else []
    cands += [sumo, os.path.join(HOME, "workspace", "sigma-rs-tha", "target", "release", "sumo")]
    for c in cands:
        if c and os.path.isfile(c) and os.access(c, os.X_OK):
            r = subprocess.run([c, "test", "--help"], capture_output=True, text=True)
            if "'tha'" in r.stdout:
                return c
    return None


def available_provers(sumo, eprover, wanted, cvc5_dir=None, iprover=None, leo3=None, tha=None):
    out = []
    for b in wanted:
        if b == "cvc5" and not cvc5_dir:
            log("  cvc5's CASC package not found (--cvc5-dir): skipping cvc5")
        elif b == "iprover" and not iprover:
            log("  iproveropt not found (--iprover): skipping iProver")
        elif b == "leo3" and not leo3:
            log("  Leo-III's jar or java not found (--leo3): skipping Leo-III")
        elif b == "e" and not eprover:
            log("  E not found (--eprover): skipping the e backend")
        elif b == "subprocess" and not shutil.which("vampire"):
            log("  vampire not on PATH: skipping the subprocess backend")
        elif b == "tha" and not (tha and tha.get("sumo") and tha.get("vampire")):
            log("  THA-Vampire or a sumo with the tha backend not found (--tha-vampire, --sumo-tha): "
                "skipping THA-Vampire")
        elif b == "embedded":
            r = subprocess.run([sumo, "test", "--help"], capture_output=True, text=True)
            if "embedded" in r.stdout:
                out.append(b)
            else:
                log("  this sumo build has no embedded Vampire: skipping it")
        else:
            out.append(b)
    return out


def classify(text, rc, killed):
    m = re.search(r"SZS status (\w+)", text)
    st = m.group(1) if m else ("Hang" if killed else "Error")
    if killed and not m:
        st = "Hang"
    # A proof that cites no input at all (just "False", e.g. when Sigma-rs
    # already reduced the query to 8 = 8) shows nothing about the axioms.
    # Sigma-rs prints a cited input as [axiom]; TPTP proofs (iProver) give the
    # role as the second argument of fof/cnf/tff/thf.
    has_proof = "Proof" in text and re.search(
        r"\[(axiom|hypothesis|conjecture|negated_conjecture)\]"
        r"|^\s*(?:fof|cnf|tff|thf)\([^,]+,\s*(?:axiom|hypothesis|conjecture|negated_conjecture)\s*,",
        text, re.M) is not None
    uses_conj = "negated_conjecture" in text
    if st in PROVED and has_proof and not uses_conj:
        st = "ContradictoryAxioms"
    return st, has_proof


def run_prover(sumo, db_master, tq, backend, eprover, lang, timeout, logpath, selection="sigma",
               tha=None, modal=False):
    tmp = tempfile.mkdtemp(prefix="tqb-")
    try:
        shutil.copy(os.path.join(db_master, "data.mdb"), tmp)
        if backend == "tha":
            # THA-Vampire's own sumo; no --lang, so the tha backend's THF with
            # THF arithmetic applies.
            cmd = [tha["sumo"], "-q", "--ugly", "--db", tmp, "test", "--backend", "tha",
                   "--tha-vampire", tha["vampire"], "--timeout", str(int(timeout))]
        else:
            cmd = [sumo, "-q", "--ugly", "--db", tmp, "test", "--backend", backend,
                   "--lang", lang, "--timeout", str(int(timeout))]
        if modal:
            cmd += ["--modal", "true"]
        if backend == "e":
            cmd += ["--eprover", eprover]
        if selection == "prover":
            # No SInE in Sigma-rs: the whole KB goes to the prover.  E's --auto
            # (which Sigma-rs uses) includes --sine=Auto; standalone Vampire's
            # portfolio strategies apply its own SInE.
            cmd.append("--full-kb")
            if backend == "subprocess":
                cmd.append("--vampire-portfolio")
        cmd.append(tq)
        env = dict(os.environ, SIGMA_PINNED_OWNERSHIP_DISABLE="1")
        t = time.time()
        p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, env=env, start_new_session=True)
        killed = False
        try:
            out, _ = p.communicate(timeout=timeout + 30)
        except subprocess.TimeoutExpired:
            killed = True
            os.killpg(p.pid, signal.SIGKILL)
            out, _ = p.communicate()
        secs = time.time() - t
        with open(logpath, "w") as fh:
            fh.write(f"# {shlex.join(cmd).replace(tmp, '<copy of ' + db_master + '>')}\n{out}")
        st, has_proof = classify(out, p.returncode, killed)
        tq_used = []
        if st == "ContradictoryAxioms":
            own = tq_assertions(tq)
            tq_used = [a for a in sigma_proof_axioms(out) if norm_kif(a) in own]
            if tq_used:
                st = "TQContradiction"
        return {"status": st, "seconds": round(secs, 1), "proof": has_proof, "tq_used": tq_used,
                "cmd": shlex.join(cmd).replace(tmp, db_master), "log": logpath}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------------ external provers

FORMULA = re.compile(r"^(fof|tff|cnf|thf)\((\w+)\s*,\s*(\w+)\s*,")
ARITH = re.compile(r"\$(sum|difference|product|quotient|less|lesseq|greater|greatereq|int|rat|real|uminus|to_int|to_real)\b")


def export_tptp(sumo, db_master, tq, lang, path, full_kb=False, modal=False):
    """Write the TPTP problem Sigma-rs would give a prover for tq, with each
    formula's KIF as a comment (the whole KB, with no SInE, when full_kb; the
    modal THF, whatever lang says, when modal).  Returns (ok, message)."""
    tmp = tempfile.mkdtemp(prefix="tqb-")
    try:
        shutil.copy(os.path.join(db_master, "data.mdb"), tmp)
        cmd = [sumo, "-q", "--db", tmp, "translate", "--test", tq, "--lang", lang, "--show-kif"]
        if modal:
            cmd += ["--modal", "true"]
        if full_kb:
            cmd.append("--full-kb")
        env = dict(os.environ, SIGMA_PINNED_OWNERSHIP_DISABLE="1")
        with open(path, "w") as fh:
            r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.PIPE,
                               text=True, env=env, timeout=600)
        ok = r.returncode == 0 and any(FORMULA.match(l) for l in open(path))
        return ok, shlex.join(cmd).replace(tmp, db_master) + ("" if ok else "\n" + r.stderr[-2000:])
    except subprocess.TimeoutExpired:
        return False, "sumo translate --test took over 600 s"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# What the modal THF declares only for a modal operator it world-indexes: an
# accessibility relation, a neighborhood predicate, or a guard.
MODAL_MARK = re.compile(r"\bs__(?:accreln|neighborhood|modalHolds)\d")


def export_modal(sumo, db_master, tq, path, full_kb=False):
    """Write the modal THF problem for tq to path.  Returns the path when the
    problem (conjecture, TQ assertions or selected axioms) has a modal operator
    such as holdsDuring, else None.  In plain THF a formula argument is a bare
    truth value, so (holdsDuring T F) ignores T: a formula false now makes
    holdsDuring of False true at some time, and an axiom with a holdsDuring
    antecedent then yields a contradiction."""
    ok, _ = export_tptp(sumo, db_master, tq, "thf", path, full_kb=full_kb, modal=True)
    return path if ok and MODAL_MARK.search(open(path, errors="replace").read()) else None


def tptp_formulas(path):
    """[(name, role, kif)] in file order; kif is the % comment before the formula."""
    out, kif = [], None
    for line in open(path, errors="replace"):
        if line.startswith("% ("):
            kif = line[2:].strip()
            continue
        m = FORMULA.match(line)
        if m:
            out.append((m.group(2), m.group(3), kif))
            kif = None
    return out


def _term_end(text, i):
    """The end of the TPTP term starting at text[i] (a name or variable with
    optional balanced arguments), or -1."""
    m = re.compile(r"[A-Za-z0-9_$']+").match(text, i)
    if not m:
        return -1
    j = m.end()
    if j < len(text) and text[j] == "(":
        depth = 0
        while j < len(text):
            depth += {"(": 1, ")": -1}.get(text[j], 0)
            j += 1
            if depth == 0:
                return j
        return -1
    return j


def parenthesize_negated_equalities(text):
    """`~X = Y` -> `~ (X = Y)`.  Both are valid TPTP, but Leo-III's TFF parser
    rejects the first."""
    out, i = [], 0
    while True:
        k = text.find("~", i)
        if k < 0:
            out.append(text[i:])
            return "".join(out)
        lhs = k + 1
        while lhs < len(text) and text[lhs] == " ":
            lhs += 1
        a = _term_end(text, lhs)
        m = re.compile(r"\s*=\s*").match(text, a) if a > 0 else None
        b = _term_end(text, m.end()) if m and not text.startswith("=>", a + len(m.group(0)) - 1) else -1
        if b < 0 or text[a:m.end()].strip() != "=":
            out.append(text[i:k + 1])
            i = k + 1
            continue
        out.append(text[i:k] + "~ (" + text[lhs:b] + ")")
        i = b


def run_external(backend, tptp, timeout, logpath, tools, tq=None):
    t0 = time.time()
    formulas = tptp_formulas(tptp)
    conj = [f[0] for f in formulas if f[1] == "conjecture"]
    if backend == "leo3":
        leo_tptp = tptp[:-2] + ".leo.p"
        with open(leo_tptp, "w") as fh:
            fh.write(parenthesize_negated_equalities(open(tptp, errors="replace").read()))
        cmd = ["java", "-Xss128m", "-Xmx4g", "-jar", tools["leo3"], leo_tptp, "-t", str(int(timeout)), "-p"]
        if tools.get("selection") != "prover":
            cmd.append("--noaxiomselection")     # Sigma-rs has already selected
        if tools.get("eprover"):
            cmd += ["-a", "e=" + tools["eprover"]]
        killed = False
        p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, start_new_session=True)
        try:
            out, _ = p.communicate(timeout=timeout + 30)
        except subprocess.TimeoutExpired:
            killed = True
            os.killpg(p.pid, signal.SIGKILL)
            out, _ = p.communicate()
        m = re.search(r"SZS status (\w+)", out)
        st = m.group(1) if m else ("Hang" if killed else "Error")
        if st == "Forced":
            st = "Hang"
        proof = out[out.find("SZS output start"):out.find("SZS output end")] if "SZS output start" in out else ""
        # When E closes the proof, Leo-III's last step cites every clause it
        # handed over, so neither the axioms used nor the use of the
        # conjecture can be read from it.
        if "inference(e," in proof:
            proof = ""
        by_name = {f[0]: f for f in formulas}
        used = [by_name[n] for n in dict.fromkeys(re.findall(r",\s*(\w+)\)\)\.\s*$", proof, re.M))
                if n in by_name and by_name[n][1] != "conjecture"]
        if st in PROVED and proof and used and conj and "negated_conjecture" not in proof:
            st = "ContradictoryAxioms"
        cmds = shlex.join(cmd)
        os.remove(leo_tptp)
    elif backend == "iprover":
        cmd = [tools["iprover"], "--time_out_real", str(int(timeout)), "--proof_out", "true", tptp]
        killed = False
        p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, start_new_session=True)
        try:
            out, _ = p.communicate(timeout=timeout + 30)
        except subprocess.TimeoutExpired:
            killed = True
            os.killpg(p.pid, signal.SIGKILL)
            out, _ = p.communicate()
        m = re.search(r"SZS status (\w+)", out)
        st = m.group(1) if m else ("Hang" if killed else "Error")
        if st == "Time_out_real" or (not m and "Time_out" in out):
            st = "Timeout"
        proof = out[out.find("SZS output start"):out.find("SZS output end")] if "SZS output start" in out else ""
        used = []
        for n in sorted({int(x) for x in re.findall(r"(?:fof|tff|cnf)\(f(\d+),\s*axiom,", proof)}):
            if 1 <= n <= len(formulas):
                used.append(formulas[n - 1])
        # A proof with no axioms at all is of a conjecture true on its face
        # (e.g. a query Sigma-rs already reduced to 36 = 36), not a contradiction.
        if st in PROVED and used and conj and "negated_conjecture" not in proof:
            st = "ContradictoryAxioms"
        cmds = shlex.join(cmd)
    else:
        d = tools["cvc5"]
        smt2 = tptp[:-2] + ".smt2"
        conv = [os.path.join(d, "cvc5-tptp-to-smt2"), "-o", "raw-benchmark", "--parse-only",
                "--lang=tptp", "--output-lang=smt2", tptp]
        r = subprocess.run(conv, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
        lines = r.stdout.rstrip("\n").split("\n")
        asserts = [i for i, l in enumerate(lines) if l.startswith("(assert ")]
        stated = [f for f in formulas if f[1] != "type"]
        names = [re.sub(r"\W", "_", f[0]) for f in stated]
        if len(asserts) == len(stated):
            for i, name in zip(asserts, names):
                lines[i] = f"(assert (! {lines[i][len('(assert '):-1]} :named {name}))"
        elif asserts and conj:
            # Cannot pair assertions with formulas: name only the conjecture,
            # which the converter writes last.
            lines[asserts[-1]] = f"(assert (! {lines[asserts[-1]][len('(assert '):-1]} :named conjecture))"
            names = ["conjecture"]
        with open(smt2, "w") as fh:
            fh.write("\n".join(lines) + "\n")
        text = open(tptp, errors="replace").read()
        # THF needs the package's higher-order schedule and logic.
        thf = re.search(r"^thf\(", text, re.M) and os.path.isfile(os.path.join(d, "do_THM_THF"))
        script = "do_THM_THF" if thf else "do_THM_ARI" if ARITH.search(text) else "do_THM_NAR"
        logic = ["--force-logic=HO_ALL"] if thf else []
        sched = re.findall(r'^\s*"([0-9.]+) ([^"]*)"', open(os.path.join(d, script)).read(), re.M)
        out, st, used, cmds = "", None, [], shlex.join(conv) + " > " + smt2
        for pct, opts in sched:
            left = timeout - (time.time() - t0)
            if left < 1:
                break
            ms = int(max(1.0, min(left, timeout * float(pct))) * 1000)
            cmd = [os.path.join(d, "cvc5"), "--lang=smt2", "--no-type-checking", "--no-interactive", "-q",
                   "--produce-unsat-cores", "--dump-unsat-cores", f"--tlimit={ms}"] + logic + opts.split() + [smt2]
            try:
                rr = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                                    timeout=ms / 1000 + 30)
            except subprocess.TimeoutExpired:
                out += f"--- {opts}: killed\n"
                continue
            first = rr.stdout.strip().split("\n")[0] if rr.stdout.strip() else ""
            out += f"--- {opts} ({ms} ms): {first or rr.stderr.strip()[:200]}\n"
            if first == "unsat":
                core = re.findall(r"[A-Za-z_]\w*", rr.stdout.split("\n", 1)[1] if "\n" in rr.stdout else "")
                out += "unsat core: " + " ".join(core) + "\n"
                st = "Theorem" if conj else "Unsatisfiable"
                conj_name = "conjecture" if names == ["conjecture"] else re.sub(r"\W", "_", conj[0]) if conj else None
                if conj_name and conj_name not in core:
                    st = "ContradictoryAxioms"
                if len(names) == len(stated):
                    by = dict(zip(names, stated))
                    used = [by[c] for c in core if c in by and by[c][1] != "conjecture"]
                cmds += "\n" + shlex.join(cmd)
                break
            if first == "sat":
                st = "CounterSatisfiable" if conj else "Satisfiable"
                cmds += "\n" + shlex.join(cmd)
                break
        if st is None:
            st = "Timeout" if time.time() - t0 >= timeout - 1 else "GaveUp"
        proof = out if st in PROVED + ("ContradictoryAxioms",) else ""
        os.remove(smt2)
    secs = time.time() - t0
    tq_used = []
    if st == "ContradictoryAxioms" and tq:
        own = tq_assertions(tq)
        tq_used = [f[2] for f in used if f[2] and norm_kif(f[2]) in own]
        if tq_used:
            st = "TQContradiction"
    with open(logpath, "w") as fh:
        fh.write(f"# {cmds}\n{out}")
        if used:
            fh.write("\n# Axioms used (KIF):\n" + "\n".join(f"#   {f[2] or f[0]}" for f in used) + "\n")
    return {"status": st, "seconds": round(secs, 1), "proof": bool(proof) and st != "Timeout",
            "cmd": cmds, "log": logpath, "used": [f[2] or f[0] for f in used], "tq_used": tq_used}


# ------------------------------------------------------------------ reports

FEATURE_KEYS = ("steps", "axioms", "symbols", "higher_order", "numbers", "arithmetic", "horn")


def features_of(r, query):
    """The proof characteristics of a result row (None if it has no readable proof)."""
    if r["status"] not in PROVED + ("ContradictoryAxioms", "TQContradiction"):
        return None
    try:
        text = open(r["log"], errors="replace").read()
    except OSError:
        return None
    return proof_features(r["backend"], text, query)


def reference_features(v, provers):
    """One proof's characteristics to stand for a TQ: among the proofs that used
    the conjecture, the one with the fewest steps (proofs that give only their
    axioms, like cvc5's unsat core, come after any with steps)."""
    cands = [v[b]["features"] for b in provers
             if b in v and v[b]["status"] in PROVED and v[b].get("features")]
    if not cands:
        return None
    return min(cands, key=lambda f: (f["steps"] is None, f["steps"] or 0, f["axioms"] or 0))


def _bucket(n, edges):
    lo = 1
    for e in edges:
        if n <= e:
            return f"{lo}–{e}"
        lo = e + 1
    return f"> {edges[-1]}"


STEP_EDGES, SYMBOL_EDGES = (10, 25, 50, 100), (5, 10, 20, 40)


def feature_rows(ref):
    """(characteristic, value) rows a TQ's reference proof falls in."""
    if ref is None:
        return []
    yesno = lambda x: "unknown" if x is None else ("yes" if x else "no")
    return [("proof steps", "unknown (cvc5 core only)" if ref["steps"] is None
             else _bucket(ref["steps"], STEP_EDGES)),
            ("symbols", "unknown" if ref["symbols"] is None else _bucket(ref["symbols"], SYMBOL_EDGES)),
            ("higher-order relations", yesno(ref["higher_order"])),
            ("numbers", yesno(ref["numbers"])),
            ("arithmetic", yesno(ref["arithmetic"])),
            ("all axioms Horn", yesno(ref["horn"]))]


def feature_section(by, provers):
    """The report section breaking results down by proof characteristics."""
    refs = {k: reference_features(v, provers) for k, v in by.items()}
    groups = {}
    for k, ref in refs.items():
        for row in feature_rows(ref):
            groups.setdefault(row, []).append(k)
    order = {"proof steps": [_bucket(e, STEP_EDGES) for e in STEP_EDGES] + [f"> {STEP_EDGES[-1]}",
                                                                           "unknown (cvc5 core only)"],
             "symbols": [_bucket(e, SYMBOL_EDGES) for e in SYMBOL_EDGES] + [f"> {SYMBOL_EDGES[-1]}", "unknown"]}
    yn = ["yes", "no", "unknown"]
    chars = ["proof steps", "symbols", "higher-order relations", "numbers", "arithmetic", "all axioms Horn"]
    unread = [k for k, r in refs.items() if r is None]
    nobody = sum(1 for k in unread if not any(by[k].get(b, {}).get("status") in PROVED for b in provers))
    unproved = (f"{nobody} TQs were proved by no prover, and {len(unread) - nobody} only by provers "
                "without a readable proof (SUPr, or Leo-III through E); neither group is in this table")
    lines = ["", "### By proof characteristics", "",
             "Each TQ that some prover proved is placed by one proof of it: of the proofs "
             "that used the conjecture, the one with the fewest steps.  A cell is the number of "
             "those TQs the prover agreed on.  Steps are the steps of the proof as printed; "
             "symbols are the distinct relations, functions and constants in its axioms and the "
             "conjecture; higher-order means a relation takes a formula as an argument; "
             "arithmetic means an arithmetic function or comparison (AdditionFn, greaterThan, "
             "$sum, ...); Horn means every axiom's clauses have at most one positive literal (true of a proof with no axioms).  "
             "SUPr prints no proof, and Leo-III's proofs that E closed list every input, so "
             "neither is used to place a TQ.  cvc5 gives only its unsat core, so its proofs have "
             "no step count.",
             "", unproved + ".", "",
             "| characteristic | value | TQs | " + " | ".join(PROVER_NAMES.get(b, b) for b in provers) + " |",
             "|---|---|---:|" + "---:|" * len(provers)]
    for c in chars:
        for val in order.get(c, yn):
            ks = groups.get((c, val))
            if not ks:
                continue
            lines.append(f"| {c} | {val} | {len(ks)} | " + " | ".join(
                str(sum(1 for k in ks if by[k].get(b, {}).get("verdict") == "ok")) for b in provers) + " |")
    lines += ["", "### Proofs each prover found", "",
              "Over each prover's own readable proofs: how many, their median steps and symbols, and "
              "how many use higher-order relations, numbers or arithmetic, or have only Horn axioms.", "",
              "| prover | readable proofs | median steps | median symbols | higher-order | numbers | "
              "arithmetic | all Horn |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    med = lambda xs: "-" if not xs else f"{sorted(xs)[len(xs) // 2]}"
    for b in provers:
        fs = [v[b]["features"] for v in by.values() if b in v and v[b]["status"] in PROVED and v[b].get("features")]
        lines.append(f"| {PROVER_NAMES.get(b, b)} | {len(fs)} | "
                     f"{med([f['steps'] for f in fs if f['steps'] is not None])} | "
                     f"{med([f['symbols'] for f in fs if f['symbols'] is not None])} | "
                     + " | ".join(str(sum(1 for f in fs if f[k])) for k in ("higher_order", "numbers", "arithmetic", "horn"))
                     + " |")
    return lines


def compare_runs(run_a, run_b, out_dir=None, name="comparison.md", quiet=False):
    """out_dir/name (default run_b/comparison.md): each prover's results on the TQs both runs ran."""
    runs = []
    for d in (run_a, run_b):
        rows = [json.loads(l) for l in open(os.path.join(d, "results.jsonl")) if l.strip()]
        recover_kb(rows, CACHE)
        by = {}
        for r in rows:
            by.setdefault(r["tq"], {"source": r["source"]})[r["backend"]] = r
        mode = next((r.get("selection") for r in rows if r.get("selection")), "sigma")
        runs.append((os.path.basename(d.rstrip("/")), mode, by))
    (na, ma, A), (nb, mb, B) = runs
    common = [t for t in A if t in B]
    provers = list(dict.fromkeys([b for v in A.values() for b in v if b != "source"] +
                                 [b for v in B.values() for b in v if b != "source"]))
    ok = lambda run, t, b: run[t].get(b, {}).get("verdict") == "ok"
    has = lambda run, b: any(b in run[t] for t in common)
    la, lb = f"A ({ma})", f"B ({mb})"
    lines = [f"# Comparison of runs {na} and {nb}", "",
             f"- **A**: run `{na}`, axiom selection `{ma}`: {SELECTION_TEXT.get(ma, ma)}.",
             f"- **B**: run `{nb}`, axiom selection `{mb}`: {SELECTION_TEXT.get(mb, mb)}.", "",
             f"A ran {len(A)} TQs and B {len(B)}; {len(common)} TQs ran in both, and every table below "
             "counts only those.  A prover that ran in only one of the runs shows - for the other.", "",
             "## Summary", "",
             f"| prover | agree in {la} | agree in {lb} | both | only A | only B | "
             "median time A | median time B |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for b in provers:
        ia, ib = has(A, b), has(B, b)
        na_ = sum(ok(A, t, b) for t in common) if ia else None
        nb_ = sum(ok(B, t, b) for t in common) if ib else None
        both = [t for t in common if ok(A, t, b) and ok(B, t, b)]
        ta = _median([A[t][b]["seconds"] for t in both]) if ia and ib else None
        tb = _median([B[t][b]["seconds"] for t in both]) if ia and ib else None
        f = lambda x: "-" if x is None else str(x)
        lines.append(f"| {PROVER_NAMES.get(b, b)} | {f(na_)} | {f(nb_)} | "
                     f"{len(both) if ia and ib else '-'} | "
                     f"{sum(1 for t in common if ok(A, t, b) and not ok(B, t, b)) if ia and ib else '-'} | "
                     f"{sum(1 for t in common if ok(B, t, b) and not ok(A, t, b)) if ia and ib else '-'} | "
                     f"{f(ta) + ' s' if ta is not None else '-'} | {f(tb) + ' s' if tb is not None else '-'} |")
    anyof = lambda run, t: any(ok(run, t, b) for b in provers)
    lines += ["", f"Proved by at least one prover: A {sum(anyof(A, t) for t in common)}, "
              f"B {sum(anyof(B, t) for t in common)} of {len(common)}.", ""]

    def table(title, groups, order=None):
        out = ["", f"## {title}", "", "Each cell is A / B.", "",
               "| group | TQs | " + " | ".join(PROVER_NAMES.get(b, b) for b in provers) + " |",
               "|---|---:|" + "---:|" * len(provers)]
        for g in (order or sorted(groups, key=tqsite.source_key)):
            ts = groups.get(g)
            if not ts:
                continue
            cells = []
            for b in provers:
                x = str(sum(ok(A, t, b) for t in ts)) if has(A, b) else "-"
                y = str(sum(ok(B, t, b) for t in ts)) if has(B, b) else "-"
                cells.append(f"{x} / {y}")
            out.append(f"| {g} | {len(ts)} | " + " | ".join(cells) + " |")
        return out

    src = {}
    for t in common:
        src.setdefault(A[t]["source"], []).append(t)
    lines += table("By source", src)
    kbg = {}
    for t in common:
        kb = tq_kb(A[t]) or tq_kb(B[t])
        if kb:
            kbg.setdefault(_bucket(max(kb["formulas"], 1), KB_FORMULA_EDGES), []).append(t)
    lines += table("By knowledge-base formulas", kbg,
                   [_bucket(e, KB_FORMULA_EDGES) for e in KB_FORMULA_EDGES] + [f"> {KB_FORMULA_EDGES[-1]}"])
    var = {}
    for t in common:
        m = re.match(r".+-(merge|milo|all)$", A[t]["source"])
        if m:
            var.setdefault(m.group(1), []).append(t)
    if var:
        lines += table("Merge only, Merge + MILO, all ontologies", var, list(VARIANTS))
    pa = {}
    for t in common:
        n = tq_problem_axioms(A[t])
        if n is not None:
            pa.setdefault(_bucket(n, AXIOM_EDGES), []).append(t)
    if pa:
        lines += table("By the size of A's problem (axioms after its selection)", pa,
                       [_bucket(e, AXIOM_EDGES) for e in AXIOM_EDGES] + [f"> {AXIOM_EDGES[-1]}"])
    diffs = []
    for t in common:
        ch = [f"{PROVER_NAMES.get(b, b)} {'+' if ok(B, t, b) else '-'}"
              for b in provers if has(A, b) and has(B, b) and ok(A, t, b) != ok(B, t, b)]
        if ch:
            diffs.append((A[t]["source"], os.path.basename(t).replace(".kif.tq", ""), ch))
    lines += ["", "## TQs whose result changed", "",
              f"{len(diffs)} TQs.  `+` = agrees with the expected answer in B but not in A; "
              "`-` = in A but not in B.", "", "| source | TQ | changes |", "|---|---|---|"]
    lines += [f"| {s_} | {n_} | {', '.join(c)} |"
              for s_, n_, c in sorted(diffs, key=lambda d: (tqsite.source_key(d[0]), d[1]))]
    contra = [(n_, t, b) for n_, run in ((na, A), (nb, B)) for t in common for b, r in run[t].items()
              if b != "source" and r.get("status") in ("ContradictoryAxioms", "TQContradiction")]
    if contra:
        lines += ["", "## Contradictions", ""] + [
            f"- run {n_}: {PROVER_NAMES.get(b, b)} on `{os.path.basename(t)}`" for n_, t, b in contra]
    path = os.path.join(out_dir or run_b, name)
    with open(path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    if not quiet:
        print(path)
    return 0


def add_runs(run_dir, rows, others):
    """Append to rows the results of other runs' TQs that run_dir lacks (by TQ
    text, so a copy under another source counts as present), copying their logs
    into run_dir/logs.  Each added row is tagged with the run it came from."""
    def digest(path):
        try:
            return hashlib.sha1(open(path, "rb").read()).hexdigest()
        except OSError:
            return path
    have = {digest(t) for t in {r["tq"] for r in rows}}
    added = 0
    for other in others:
        stamp = os.path.basename(other.rstrip("/"))
        new = [json.loads(l) for l in open(os.path.join(other, "results.jsonl")) if l.strip()]
        take = {t for t in {r["tq"] for r in new} if digest(t) not in have}
        for r in new:
            if r["tq"] not in take:
                continue
            if r.get("log") and os.path.exists(r["log"]):
                dest = os.path.join(run_dir, "logs", os.path.basename(r["log"]))
                shutil.copy(r["log"], dest)
                r["log"] = dest
            r.setdefault("added_from", stamp)
            rows.append(r)
        have |= {digest(t) for t in take}
        added += len(take)
        log(f"added {len(take)} TQs from {stamp}")
    return added


AXIOM_EDGES = (250, 500, 1000, 2000, 5000, 20000)
KB_FORMULA_EDGES = (1000, 10000, 20000, 50000)
KB_SYMBOL_EDGES = (500, 2000, 5000, 10000)


def _median(xs):
    xs = sorted(x for x in xs if x is not None)
    return xs[len(xs) // 2] if xs else None


def _agree(by, ks, b):
    return sum(1 for k in ks if by[k].get(b, {}).get("verdict") == "ok")


def tq_kb(v):
    """A TQ's knowledge-base size, from any of its rows."""
    return next((r["kb"] for r in v.values() if isinstance(r, dict) and r.get("kb")), None)


def tq_problem_axioms(v):
    return next((r["problem_axioms"] for r in v.values()
                 if isinstance(r, dict) and r.get("problem_axioms") is not None), None)


def size_section(by, provers):
    """Results by the size of the whole knowledge base and of the problem the
    provers were given."""
    names = " | ".join(PROVER_NAMES.get(b, b) for b in provers)
    groups = {}
    for k, v in by.items():
        kb = tq_kb(v)
        if kb:
            groups.setdefault((kb["formulas"], kb["symbols"], kb.get("label", f"{kb['files']} files")), []).append(k)
    if not groups:
        return []
    lines = ["", "### By knowledge-base size", "",
             "Every TQ runs against the knowledge base its `(file F)` lines (or its source's "
             "default) name.  Formulas are the KB's top-level SUO-KIF statements; symbols are its "
             "distinct relations, functions and constants.", ""]
    for what, idx_, edges in (("formulas", 0, KB_FORMULA_EDGES), ("symbols", 1, KB_SYMBOL_EDGES)):
        bk = {}
        for g, ks in groups.items():
            bk.setdefault(_bucket(max(g[idx_], 1), edges), []).extend(ks)
        lines += [f"| KB {what} | TQs | {names} |", "|---|---:|" + "---:|" * len(provers)]
        for b_ in [_bucket(e, edges) for e in edges] + [f"> {edges[-1]}"]:
            if b_ in bk:
                lines.append(f"| {b_} | {len(bk[b_])} | " +
                             " | ".join(str(_agree(by, bk[b_], b)) for b in provers) + " |")
        lines.append("")
    lines += ["Each knowledge base, sorted by formulas:", "",
             f"| knowledge base | formulas | symbols | TQs | {names} |",
             "|---|---:|---:|---:|" + "---:|" * len(provers)]
    for (n, sy, label), ks in sorted(groups.items()):
        lines.append(f"| {label} | {n} | {sy} | {len(ks)} | " +
                     " | ".join(str(_agree(by, ks, b)) for b in provers) + " |")
    order_f = [g for g in sorted(groups)]
    order_s = sorted(groups, key=lambda g: (g[1], g[0]))
    if order_s != order_f:
        lines += ["", "Sorted by symbols:", "",
                  f"| knowledge base | symbols | formulas | TQs | {names} |",
                  "|---|---:|---:|---:|" + "---:|" * len(provers)]
        for g in order_s:
            ks = groups[g]
            lines.append(f"| {g[2]} | {g[1]} | {g[0]} | {len(ks)} | " +
                         " | ".join(str(_agree(by, ks, b)) for b in provers) + " |")
    else:
        lines += ["", "Sorted by symbols the order is the same."]
    pa = {}
    for k, v in by.items():
        n = tq_problem_axioms(v)
        if n is not None:
            pa.setdefault(_bucket(n, AXIOM_EDGES), []).append(k)
    if pa:
        order = [_bucket(e, AXIOM_EDGES) for e in AXIOM_EDGES] + [f"> {AXIOM_EDGES[-1]}"]
        lines += ["", "### By problem size", "",
                  "Axioms in the TPTP problem the provers were given (after Sigma-rs's SInE, or "
                  "the whole KB with `--selection prover`), the TQ's own assertions included:", "",
                  f"| axioms given | TQs | {names} |", "|---|---:|" + "---:|" * len(provers)]
        for b_ in order:
            if b_ in pa:
                ks = pa[b_]
                lines.append(f"| {b_} | {len(ks)} | " + " | ".join(str(_agree(by, ks, b)) for b in provers) + " |")
    return lines


def variant_section(by, provers):
    """How each prover does on the Merge-only, Merge+MILO and all-ontologies
    versions of the same TQs (sources NAME-merge, NAME-milo, NAME-all)."""
    fam = {}
    for (src, tq), v in by.items():
        m = re.match(r"(.+)-(merge|milo|all)$", src)
        if m:
            fam.setdefault((m.group(1), os.path.basename(tq)), {})[m.group(2)] = (src, tq)
    full = {k: g for k, g in fam.items() if all(x in g for x in VARIANTS)}
    if not full:
        return []
    names = " | ".join(PROVER_NAMES.get(b, b) for b in provers)
    lines = ["", "### Merge only, Merge + MILO, all ontologies", "",
             f"{len(full)} TQs ran in all three versions.  In the Merge-only and Merge + MILO "
             "versions, the axioms the TQ's proof needs from other files are written into the TQ; "
             "the all-ontologies version loads every ontology instead, so the prover (or SInE) "
             "must find them among many axioms the proof does not need.", "",
             f"| version | median KB formulas | median axioms given | {names} |",
             "|---|---:|---:|" + "---:|" * len(provers)]
    for var in VARIANTS:
        ks = [g[var] for g in full.values()]
        kbf = _median([(tq_kb(by[k]) or {}).get("formulas") for k in ks])
        pa = _median([tq_problem_axioms(by[k]) for k in ks])
        lines.append(f"| {var} | {kbf if kbf is not None else '-'} | {pa if pa is not None else '-'} | " +
                     " | ".join(str(_agree(by, ks, b)) for b in provers) + " |")
    lost = {b: sum(1 for g in full.values() if by[g["merge"]].get(b, {}).get("verdict") == "ok"
                   and by[g["all"]].get(b, {}).get("verdict") != "ok") for b in provers}
    lines += ["", "Proved in the Merge-only version but not with all ontologies: " +
              ", ".join(f"{PROVER_NAMES.get(b, b)} {n}" for b, n in lost.items()) + "."]
    return lines


def recover_kb(rows, cachedir):
    """Set each row's KB size from the cached KB its TQ's Sigma-rs log names
    (so runs from before it was recorded get it too)."""
    found = {}
    for r in rows:
        if r["tq"] in found:
            continue
        try:
            first = open(r["log"], errors="replace").readline()
        except (OSError, KeyError, TypeError):
            continue
        m = re.search(r"(/\S+/cache/[0-9a-f]+\.lmdb)", first)
        if m and os.path.exists(m.group(1) + ".files"):
            files = [l.strip() for l in open(m.group(1) + ".files") if l.strip()]
            if all(os.path.exists(f) for f in files):
                found[r["tq"]] = tqkb.kb_stats(files, cachedir)
    for r in rows:
        if r["tq"] in found:
            r["kb"] = found[r["tq"]]


def rewrite_report(run_dir, add_from=()):
    """Recompute proof characteristics for a finished run and rewrite its report,
    first adding the TQs of the add_from runs that it lacks."""
    rows = [json.loads(l) for l in open(os.path.join(run_dir, "results.jsonl")) if l.strip()]
    if not rows:
        return "no results in " + run_dir
    ensure_run_info(run_dir)
    if add_from:
        add_runs(run_dir, rows, add_from)
    recover_kb(rows, CACHE)
    queries = {}
    for r in rows:
        if r["tq"] not in queries:
            queries[r["tq"]] = tq_query(r["tq"]) if os.path.exists(r["tq"]) else None
        r["features"] = features_of(r, queries[r["tq"]])
    provers = list(dict.fromkeys(r["backend"] for r in rows))
    old = open(os.path.join(run_dir, "report.md")).read() if os.path.exists(os.path.join(run_dir, "report.md")) else ""
    m = re.search(r"Started (\S+ \S+), finished (\S+ \S+); budget (\S+), used (\S+)\.", old)
    reason = re.search(r"Stopped because: (.*)\.", old)
    stamp = os.path.basename(run_dir.rstrip("/"))
    meta = {"stamp": stamp, "start": m.group(1) if m else "?", "end": m.group(2) if m else "?",
            "budget": parse_duration(m.group(3)) if m else 0, "used": parse_duration(m.group(4)) if m else 0,
            "reason": reason.group(1) if reason else "?",
            "selection": next((r.get("selection") for r in rows if r.get("selection")), "sigma"),
            "machine": load_machine(run_dir)}
    write_report(run_dir, rows, provers, meta)
    with open(os.path.join(run_dir, "results.jsonl"), "w") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    print(os.path.join(run_dir, "report.md"))
    return 0

def added_note(rows):
    """A line naming the runs whose TQs were merged into this report, if any."""
    srcs = {}
    for r in rows:
        if r.get("added_from"):
            srcs.setdefault(r["added_from"], set()).add(r["tq"])
    if not srcs:
        return []
    return ["", "Added afterwards: " + "; ".join(
        f"{len(t)} TQs from run {s} ({', '.join(sorted({r['source'] for r in rows if r.get('added_from') == s}))})"
        for s, t in sorted(srcs.items())) + ".  The times above are this run's own."]


def verdict(r, answer):
    """Did this run agree with the TQ's expected answer?"""
    st = r["status"]
    if st == "ContradictoryAxioms":
        return "contradiction"
    if st == "TQContradiction":
        return "tq-contradiction"
    if answer == "no":
        return "wrong" if st in PROVED else "ok"
    return "ok" if st in PROVED else "fail"


def cell(r):
    if r is None:
        return "-"
    s = SHORT.get(r["status"], r["status"])
    if r["status"] in PROVED:
        s += ("" if r["proof"] else "*") + f" {r['seconds']:.1f}s"
    if r.get("verdict") == "wrong":
        s += " WRONG"
    return s


STAMP = re.compile(r"\d{8}-\d{6}")


def run_tqs(run_dir):
    """The TQs a run's results.jsonl names; empty when it has none."""
    f = os.path.join(run_dir, "results.jsonl")
    if not os.path.exists(f):
        return set()
    return {json.loads(l)["tq"] for l in open(f) if l.strip()}


def previous_run(run_dir):
    """The newest run before run_dir in the same directory that ran a TQ run_dir ran, or None."""
    name = os.path.basename(run_dir.rstrip("/"))
    if not STAMP.fullmatch(name):
        return None
    parent = os.path.dirname(run_dir.rstrip("/"))
    mine = run_tqs(run_dir)
    for d in sorted(os.listdir(parent), reverse=True):
        if STAMP.fullmatch(d) and d < name and mine & run_tqs(os.path.join(parent, d)):
            return os.path.join(parent, d)
    return None


def compare_previous(run_dir):
    """Write run_dir/previous.md, comparing it with the run before it; False when there is none."""
    prev = previous_run(run_dir)
    path = os.path.join(run_dir, "previous.md")
    if not prev:
        if os.path.exists(path):
            os.remove(path)
        return False
    compare_runs(prev, run_dir, out_dir=run_dir, name="previous.md", quiet=True)
    return True


def previous_section(run_dir):
    """report.md's changes since the previous run."""
    if not STAMP.fullmatch(os.path.basename(run_dir.rstrip("/"))):
        return []
    c = tqsite.comparison_summary(run_dir, "previous.md")
    if not c:
        return ["", "## Changes since the previous run", "", "There is no earlier run to compare with."]
    rows = [l for l in c["changes"] if l.startswith("|")][2:]
    out = ["", "## Changes since the previous run", "",
           tqsite.PREVIOUS_TEXT.format(prev=c["a"], n=c["common"]) +
           "  Details are in [previous.md](previous.md).", ""] + c["table"] + [
           "", f"Proved by at least one prover: {c['any']}", ""]
    if not c["common"]:
        return out
    if not rows:
        return out + ["No changes."]
    return out + [f"{len(rows)} TQs changed.  `+` = agrees with the expected answer in this run but "
                  "not in the previous one; `-` = the reverse.", ""] + c["changes"]


def category_section(run_dir, by):
    """report.md's test categories: TQs available and selected for this run."""
    info = tqsite.read_run_info(run_dir) or {}
    avail = info.get("available", {})
    sel = {}
    for s_, _ in by:
        sel[s_] = sel.get(s_, 0) + 1
    labels = sorted(set(avail) | set(sel), key=tqsite.source_key)
    note = "  Available TQs were counted after the run." if info.get("counted_after") else ""
    return (["", "## Test categories", "",
             "Available: the TQs in the category's directory.  Selected: the TQs this run tested." + note,
             "", "| category | available | selected |", "|---|---:|---:|"] +
            [f"| {l} | {avail.get(l, '?')} | {sel.get(l, 0)} |" for l in labels] +
            [f"| all | {sum(avail.values()) if avail else '?'} | {len(by)} |"])


def run_info(args, sources, budget, compare_secs, seed, provers, counted_after=False):
    """What run.json records: the settings that decide which TQs run and for how long, and
    each category's size."""
    avail = {}
    for src in sources:
        for t in src.tqs:
            avail[src.label(t)] = avail.get(src.label(t), 0) + 1
    return {"selection": getattr(args, "selection", "sigma"), "budget": getattr(args, "budget", None),
            "main_budget": budget, "compare_secs": compare_secs, "seed": seed,
            "timeout": getattr(args, "timeout", None), "max_timeout": getattr(args, "max_timeout", None),
            "provers": provers, "weights": {src.name: src.weight for src in sources},
            "tq_list": bool(getattr(args, "tq_list", None)),
            "available": avail, "counted_after": counted_after}


def ensure_run_info(run_dir, sources_path=None):
    """Give an older run without run.json one with its categories counted now."""
    if tqsite.read_run_info(run_dir) is not None or not STAMP.fullmatch(os.path.basename(run_dir.rstrip("/"))):
        return
    try:
        sources = read_sources(sources_path or os.path.join(HERE, "sources.conf"))
    except OSError:
        return
    for src in sources:
        src.scan()
    report = os.path.join(run_dir, "report.md")
    m = re.search(r"; budget (\S+), used", open(report).read()) if os.path.exists(report) else None
    budget = parse_duration(m.group(1)) if m else None
    info = run_info(argparse.Namespace(budget=budget), sources, budget, None, None, None, counted_after=True)
    with open(os.path.join(run_dir, "run.json"), "w") as fh:
        json.dump(info, fh, indent=1)


def machine_section(meta):
    """report.md's table of the machine the run used ([] for runs that did not record it)."""
    rows = tqsite.machine_rows(meta.get("machine"))
    return (["", "## Machine", "", "| | |", "|---|---|"] + [f"| {k} | {v} |" for k, v in rows]) if rows else []


def write_report(run_dir, rows, provers, meta):
    compare_previous(run_dir)
    by = {}
    for r in rows:
        by.setdefault((r["source"], r["tq"]), {"answer": r["answer"]})[r["backend"]] = r
    lines = [f"# TQ batch report {meta['stamp']}", "",
             f"Started {meta['start']}, finished {meta['end']}; budget {fmt_dur(meta['budget'])}, "
             f"used {fmt_dur(meta['used'])}.  {len(by)} TQs, provers: "
             + ", ".join(PROVER_NAMES.get(b, b) for b in provers) + ".", "",
             f"Stopped because: {meta['reason']}."] + added_note(rows) + [
             "", f"Axiom selection: {SELECTION_TEXT[meta.get('selection', 'sigma')]}.", "",
             "How TQs were selected, how each TQ's time limit was set and how the budget was spent: "
             "[methods.html](methods.html)."] + machine_section(meta) + category_section(run_dir, by) + [
             "", "## Summary", "",
             "| prover | runs | agree with expected answer | proved | proved, unverified | "
             "not proved | wrong verdict | KB contradictions | TQ contradictions |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for b in provers:
        rs = [r for r in rows if r["backend"] == b]
        n = lambda f: sum(1 for r in rs if f(r))
        lines.append(f"| {PROVER_NAMES.get(b, b)} | {len(rs)} | {n(lambda r: r['verdict'] == 'ok')} | "
                     f"{n(lambda r: r['status'] in PROVED)} | "
                     f"{n(lambda r: r['status'] in PROVED and not r['proof'])} | "
                     f"{n(lambda r: r['status'] not in PROVED + ('ContradictoryAxioms', 'TQContradiction'))} | "
                     f"{n(lambda r: r['verdict'] == 'wrong')} | "
                     f"{n(lambda r: r['status'] == 'ContradictoryAxioms')} | "
                     f"{n(lambda r: r['status'] == 'TQContradiction')} |")
    lines += ["", "### By source", "", "| source | TQs | " +
              " | ".join(PROVER_NAMES.get(b, b) + " agrees" for b in provers) + " |",
              "|---|---:|" + "---:|" * len(provers)]
    for src in sorted({s for s, _ in by}, key=tqsite.source_key):
        tqs = [v for (s, _), v in by.items() if s == src]
        lines.append(f"| {src} | {len(tqs)} | " + " | ".join(
            str(sum(1 for v in tqs if v.get(b, {}).get("verdict") == "ok")) for b in provers) + " |")
    lines += feature_section(by, provers)
    lines += size_section(by, provers)
    graph_files = tqsite.graphs(run_dir, rows, provers)
    if graph_files:
        lines += ["", "### Graphs", "", tqsite.GRAPH_NOTE, ""]
        for f, cap in graph_files:
            lines += [f"![{cap}]({f})", ""]
    lines += variant_section(by, provers)
    lines += comparison_section(run_dir)
    lines += previous_section(run_dir)
    tqc = [r for r in rows if r["status"] == "TQContradiction"]
    if tqc:
        lines += ["", "## TQs whose own assertions contradict the knowledge base", "",
                  "A prover found the TQ's assertions inconsistent with the KB without using the "
                  "conjecture.  This does not halt the run: it is intended in tests of "
                  "inconsistency detection (e.g. TQG2), but otherwise means the test, or the KB "
                  "axioms it meets, need a look.  The TQ assertions each proof used:", ""]
        for r in tqc:
            lines.append(f"- `{r['source']}/{os.path.basename(r['tq']).replace('.kif.tq', '')}` "
                         f"({PROVER_NAMES.get(r['backend'], r['backend'])}): "
                         + "; ".join(f"`{a}`" for a in r.get("tq_used", [])[:6]))
    lines += ["", "## Every TQ", "",
              "Thm = Theorem (proof uses the conjecture); Thm* = Theorem with no proof printed "
              "(SUPr prints none), not checked; cvc5's conjecture use is checked with its unsat core, "
              "iProver's with its proof; CONTRA = proof without the conjecture from KB axioms "
              "alone (the KB is inconsistent; halts the run); TQ-CONTRA = proof without the "
              "conjecture that uses the TQ's own assertions; CSat = CounterSatisfiable; T/O = Timeout; Hang = killed "
              "after ignoring its time limit; WRONG = proved a TQ whose expected answer is no.", "",
              "| source | TQ | expected | " + " | ".join(PROVER_NAMES.get(b, b) for b in provers) + " |",
              "|---|---|---|" + "---|" * len(provers)]
    for (src, tq), v in sorted(by.items(), key=lambda kv: (tqsite.source_key(kv[0][0]), kv[0][1])):
        name = os.path.basename(tq).replace(".kif.tq", "")
        lines.append(f"| {src} | {name} | {v['answer'] or 'yes'} | " +
                     " | ".join(cell(v.get(b)) for b in provers) + " |")
    lines.append("")
    with open(os.path.join(run_dir, "report.md"), "w") as fh:
        fh.write("\n".join(lines))
    tqsite.leaderboard(run_dir, rows, provers, meta, graph_files=graph_files)
    with open(os.path.join(run_dir, "results.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["source", "tq", "backend", "status", "seconds", "proof", "expected", "verdict"]
                   + list(FEATURE_KEYS))
        for r in rows:
            f = r.get("features") or {}
            w.writerow([r["source"], r["tq"], r["backend"], r["status"], r["seconds"],
                        r["proof"], r["answer"] or "yes", r["verdict"]]
                       + ["" if f.get(k) is None else f[k] for k in FEATURE_KEYS])


def write_contradiction(run_dir, r, files):
    text = open(r["log"], errors="replace").read()
    proof = text[text.find("Proof"):] if "Proof" in text else text
    cited = sorted(set(re.findall(r"-> (\S+\.kif):(\d+)", proof)), key=lambda x: (x[0], int(x[1])))
    by_file = {}
    for f, n in cited:
        by_file.setdefault(f, []).append(n)
    tq_text = open(r["tq"], errors="replace").read()
    out = ["# Contradiction found by tq_batch.py", "",
           f"Prover **{PROVER_NAMES.get(r['backend'], r['backend'])}** proved the test question "
           f"`{r['tq']}` (source `{r['source']}`) with a proof that does **not** use the negated "
           "conjecture: the axioms given to the prover are inconsistent on their own.  The batch "
           "was halted.", "",
           "Task: find which axioms (SUMO files, or the project's own .kif files) are inconsistent "
           "with each other, decide which one is wrong, and propose a fix (a corrected axiom, or a "
           "corrected test).  The proof below lists every axiom it uses with its source file and "
           "line.", "",
           "## Reproduce", "", "```bash", r["cmd"], "```", "",
           "The database was built from these files, in this order:", "", "```"] + files + ["```", "",
           "## Axioms the proof cites", ""]
    for f in sorted(by_file):
        out.append(f"- `{f}`: lines {', '.join(by_file[f])}")
    if not by_file:
        out.append("None with a source line: the proof's axioms are the test question's own "
                   "assertions or axioms Sigma-rs derives itself (e.g. from subrelation).")
    else:
        out.append("")
        out.append("Proof axioms with no source line are axioms Sigma-rs derives itself (e.g. "
                   "from subrelation); none is one of the test question's own assertions, or this "
                   "would have been recorded as a TQ contradiction instead of halting the run.")
    if r.get("used"):
        out += ["", f"The axioms {PROVER_NAMES.get(r['backend'], r['backend'])} used (its proof or "
                "unsat core, mapped back to KIF; the conjecture is not among them):", "", "```lisp"]
        out += r["used"] + ["```"]
    if r.get("problem"):
        out += ["", f"The TPTP problem it was given is saved as `{r['problem']}`."]
    out += ["", "## The test question", "", "```lisp", tq_text.rstrip(), "```", "",
            "## The proof (prover output)", "", "```", proof.rstrip(), "```", ""]
    path = os.path.join(run_dir, "contradiction.md")
    with open(path, "w") as fh:
        fh.write("\n".join(out))
    return path


# ------------------------------------------------------------------ TQ versions by ontology

CITE = re.compile(r"-> (\S+\.kif):(\d+)")
FILE_LINE = re.compile(r"^\(\s*file\s+[^)]*\)[ \t]*\n?", re.M)


def proof_citations(text):
    """[(file, line)] of the axioms a Sigma-rs KIF proof cites, in order."""
    body = text[text.find("Proof (SUO-KIF)"):] if "Proof (SUO-KIF)" in text else ""
    return list(dict.fromkeys((f, int(n)) for f, n in CITE.findall(body)))


def uncited_axioms(text, tq):
    """[axiom] steps of a Sigma-rs proof with no source line that are not the TQ's
    own assertions: axioms Sigma-rs derived (e.g. from subrelation)."""
    body = text[text.find("Proof (SUO-KIF)"):] if "Proof (SUO-KIF)" in text else ""
    own = tq_assertions(tq)
    n = 0
    for st in re.split(r"\n\s*\d+\. \[", body)[1:]:
        tag, _, rest = st.partition("]")
        if tag == "axiom" and "\n        -> " not in rest and norm_kif(rest.split("\n        ->")[0].strip()) not in own:
            n += 1
    return n


def make_variants(run_dirs, out_dir, kb_files_for, kbdir, config_files):
    """Write, for every TQ a run proved with a KIF proof (Vampire or E), a
    Merge-only, a Merge+MILO and an all-ontologies version.  The first two load
    only their base files and carry, written into the TQ, every axiom the proof
    cites from other files, plus those axioms' symbols' declarations (instance,
    subclass, domain, ...) from other files; the third loads every ontology of
    config.xml and the TQ's own files and carries nothing extra."""
    merge = os.path.join(kbdir, "Merge.kif")
    milo = os.path.join(kbdir, "Mid-level-ontology.kif")
    picked = {}
    for d in run_dirs:
        jl = os.path.join(d, "results.jsonl")
        if not os.path.exists(jl):
            continue
        for l in open(jl):
            r = json.loads(l)
            if (r.get("verdict") != "ok" or r["status"] not in PROVED or (r.get("answer") or "yes") != "yes"
                    or r["backend"] not in ("embedded", "e", "subprocess") or not os.path.exists(r["tq"])
                    or re.search(r"-(merge|milo|all)$", r["source"])):
                continue
            try:
                text = open(r["log"], errors="replace").read()
            except OSError:
                continue
            cites = proof_citations(text)
            if not cites:
                continue
            key = hashlib.sha1(open(r["tq"], "rb").read()).hexdigest()
            prev = picked.get(key)
            rank = ("embedded", "subprocess", "e").index(r["backend"])
            if prev is None or rank < prev[0]:
                picked[key] = (rank, r, cites, uncited_axioms(text, r["tq"]), d)
    indexes, manifest, written = {}, [], 0
    for rank, r, cites, uncited, run in sorted(picked.values(), key=lambda x: (x[1]["source"], x[1]["tq"])):
        tq = r["tq"]
        own, why = kb_files_for(tq, r["source"])
        if own is None:
            log(f"variants: skip {tq}: {why}")
            continue
        all_files = list(dict.fromkeys(config_files + own))
        if any(f not in all_files for f, _ in cites):
            all_files += [f for f in dict.fromkeys(f for f, _ in cites) if f not in all_files]
        ikey = tqkb.files_key(all_files)
        if ikey not in indexes:
            indexes[ikey] = tqkb.KBIndex(all_files)
        idx = indexes[ikey]
        text = open(tq, encoding="utf-8", errors="replace").read()
        name = os.path.basename(tq)[:-len(".kif.tq")]
        entry = {"tq": tq, "source": r["source"], "run": os.path.basename(run.rstrip("/")),
                 "prover": r["backend"], "cited": len(cites), "uncited_derived": uncited,
                 "cited_by_file": {}, "inlined": {}}
        for f, _ in cites:
            entry["cited_by_file"][os.path.basename(f)] = entry["cited_by_file"].get(os.path.basename(f), 0) + 1
        for var, base in (("merge", [merge]), ("milo", [merge, milo]), ("all", all_files)):
            inline, seen = [], set()
            for f, ln in cites:
                if f in base:
                    continue
                form = tqkb.FileForms.get(f).at(ln)
                if form and tqkb.norm(form) not in seen:
                    seen.add(tqkb.norm(form)); inline.append((f, ln, form))
            # Declarations of symbols the base files do not know.
            known = idx.symbols_of(base)
            need = set().union(*[tqkb.symbols(t) for _, _, t in inline]) - known if inline else set()
            done_syms = set()
            for _ in range(3):
                new = set()
                for sym in sorted(need - done_syms):
                    done_syms.add(sym)
                    for f, ln, t in idx.decls.get(sym, []):
                        if f not in base and tqkb.norm(t) not in seen and len(inline) < 400:
                            seen.add(tqkb.norm(t)); inline.append((f, ln, t))
                            new |= tqkb.symbols(t) - known
                need |= new
                if not new:
                    break
            body = FILE_LINE.sub("", text)
            body = re.sub(r"\(note\s+([^)\s]+)\s*\)", lambda m: f"(note {m.group(1)}-{var})", body, count=1)
            head = [f";; {var} version of {tq}",
                    f";; generated by tq_batch.py --make-variants from run {entry['run']} ({r['backend']}'s proof)",
                    ";; Knowledge base: " + ("every ontology of config.xml and the TQ's own files" if var == "all"
                                            else " + ".join(os.path.basename(f) for f in base)), ""]
            head += [f'(file "{f}")' for f in base] + [""]      # Sigma-rs's parser needs a path quoted
            if inline:
                head += [f";; {len(inline)} axioms from files this version does not load, written in:"]
                for f, ln, t in inline:
                    head += [f"; {os.path.basename(f)}:{ln}", t]
                head.append("")
            dest = os.path.join(out_dir, var, f"{r['source']}__{name}.kif.tq")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w") as fh:
                fh.write("\n".join(head) + "\n" + body)
            entry["inlined"][var] = len(inline)
            written += 1
        manifest.append(entry)
    with open(os.path.join(out_dir, "manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1)
    log(f"variants: {len(manifest)} TQs, {written} files in {out_dir}")
    return manifest


# ------------------------------------------------------------------ TPTP archive

FORM_CHAR = {"fof": "+", "tff": "_", "thf": "^", "cnf": "-"}
TYPE_SYM = re.compile(r"^\s*(?:tff|thf)\(\s*[\w']+\s*,\s*type\s*,\s*([\w']+)\s*:")
TPTP_WORD = re.compile(r"[A-Za-z_$][\w$']*")


def _body(line):
    """A TPTP formula without its name."""
    return re.sub(r"^(\w+)\(\s*[\w']+\s*,", r"\1(_,", line.strip())


def _stem(path):
    """An axiom file's name for an ontology file: its name, prefixed by its
    project's directory when that is not SUMO's (several projects have a
    background.kif)."""
    base = os.path.basename(path).rsplit(".", 1)[0]
    parent = os.path.basename(os.path.dirname(path))
    if parent not in ("sumo", "development", "KBs"):
        base = parent + "_" + base
    return re.sub(r"\W", "_", base)


class Archive:
    """TQs as TPTP problems in the layout of the TPTP library:

      DIR/Problems/SOURCE/NAME<f>1.p   the whole knowledge base, by include()s of
                                       shared axiom files, plus the TQ's own
                                       assertions and its conjecture
      DIR/Problems/SOURCE/NAME<f>2.p   self-contained: the axioms Sigma-rs's SInE
                                       selected, as provers are given them
      DIR/Axioms/STEM<f>N.ax           one file per ontology file (STEM), one for
                                       the axioms Sigma-rs derives itself
                                       (SUMO_derived) and, for tff/thf, one of type
                                       declarations (SUMO_types); N is a version,
                                       a new one only when the content differs

    <f> is TPTP's form character: + fof, _ tff, ^ thf.  An axiom file is reused by
    every problem whose formulas from that file it contains, so problems share
    them as TPTP problems share Axioms/CSR002+0.ax."""

    def __init__(self, root, sumo):
        self.root, self.sumo = root, sumo
        os.makedirs(os.path.join(root, "Axioms"), exist_ok=True)
        os.makedirs(os.path.join(root, "Problems"), exist_ok=True)
        self.index_path = os.path.join(root, "Axioms", "index.json")
        self.index = json.load(open(self.index_path)) if os.path.exists(self.index_path) else {}
        self.contents = {}        # axiom file name -> {formula name: line}
        self.kbindex = {}
        readme = os.path.join(root, "README.md")
        if not os.path.exists(readme):
            open(readme, "w").write("# SUMO test questions as TPTP problems\n\n```\n" +
                                    Archive.__doc__.split("\n\n", 1)[1].strip("\n") + "\n```\n\n"
                                    "Set `$TPTP` to this directory so `include('Axioms/...')` resolves.\n")

    def _ax_contents(self, name):
        """The formula bodies (names left out) of an axiom file."""
        if name not in self.contents:
            self.contents[name] = {_body(line) for line in open(os.path.join(self.root, "Axioms", name),
                                                                errors="replace") if FORMULA.match(line)}
        return self.contents[name]

    def _axiom_file(self, bucket, lang, stem, formulas, comments, source):
        """(name, extras): an axiom file to include for these formulas, and those
        of them it lacks (they go into the problem itself).  An existing version
        is reused when it lacks at most a few of these (a translation can add a
        formula for one problem); its formulas this problem lacks are harmless,
        being the KB's own.  Formulas are compared without their names, which
        Sigma-rs numbers per knowledge base.  Otherwise a new version is written."""
        key = f"{bucket}|{lang}"
        best = None
        for name in self.index.get(key, []):
            have = self._ax_contents(name)
            extras = [n for n, l in formulas.items() if _body(l) not in have]
            if len(extras) <= max(20, len(formulas) // 50) and (best is None or len(extras) < len(best[1])):
                best = (name, extras)
        if best:
            return best
        taken = {n for names in self.index.values() for n in names}
        n = 0
        while f"{stem}{FORM_CHAR[lang]}{n}.ax" in taken:
            n += 1
        name = f"{stem}{FORM_CHAR[lang]}{n}.ax"
        with open(os.path.join(self.root, "Axioms", name), "w") as fh:
            fh.write(f"%------------------------------------------------------------------------------\n"
                     f"% File     : {name}\n% Domain   : SUMO\n% Axioms   : {source}\n"
                     f"% Version  : {n}\n% Formulas : {len(formulas)}\n"
                     f"% Comments : written by tq_batch.py --archive from Sigma-rs's {lang} translation\n"
                     f"%------------------------------------------------------------------------------\n")
            for nm, line in formulas.items():
                if comments.get(nm):
                    fh.write(f"% {comments[nm]}\n")
                fh.write(line + "\n")
        self.index.setdefault(key, []).append(name)
        self.contents[name] = {_body(l) for l in formulas.values()}
        with open(self.index_path, "w") as fh:
            json.dump(self.index, fh, indent=1)
        return name, []

    def _collides(self, includes, own):
        """Would these axiom files and problem formulas give one name to two
        different formulas?"""
        seen = {}
        for name in includes:
            for line in open(os.path.join(self.root, "Axioms", name), errors="replace"):
                m = FORMULA.match(line)
                if m and seen.setdefault(m.group(2), _body(line)) != _body(line):
                    return True
        return any(seen.setdefault(n, _body(l)) != _body(l) for n, l in own.items())

    def add(self, source, tq, meta, db, files, lang, sine_tptp=None):
        name = os.path.basename(tq)[:-len(".kif.tq")]
        fc = FORM_CHAR.get(lang, "+")
        pdir = os.path.join(self.root, "Problems", source)
        os.makedirs(pdir, exist_ok=True)
        work = tempfile.mkdtemp(prefix="tqb-arch-")
        try:
            full = os.path.join(work, "full.p")
            ok, msg = export_tptp(self.sumo, db, tq, lang, full, full_kb=True)
            if not ok:
                raise RuntimeError("full-KB translation failed: " + msg[-300:])
            key = tqkb.files_key(files)
            if key not in self.kbindex:
                self.kbindex = {key: tqkb.KBIndex(files)}       # keep one: they are large
            idx = self.kbindex[key]
            own = tq_assertions(tq)
            buckets, problem, comments, types = {}, [], {}, []
            kif = None
            for line in open(full, errors="replace"):
                if line.startswith("% ("):
                    kif = line[2:].strip(); continue
                m = FORMULA.match(line)
                if not m:
                    continue
                fname, role, text = m.group(2), m.group(3), line.rstrip("\n")
                comments[fname] = kif
                if role == "type":
                    types.append((fname, text))
                elif role == "conjecture" or (kif and norm_kif(kif) in own):
                    problem.append(fname)
                else:
                    home = idx.home.get(tqkb.norm(kif)) if kif else None
                    buckets.setdefault(home[0] if home else "derived", {})[fname] = text
                kif = None
            lines_by_name = {}
            for line in open(full, errors="replace"):
                m = FORMULA.match(line)
                if m:
                    lines_by_name[m.group(2)] = line.rstrip("\n")
            includes = []
            if types:
                used = set()
                for b in buckets.values():
                    for t in b.values():
                        used.update(TPTP_WORD.findall(t))
                shared = {n: t for n, t in types if (TYPE_SYM.match(t) or [None, None])[1] in used}
                problem = [n for n, _ in types if n not in shared] + problem
                if shared:
                    nm, extra = self._axiom_file("types:" + key, lang, "SUMO_types", shared, {},
                                                 "type declarations of the knowledge base's symbols")
                    includes.append(nm)
                    problem = extra + problem
            extras = []
            for f in files:
                if f in buckets:
                    nm, extra = self._axiom_file(f, lang, _stem(f), buckets[f], comments, f)
                    includes.append(nm); extras += extra
            if "derived" in buckets:
                nm, extra = self._axiom_file("derived:" + key, lang, "SUMO_derived", buckets["derived"],
                                             comments, "axioms Sigma-rs derives from the knowledge base "
                                             "(relation properties, row-variable expansions, ...)")
                includes.append(nm); extras += extra
            # Type declarations first, then the formulas the axiom files lack,
            # then the TQ's own assertions and the conjecture.
            decls = [n for n, _ in types if n in set(problem)]
            rest = [n for n in problem if n not in set(decls)]
            problem = decls + extras + rest
            status = "Theorem" if (meta.get("answer") or "yes") == "yes" else "Unknown"
            english = [l[2:].strip() for l in open(tq, errors="replace") if l.startswith(";;")][:12]

            def header(fname, what):
                h = ["%------------------------------------------------------------------------------",
                     f"% File     : {fname}", f"% Domain   : {source}", f"% Problem  : {name}",
                     f"% Version  : {what}"]
                h += [f"% English  : {e}" for e in english] or ["% English  :"]
                h += [f"% Source   : {tq}", f"% Status   : {status}"]
                if status != "Theorem":
                    h.append("% Comments : the test question's expected answer is no (not provable)")
                h.append("%------------------------------------------------------------------------------")
                return h

            p1 = f"{name}{fc}1.p"
            if self._collides(includes, {n: lines_by_name[n] for n in problem}):
                # Two pieces would give one name to different formulas: write
                # the whole problem out instead of including shared files.
                includes = []
                problem = list(lines_by_name)
            out = header(p1, "the whole knowledge base, by include()s of its axiom files" if includes
                         else "the whole knowledge base, self-contained (shared axiom files would clash)")
            out += [f"include('Axioms/{i}')." for i in includes] + ["%" + "-" * 78]
            for n in problem:
                if comments.get(n):
                    out.append(f"% {comments[n]}")
                out.append(lines_by_name[n])
            out.append("%" + "-" * 78)
            open(os.path.join(pdir, p1), "w").write("\n".join(out) + "\n")
            sine = sine_tptp
            if not sine:
                sine = os.path.join(work, "sine.p")
                ok, msg = export_tptp(self.sumo, db, tq, lang, sine)
                if not ok:
                    raise RuntimeError("SInE translation failed: " + msg[-300:])
            p2 = f"{name}{fc}2.p"
            body = open(sine, errors="replace").read()
            open(os.path.join(pdir, p2), "w").write(
                "\n".join(header(p2, "self-contained: the axioms Sigma-rs's SInE selected")) + "\n" + body)
            return p1, p2
        finally:
            shutil.rmtree(work, ignore_errors=True)


# ------------------------------------------------------------------ main

def read_tq_list(path, sources, source_for):
    """[(Source, tq)] to run in order: the TQs of a run directory (in the order
    it ran them), or of a file with one TQ path per line, optionally after its
    source label and a tab."""
    out = []
    if os.path.isdir(path):
        for l in open(os.path.join(path, "results.jsonl")):
            r = json.loads(l)
            out.append((r["source"], r["tq"]))
    else:
        for line in open(path):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            label, _, tq = line.rpartition("\t")
            tq = expand(tq)
            if not label:
                inner = next((s for s in sources if tq in s.tqs), None) or max(
                    (s for s in sources if tq.startswith(s.dir + os.sep)),
                    key=lambda s: len(s.dir), default=None)
                label = inner.label(tq) if inner else "list"
            out.append((label, tq))
    out = list(dict.fromkeys(out))
    return [(source_for(label, tq), tq) for label, tq in out if os.path.exists(tq)]


def archive_only(args, sources, source_for, kb_files, cache):
    """--archive without --budget: write TQs to the archive without proving them."""
    archive = Archive(expand(args.archive), args.sumo)
    items = []
    if args.archive_from:
        for d in args.archive_from:
            for l in open(os.path.join(expand(d), "results.jsonl")):
                r = json.loads(l)
                items.append((r["source"], r["tq"]))
        items = list(dict.fromkeys(items))
    else:
        items = [(s.label(t), t) for s in sources for t in s.tqs]
    seen, n, failed = set(), 0, 0
    for label, tq in items:
        if args.archive_limit and n >= args.archive_limit:
            break
        if not os.path.exists(tq):
            continue
        digest = hashlib.sha1(open(tq, "rb").read()).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        meta = tq_meta(tq)
        files, why = kb_files(tq, meta, source_for(label, tq))
        if files is None:
            log(f"skip {tq}: {why}"); continue
        db, err = cache.get(files)
        if db is None:
            log(f"skip {tq}: the knowledge base did not load"); continue
        lang = "tff" if (meta["lang"] or "").lower() in ("tff", "thf") else args.lang
        try:
            p1, _ = archive.add(label, tq, meta, db, files, lang)
            n += 1
            log(f"[{n}] {label}/{p1}")
        except Exception as e:
            failed += 1
            log(f"  archive: {tq}: {e}")
    log(f"archived {n} TQs ({failed} failed) in {archive.root}")
    return 0 if n else 1


def run_comparison(args, run_dir, secs):
    """Re-run run_dir's TQs, in order, with --selection prover for secs seconds, in
    run_dir/prover-selection, and write run_dir/comparison.md.  Returns whether it did."""
    if secs < COMPARE_MIN / 2:
        log(f"comparison skipped: only {fmt_dur(max(secs, 0))} of the budget is left")
        return False
    sub = os.path.join(run_dir, COMPARE_DIR)
    cmd = [sys.executable, os.path.abspath(__file__), "--budget", f"{int(secs)}", "--selection", "prover",
           "--tq-list", run_dir, "--run-dir", sub, "--out", args.out, "--no-archive", "--keep-tptp", "0",
           "--compare-share", "0", "--no-halt"]
    for k in INHERITED:
        v = getattr(args, k)
        if v is not None:
            cmd += ["--" + k.replace("_", "-"), str(v)]
    log(f"comparison: re-running this run's TQs with --selection prover for {fmt_dur(secs)}, in {sub}")
    subprocess.run(cmd)
    if not os.path.exists(os.path.join(sub, "results.jsonl")) or \
            not os.path.getsize(os.path.join(sub, "results.jsonl")):
        log("comparison: the --selection prover run produced no results")
        return False
    compare_runs(run_dir, sub, out_dir=run_dir)
    log(f"comparison: {os.path.join(run_dir, 'comparison.md')}")
    return True


def comparison_section(run_dir):
    """report.md's summary of the run's --selection prover comparison, if it has one."""
    c = tqsite.comparison_summary(run_dir)
    if not c:
        return []
    return ["", "## Axiom selection: Sigma-rs's SInE against the provers' own", "",
            tqsite.COMPARE_TEXT.format(n=c["common"], dir=COMPARE_DIR)
            + "  Details by source, KB size and problem size, and every TQ whose result changed, "
            "are in [comparison.md](comparison.md).", ""] + c["table"] + [
            "", f"Proved by at least one prover: {c['any']}"]


def publish_run(run_dir, args):
    """--publish: push a finished run's leaderboard to github.io."""
    run_dir = os.path.realpath(run_dir)
    rows = [json.loads(l) for l in open(os.path.join(run_dir, "results.jsonl")) if l.strip()]
    if not rows:
        log(f"publish: no results in {run_dir}")
        return 1
    ensure_run_info(run_dir, args.sources)
    recover_kb(rows, CACHE)
    provers = list(dict.fromkeys(r["backend"] for r in rows))
    old = open(os.path.join(run_dir, "report.md")).read() if os.path.exists(os.path.join(run_dir, "report.md")) else ""
    m = re.search(r"Started (\S+ \S+), finished (\S+ \S+);", old)
    meta = {"stamp": os.path.basename(run_dir), "start": m.group(1) if m else "?",
            "end": m.group(2) if m else "?",
            "selection": next((r.get("selection") for r in rows if r.get("selection")), "sigma"),
            "machine": load_machine(run_dir)}
    ok, msg = tqsite.publish(run_dir, rows, provers, meta, HERE, cap=int(args.site_cap * 2**20),
                             repo_cap=int(args.repo_cap * 2**20), log=log, dry_run=args.dry_run,
                             mode=args.publish_mode)
    log(("" if ok else "publish refused: ") + msg)
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("--budget", type=parse_duration,
                    help="total testing time, e.g. 8h, 90m, 2h30m")
    ap.add_argument("--sources", default=os.path.join(HERE, "sources.conf"))
    ap.add_argument("--provers", default="embedded,subprocess,e,native,cvc5,iprover,leo3,tha",
                    help="comma list of provers to try (default: embedded,subprocess,e,native,cvc5,iprover,leo3,tha; "
                         "subprocess is Vampire on PATH); unavailable ones are skipped")
    tha_installed = os.path.join(HOME, ".sigmakee", "bin", "vampire-tha")
    ap.add_argument("--tha-vampire",
                    default=shutil.which("vampire-tha") or (tha_installed if os.access(tha_installed, os.X_OK) else None),
                    help="THA-Vampire, the Vampire build with THF arithmetic "
                         "(default: vampire-tha on PATH, else ~/.sigmakee/bin/vampire-tha)")
    ap.add_argument("--sumo-tha", help="a sumo with the tha backend (default: "
                    "--sumo, else ~/workspace/sigma-rs-tha/target/release/sumo)")
    ap.add_argument("--cvc5-dir", help="cvc5's CASC package directory (default: newest "
                    "~/Programs/CVC5/cvc5---*)")
    ap.add_argument("--iprover", help="the iproveropt executable (default: PATH, ~/workspace/iprover)")
    ap.add_argument("--leo3", help="Leo-III's jar (default: newest leo3*.jar in ~/Programs/LEO-III-STC, "
                    "~/workspace/Leo-III)")
    ap.add_argument("--timeout", type=float, default=60,
                    help="per-prover time limit for a TQ without (time N) (default 60 s)")
    ap.add_argument("--max-timeout", type=float, default=300,
                    help="cap on any TQ's (time N) (default 300 s)")
    ap.add_argument("--lang", default="fof",
                    help="TPTP dialect (default fof; a TQ's (minLang tff) raises it)")
    ap.add_argument("--sumo", default=shutil.which("sumo") or "sumo", help="the sumo executable")
    ap.add_argument("--kbdir", default=os.path.join(HOME, "workspace", "sumo"),
                    help="the SUMO directory (default ~/workspace/sumo)")
    ap.add_argument("--kb-path", default=None,
                    help="colon-separated directories searched for (file F) names after the TQ's "
                         "project (default: KBDIR, KBDIR/development, ~/.sigmakee/KBs, "
                         "~/.sigmakee/KBs/development)")
    ap.add_argument("--config", default=os.path.join(HOME, ".sigmakee", "KBs", "config.xml"))
    ap.add_argument("--eprover", help="the E executable (default: config.xml, ~/Programs/E, PATH)")
    ap.add_argument("--seed", type=int, help="random seed (default: time)")
    ap.add_argument("--no-halt", action="store_true",
                    help="record contradictions and keep going instead of halting")
    ap.add_argument("--list", action="store_true", help="list the sources and their TQ counts, and exit")
    ap.add_argument("--report", metavar="RUN_DIR",
                    help="rewrite RUN_DIR's report.md and results.csv from its results.jsonl and logs "
                         "(adding proof characteristics to an older run), and exit")
    ap.add_argument("--add-from", metavar="RUN_DIR", action="append", default=[],
                    help="with --report: first add the results of RUN_DIR's TQs that the report "
                         "lacks (repeatable)")
    ap.add_argument("--selection", choices=("sigma", "prover"), default="sigma",
                    help="who selects the axioms: 'sigma' (default; Sigma-rs's SInE) or 'prover' "
                         "(Sigma-rs sends the whole KB, --full-kb, and each prover that can selects "
                         "its own: Vampire's portfolio, E's --auto, Leo-III's relevance filter)")
    ap.add_argument("--archive", metavar="DIR",
                    help="write each TQ to DIR as TPTP problems with shared axiom files (like the "
                         "TPTP library; default: the run's own tptp/).  Without --budget, archive "
                         "the TQs of the sources (or of --archive-from runs) without proving them, "
                         "and exit")
    ap.add_argument("--no-archive", action="store_true", help="do not archive the run's TQs as TPTP")
    ap.add_argument("--keep-tptp", type=int, default=3, metavar="N",
                    help="after a run, delete the tptp/ archives of all runs but the newest N "
                         "(default 3; 0 keeps all)")
    ap.add_argument("--publish", metavar="RUN_DIR", nargs="?", const="",
                    help="put a run's leaderboard, graphs and TPTP problems on the repository's "
                         "gh-pages branch (github.io).  With --budget: the new run, when it "
                         "finishes.  Alone: RUN_DIR (default runs/latest), and exit")
    ap.add_argument("--site-cap", type=float, default=tqsite.SITE_CAP / 2**20, metavar="MB",
                    help="largest site --publish may push (default %(default).0f MB; problems that "
                         "do not fit are left unlinked)")
    ap.add_argument("--repo-cap", type=float, default=tqsite.REPO_CAP / 2**20, metavar="MB",
                    help="--publish refuses when the repository's size on GitHub plus the site "
                         "would pass this (default %(default).0f MB)")
    ap.add_argument("--publish-mode", choices=tqsite.PUBLISH_MODES, default="auto",
                    help="with --publish: 'partial' uploads only the files that changed, as a commit "
                         "on top of the live site; 'full' replaces the site, so older runs' problems "
                         "leave the repository; 'auto' (default) is partial when the live site shows "
                         "the same run, full otherwise")
    ap.add_argument("--dry-run", action="store_true",
                    help="with --publish: build the site in RUN_DIR/site instead of pushing it")
    ap.add_argument("--archive-from", metavar="RUN_DIR", action="append", default=[],
                    help="with --archive and no --budget: archive the TQs of these runs")
    ap.add_argument("--archive-limit", type=int, help="with --archive and no --budget: at most N TQs")
    ap.add_argument("--make-variants", metavar="RUN_DIR", nargs="*",
                    help="write Merge-only, Merge+MILO and all-ontologies versions of every TQ "
                         "proved in these runs (default: every run in --out) to --variants-dir, "
                         "and exit")
    ap.add_argument("--variants-dir", default=os.path.join(HERE, "variants"))
    ap.add_argument("--tq-list", metavar="RUN_DIR|FILE",
                    help="run exactly these TQs, in order, instead of random picks: those of a "
                         "run directory (to repeat a run with other settings) or a file of TQ paths")
    ap.add_argument("--compare", metavar="RUN_DIR", nargs=2,
                    help="compare two runs on the TQs both ran (e.g. --selection sigma against "
                         "--selection prover); writes comparison.md in the second, and exit")
    ap.add_argument("--compare-share", type=float, default=COMPARE_SHARE, metavar="F",
                    help="with --selection sigma: spend this share of the budget re-running the "
                         "run's TQs, in order, with --selection prover, and compare the two "
                         "(default %(default)s; 0 turns it off; skipped when the share is under "
                         f"{COMPARE_MIN // 60} minutes)")
    ap.add_argument("--out", default=os.path.join(HERE, "runs"))
    ap.add_argument("--run-dir", help=argparse.SUPPRESS)
    args = ap.parse_args()
    if args.report:
        sys.exit(rewrite_report(expand(args.report), [expand(d) for d in args.add_from]))
    if args.compare:
        sys.exit(compare_runs(*[expand(d) for d in args.compare]))
    if args.publish is not None and args.budget is None:
        sys.exit(publish_run(expand(args.publish or os.path.join(args.out, "latest")), args))
    if args.budget is None and not args.list and args.make_variants is None and not args.archive \
            and not args.compare:
        ap.error("--budget is required")

    kbpath = [expand(d) for d in args.kb_path.split(":")] if args.kb_path else [
        args.kbdir, os.path.join(args.kbdir, "development"),
        os.path.join(HOME, ".sigmakee", "KBs"), os.path.join(HOME, ".sigmakee", "KBs", "development")]
    sources = read_sources(args.sources)
    for s in sources:
        s.scan()
    config_files = None
    cache = KBCache(args.sumo, CACHE)

    def kb_files(tq, meta, src):
        """The knowledge-base files for a TQ, or (None, why)."""
        nonlocal config_files
        base = []
        if src.opts.get("base_kb") == "config" or (not meta["files"] and src.opts.get("default_kb") == "config"):
            if config_files is None:
                config_files = config_kb_files(args.config, args.kbdir)
            base = config_files
        if meta["files"]:
            files, missing = resolve_files(tq, meta["files"], src, kbpath)
            return (list(dict.fromkeys(base + files)), None) if files else (None, f"(file {missing}) not found")
        if base:
            return base, None
        names = src.opts.get("default_kb", "Merge.kif,Mid-level-ontology.kif").split(",")
        files, missing = resolve_files(tq, names, src, kbpath)
        return (files, None) if files else (None, f"default_kb file {missing} not found")

    by_name = {s.name: s for s in sources}

    def source_for(label, tq):
        """The Source a run's row came from (a grouped one by its NAME-SUBDIR label)."""
        src = by_name.get(label) or by_name.get(re.sub(r"-[^-]+$", "", label))
        return src or Source(label, os.path.dirname(tq), {})

    if args.make_variants is not None:
        runs = [expand(d) for d in args.make_variants] or sorted(
            glob.glob(os.path.join(expand(args.out), "2*")))
        cf = config_kb_files(args.config, args.kbdir)
        make_variants(runs, expand(args.variants_dir),
                      lambda tq, label: kb_files(tq, tq_meta(tq), source_for(label, tq)), args.kbdir, cf)
        sys.exit(0)
    if args.archive and args.budget is None:
        sys.exit(archive_only(args, sources, source_for, kb_files, cache))
    if args.list or not any(s.tqs for s in sources):
        for s in sources:
            print(f"{s.name:12} {len(s.tqs):5} TQs  {s.dir}")
        sys.exit(0 if args.list else "no TQs found")
    sources = [s for s in sources if s.tqs]

    start = time.time()
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = expand(args.run_dir) if args.run_dir else os.path.join(args.out, stamp)
    os.makedirs(os.path.join(run_dir, "logs"))
    compare_secs = args.budget * args.compare_share if args.selection == "sigma" else 0
    if compare_secs < COMPARE_MIN:
        compare_secs = 0
    budget = args.budget - compare_secs
    machine = machine_info({"runs": run_dir, "KB cache": CACHE, "scratch": tempfile.gettempdir()})
    with open(os.path.join(run_dir, "machine.json"), "w") as fh:
        json.dump(machine, fh, indent=1)
    log("machine: " + "; ".join(f"{k} {v}" for k, v in tqsite.machine_rows(machine)))
    latest = os.path.join(args.out, "latest")
    if not args.run_dir and (os.path.islink(latest) or not os.path.exists(latest)):
        if os.path.islink(latest):
            os.remove(latest)
        os.symlink(stamp, latest)
    seed = args.seed if args.seed is not None else int(start)
    rng = random.Random(seed)
    eprover = find_eprover(args.eprover)
    log(f"budget {fmt_dur(budget)}: started {datetime.datetime.now():%H:%M}, will stop by "
        f"{datetime.datetime.fromtimestamp(start + budget):%H:%M} (seed {seed})")
    if compare_secs:
        log(f"then {fmt_dur(compare_secs)} re-running these TQs with --selection prover, to compare")
    tools = {"cvc5": find_cvc5(args.cvc5_dir), "iprover": find_iprover(args.iprover),
             "leo3": find_leo3(args.leo3), "eprover": eprover, "selection": args.selection,
             "tha": {"sumo": find_sumo_tha(args.sumo_tha, args.sumo), "vampire": args.tha_vampire}}
    wanted = args.provers.split(",")
    if args.selection == "prover" and "subprocess" not in wanted and shutil.which("vampire"):
        # Embedded Vampire runs with SInE off inside Sigma-rs; standalone
        # Vampire's portfolio is the Vampire that selects its own axioms.
        wanted.append("subprocess")
    provers = available_provers(args.sumo, eprover, wanted, tools["cvc5"],
                                tools["iprover"], tools["leo3"], tools["tha"])
    log(f"axiom selection: {SELECTION_TEXT[args.selection]}")
    if not provers:
        sys.exit("no provers available")
    log(f"provers: {', '.join(provers)}; sources: " +
        ", ".join(f"{s.name} ({len(s.tqs)})" for s in sources))
    log(f"results in {run_dir}")
    with open(os.path.join(run_dir, "run.json"), "w") as fh:
        json.dump(run_info(args, sources, budget, compare_secs, seed, provers), fh, indent=1)

    rows, done, reason, status = [], set(), "the time budget was spent", 0
    misses = 0
    seen_text = set()
    total = sum(len(s.tqs) for s in sources)
    jsonl = open(os.path.join(run_dir, "results.jsonl"), "a")
    stop = {"flag": False}
    signal.signal(signal.SIGINT, lambda *_: stop.update(flag=True))
    signal.signal(signal.SIGTERM, lambda *_: stop.update(flag=True))

    archive = None if args.no_archive else Archive(
        expand(args.archive) if args.archive else os.path.join(run_dir, "tptp"), args.sumo)
    arch_secs = []        # seconds each archived TQ took, so the budget allows for it
    pending = []          # siblings of a grouped TQ, run right after it
    fixed = read_tq_list(expand(args.tq_list), sources, source_for) if args.tq_list else None
    if fixed is not None:
        log(f"running the {len(fixed)} TQs of {args.tq_list}, in its order")
    try:
        while True:
            if stop["flag"]:
                reason = "interrupted"; break
            if len(done) >= total:
                reason = "every TQ was run once"; break
            if fixed is not None:
                if not fixed:
                    reason = "every listed TQ was run"; break
                src, tq = fixed.pop(0)
            elif pending:
                src, tq = pending.pop(0)
            else:
                src = rng.choices(sources, weights=[s.weight for s in sources])[0]
                if all(t in done for t in src.tqs):
                    sources = [s for s in sources if s is not src]
                    continue
                tq = src.next_tq(rng)
            if tq in done:
                continue
            digest = hashlib.sha1(open(tq, "rb").read()).hexdigest()
            if digest in seen_text:
                # The same TQ under another source (e.g. modal/tests and
                # sumo/tests/Modals): run it once a session.
                done.add(tq)
                continue
            meta = tq_meta(tq)
            limit = min(meta["time"] or args.timeout, args.max_timeout)
            elapsed = time.time() - start
            arch_est = max(arch_secs[-20:]) if arch_secs else 0
            if elapsed + limit + 30 + arch_est > budget:
                # Too long for what is left: leave it for another night and try
                # others; stop when nothing picked in a while fits.
                misses += 1
                if misses >= 200 or budget - elapsed < 31:
                    reason = f"the time budget was spent ({fmt_dur(elapsed)} used)"
                    break
                continue
            misses = 0
            done.add(tq)
            seen_text.add(digest)
            if src.grouped and fixed is None:
                pending += [(src, t) for t in src.siblings(tq) if t not in done]
            files, why = kb_files(tq, meta, src)
            if files is None:
                log(f"skip {tq}: {why}")
                continue
            db, err = cache.get(files)
            if db is None:
                log(f"skip {tq}: the knowledge base did not load:\n{err}")
                continue
            kb = tqkb.kb_stats(files, cache.dir)
            label = src.label(tq)
            name = os.path.basename(tq).replace(".kif.tq", "")
            log(f"[{len(seen_text)}] {label}/{name} (limit {limit:.0f}s, {fmt_dur(time.time() - start)} used)")
            results = {}
            threads = []
            work = tempfile.mkdtemp(prefix="tqb-tptp-")
            tptp = os.path.join(work, name + ".p")
            ext = [b for b in provers if b in EXTERNAL]
            lang = "tff" if (meta["lang"] or "").lower() in ("tff", "thf") else args.lang
            vampire_thf = "thf" in (args.lang, (meta["lang"] or "").lower())
            thf = [b for b in provers
                   if b in THF_READERS or (b in SIGMA_VAMPIRES and vampire_thf)]
            modal_tptp = None
            if thf:
                modal_tptp = export_modal(args.sumo, db, tq, os.path.join(work, name + ".modal.p"),
                                          full_kb=args.selection == "prover")
            modal = set(thf) if modal_tptp else set()
            if modal:
                log(f"    modal THF for {', '.join(b for b in provers if b in modal)}")
            problem_axioms = None
            if [b for b in ext if b not in modal]:
                ok, msg = export_tptp(args.sumo, db, tq, lang, tptp, full_kb=args.selection == "prover")
                if ok:
                    problem_axioms = sum(1 for f in tptp_formulas(tptp) if f[1] not in ("type", "conjecture"))
                else:
                    for b in [b for b in ext if b not in modal]:
                        lp = os.path.join(run_dir, "logs", f"{label}__{name}.{b}.log")
                        open(lp, "w").write(f"# TPTP export failed\n{msg}\n")
                        results[b] = {"status": "Error", "seconds": 0.0, "proof": False,
                                      "cmd": msg, "log": lp}
                    ext = [b for b in ext if b in modal]
            if problem_axioms is None and modal_tptp and ext:
                problem_axioms = sum(1 for f in tptp_formulas(modal_tptp)
                                     if f[1] not in ("type", "conjecture"))
            for b in provers:
                lp = os.path.join(run_dir, "logs", f"{label}__{name}.{b}.log")
                if b in EXTERNAL:
                    if b not in ext:
                        continue
                    problem = modal_tptp if b in modal else tptp
                    job = lambda b=b, lp=lp, problem=problem: results.__setitem__(
                        b, run_external(b, problem, limit, lp, tools, tq))
                else:
                    job = lambda b=b, lp=lp: results.__setitem__(
                        b, run_prover(args.sumo, db, tq, b, eprover, args.lang, limit, lp, args.selection,
                                      tools["tha"], modal=b in modal))
                th = threading.Thread(target=job)
                th.start(); threads.append(th)
            for th in threads:
                th.join()
            if archive:
                t0 = time.time()
                try:
                    archive.add(label, tq, meta, db, files, lang,
                                tptp if set(ext) - modal and args.selection == "sigma" else None)
                except Exception as e:        # an archive failure must not stop the run
                    log(f"  archive: {name}: {e}")
                arch_secs.append(time.time() - t0)
            contra = None
            query = tq_query(tq)
            for b in provers:
                r = dict(results[b], source=label, tq=tq, backend=b, answer=meta["answer"],
                         selection=args.selection, kb=kb, problem_axioms=problem_axioms)
                r["verdict"] = verdict(r, meta["answer"])
                r["features"] = features_of(r, query)
                rows.append(r)
                jsonl.write(json.dumps(r) + "\n"); jsonl.flush()
                if r["status"] == "ContradictoryAxioms" and contra is None:
                    contra = r
            log("    " + "  ".join(f"{b}={cell(results[b] | {'verdict': verdict(results[b], meta['answer'])})}"
                                    for b in provers))
            if contra and contra["backend"] in EXTERNAL and os.path.exists(tptp):
                saved = os.path.join(run_dir, f"{label}__{name}.p")
                shutil.copy(tptp, saved)
                contra["problem"] = saved
            shutil.rmtree(work, ignore_errors=True)
            if contra:
                path = write_contradiction(run_dir, contra, files)
                log(f"CONTRADICTION: {contra['backend']} proved {name} without the conjecture; see {path}")
                if not args.no_halt:
                    reason = f"a contradiction was found ({os.path.relpath(path, run_dir)})"
                    status = 2
                    break
    finally:
        end = time.time()
        write_report(run_dir, rows, provers,
                     {"stamp": stamp, "start": datetime.datetime.fromtimestamp(start).strftime("%Y-%m-%d %H:%M"),
                      "end": datetime.datetime.fromtimestamp(end).strftime("%Y-%m-%d %H:%M"),
                      "budget": budget, "used": end - start, "reason": reason,
                      "selection": args.selection, "machine": machine})
        jsonl.close()
        log(f"done: {reason}; {len({r['tq'] for r in rows})} TQs; report {os.path.join(run_dir, 'report.md')}")
        if archive and arch_secs:
            log(f"TPTP archive: {archive.root} ({len(arch_secs)} TQs, {fmt_dur(sum(arch_secs))})")
        pruned = tqsite.prune_tptp(args.out, args.keep_tptp) if not args.run_dir else []
        if pruned:
            log(f"deleted the TPTP archives of older runs: {', '.join(pruned)}")
    if compare_secs and rows and status == 0 and reason != "interrupted":
        if run_comparison(args, run_dir, start + args.budget - time.time()):
            write_report(run_dir, rows, provers,
                         {"stamp": stamp, "start": datetime.datetime.fromtimestamp(start).strftime("%Y-%m-%d %H:%M"),
                          "end": datetime.datetime.fromtimestamp(end).strftime("%Y-%m-%d %H:%M"),
                          "budget": budget, "used": end - start, "reason": reason,
                          "selection": args.selection, "machine": machine})
    if args.publish is not None and rows:
        publish_run(run_dir, args)
    sys.exit(status)


if __name__ == "__main__":
    main()
