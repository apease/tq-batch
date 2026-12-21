"""tqkb.py -- knowledge-base helpers for tq_batch.py: reading SUO-KIF files form by
form, the size of a knowledge base, where an axiom comes from, and the
declarations of a symbol.  Pure Python; no Sigma-rs needed."""
import hashlib, json, os, re

LOGICAL = {"and", "or", "not", "=>", "<=>", "forall", "exists", "equal"}
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()"]+')
NUMBER = re.compile(r"-?\d+(\.\d+)?([eE]-?\d+)?$")
# Statements that declare or place a symbol (its first argument).
DECL_HEADS = {"instance", "subclass", "subrelation", "subAttribute", "domain", "domainSubclass",
              "range", "rangeSubclass", "partition", "disjointDecomposition", "exhaustiveDecomposition"}


def kif_forms(text):
    """[(line, form text)] of every top-level form, skipping strings and ; comments."""
    out, depth, start, line, start_line = [], 0, 0, 1, 1
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\n":
            line += 1
        elif c == '"':
            i += 1
            while i < n and text[i] != '"':
                if text[i] == "\\":
                    i += 1
                elif text[i] == "\n":
                    line += 1
                i += 1
        elif c == ";":
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif c == "(":
            if depth == 0:
                start, start_line = i, line
            depth += 1
        elif c == ")" and depth:
            depth -= 1
            if depth == 0:
                out.append((start_line, text[start:i + 1]))
        i += 1
    return out


def norm(text):
    """Comparable form of a KIF formula (same rule as tq_batch.norm_kif)."""
    text = re.sub(r"\?[A-Za-z0-9_-]+", "?V", text)
    return re.sub(r"\s+", " ", text.replace("-", "_")).replace("( ", "(").replace(" )", ")").strip()


def symbols(text):
    """Non-logical constants of a form: no variables, connectives, numbers or strings."""
    return {t for t in TOKEN.findall(text)
            if t not in "()" and t[0] not in '?@"' and t not in LOGICAL and not NUMBER.match(t)}


def head_and_arg1(text):
    m = re.match(r"\(\s*([^\s()]+)\s+([^\s()]+)", text)
    return (m.group(1), m.group(2)) if m else (None, None)


class FileForms:
    """The forms of one .kif file, read once."""
    _cache = {}

    def __init__(self, path):
        self.path = path
        self.forms = kif_forms(open(path, encoding="utf-8", errors="replace").read())
        self.by_line = {ln: t for ln, t in self.forms}

    @classmethod
    def get(cls, path):
        key = (path, os.path.getmtime(path))
        if key not in cls._cache:
            cls._cache[key] = cls(path)
        return cls._cache[key]

    def at(self, line):
        """The form that starts on (or, failing that, contains) a line."""
        if line in self.by_line:
            return self.by_line[line]
        best = None
        for ln, t in self.forms:
            if ln <= line:
                best = t
            else:
                break
        return best


def files_key(files):
    return hashlib.sha1("\n".join(f"{f}\t{os.path.getmtime(f)}" for f in files).encode()).hexdigest()[:16]


def kb_stats(files, cachedir):
    """{'files', 'formulas', 'symbols'} of a knowledge base, cached by its files."""
    os.makedirs(cachedir, exist_ok=True)
    path = os.path.join(cachedir, files_key(files) + ".stats3.json")
    if os.path.exists(path):
        return json.load(open(path))
    n, syms = 0, set()
    for f in files:
        for _, t in FileForms.get(f).forms:
            n += 1
            syms |= symbols(t)
    names = [os.path.basename(f) for f in files]
    core = [n for n in ("Merge.kif", "Mid-level-ontology.kif") if n in names]
    rest = [n for n in names if n not in core]
    short = {"Merge.kif": "Merge", "Mid-level-ontology.kif": "MILO"}
    if len(names) >= 40:
        label = f"all SUMO ontologies ({len(names)} files)"
    elif len(rest) <= 3:
        label = " + ".join([short[c] for c in core] + rest)
    else:
        label = " + ".join([short[c] for c in core] + rest[:2]) + f" + {len(rest) - 2} more"
    out = {"files": len(files), "formulas": n, "symbols": len(syms), "label": label}
    json.dump(out, open(path, "w"))
    return out


class KBIndex:
    """Where each formula of a knowledge base comes from, the symbols each file
    uses, and each symbol's declarations."""

    def __init__(self, files):
        self.files = list(files)
        self.home = {}           # norm(form) -> (file, line)
        self.file_symbols = {}   # file -> set of symbols
        self.decls = {}          # symbol -> [(file, line, text)]
        for f in self.files:
            syms = set()
            for ln, t in FileForms.get(f).forms:
                self.home.setdefault(norm(t), (f, ln))
                syms |= symbols(t)
                h, a = head_and_arg1(t)
                if h in DECL_HEADS and a:
                    self.decls.setdefault(a, []).append((f, ln, t))
            self.file_symbols[f] = syms

    def symbols_of(self, files):
        out = set()
        for f in files:
            out |= self.file_symbols.get(f, set())
        return out
