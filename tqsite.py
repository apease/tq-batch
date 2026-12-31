"""Graphs, the leaderboard page and the github.io site of a tq-batch run.

graphs(run_dir, rows, provers)    JPEG graphs of prover performance in RUN/graphs/
leaderboard(run_dir, ...)         RUN/leaderboard.html, in the style of CASC's
                                  division summaries, linking each TQ's TPTP problems
publish(run_dir, ...)             the leaderboard, graphs and TPTP problems on the
                                  repository's gh-pages branch, within a size cap

Standard library only, like tq_batch.py; the graphs also need ImageMagick.
"""
import gzip, html, json, math, os, re, shutil, subprocess, sys, tempfile

PROVED = ("Theorem", "Unsatisfiable")
# Categorical slots in fixed order, so a prover keeps its colour across graphs
# and runs (light, dark).
SERIES = [("#2a78d6", "#3987e5"), ("#eb6834", "#d95926"), ("#1baf7a", "#199e70"),
          ("#eda100", "#c98500"), ("#e87ba4", "#d55181"), ("#008300", "#0ca30c"),
          ("#6250d6", "#9085e9"), ("#e34948", "#e66767")]
SLOT = {"embedded": 0, "e": 1, "native": 2, "cvc5": 3, "iprover": 4, "leo3": 5, "tha": 6,
        "subprocess": 7}
GRAPHS = (("kb-formulas", "knowledge-base formulas", "TQs proved by size of the knowledge base (formulas)"),
          ("kb-symbols", "knowledge-base symbols", "TQs proved by size of the knowledge base (symbols)"),
          ("problem-axioms", "axioms given to the prover", "TQs proved by size of the TPTP problem"),
          ("cactus", "time limit (s)", "TQs proved within a given time"))
MIN_BIN = 3          # a size bin with fewer TQs is not plotted
# The SInE stress test's versions of each TQ, smallest knowledge base first.
VARIANTS = ("merge", "milo", "all")
SINE_GRAPH = ("sine-versions", "TQs proved: Merge only, Merge + MILO, all ontologies")
# GitHub Pages allows a 1 GB site and recommends repositories under 1 GB; stay
# well under both.
SITE_CAP = 250 * 2**20
# A large site's push can stall over HTTPS: send it with a known length, give up
# on a connection that stays under 10 KB/s for a minute, and try again.
PUSH_TRIES = 3
PUSH_OPTS = ("-c", f"http.postBuffer={SITE_CAP * 2}", "-c", "http.lowSpeedLimit=10000",
             "-c", "http.lowSpeedTime=60")
REPO_CAP = 500 * 2**20


def source_key(src):
    """Sort key for source labels: alphabetical, but a grouped source's versions in
    VARIANTS order (sine-merge, sine-milo, sine-all)."""
    m = re.fullmatch(r"(.+)-(" + "|".join(VARIANTS) + ")", src)
    return (m.group(1), VARIANTS.index(m.group(2))) if m else (src, -1)


def _colour(b):
    return SERIES[SLOT.get(b, 7) % len(SERIES)]


def _by_tq(rows):
    by = {}
    for r in rows:
        by.setdefault((r["source"], r["tq"]), {})[r["backend"]] = r
    return by


def _expects_yes(v):
    return (next(iter(v.values())).get("answer") or "yes") == "yes"


def _proved(r):
    return bool(r) and r["status"] in PROVED


def _log_bins(values, per_decade=3):
    """Bin edges spaced evenly in log10, covering the values."""
    lo, hi = math.log10(max(min(values), 1)), math.log10(max(max(values), 1))
    n = max(1, math.ceil((hi - lo) * per_decade + 1e-9))
    return [10 ** (lo + i * (hi - lo) / n) for i in range(n + 1)] if hi > lo else [10 ** lo, 10 ** lo]


def size_series(by, provers, size_of):
    """{prover: [(median size, percent proved, TQs)]} over log-spaced size bins,
    counting only TQs whose expected answer is yes."""
    pts = [(size_of(v), v) for v in by.values() if _expects_yes(v) and size_of(v)]
    if not pts:
        return {}
    edges = _log_bins([s for s, _ in pts])
    bins = [[] for _ in range(len(edges) - 1 or 1)]
    for s, v in pts:
        i = next((i for i in range(len(bins)) if s <= edges[i + 1] * (1 + 1e-9)), len(bins) - 1)
        bins[i].append((s, v))
    out = {b: [] for b in provers}
    for members in bins:
        if len(members) < MIN_BIN:
            continue
        sizes = sorted(s for s, _ in members)
        mid = sizes[len(sizes) // 2]
        for b in provers:
            ok = sum(1 for _, v in members if _proved(v.get(b)))
            out[b].append((mid, 100.0 * ok / len(members), len(members)))
    return out


def cactus_series(by, provers):
    """{prover: [(seconds, TQs proved within that time)]}."""
    out = {}
    for b in provers:
        ts = sorted(v[b]["seconds"] for v in by.values() if _expects_yes(v) and _proved(v.get(b)))
        out[b] = [(t, i + 1) for i, t in enumerate(ts)]
    return out


def _nice(hi):
    """A round axis maximum and tick step at or above hi."""
    if hi <= 0:
        return 1, 1
    mag = 10 ** math.floor(math.log10(hi))
    for m in (1, 2, 2.5, 5, 10):
        if hi <= m * mag:
            top = m * mag
            break
    step = top / 5
    return top, step


def _fmt(x):
    if x >= 10000:
        return f"{x / 1000:.0f}K"
    if x >= 1000:
        return f"{x:,.0f}"
    return f"{x:g}" if x == int(x) else f"{x:.1f}"


def _svg_head(W, H, L, R, title, provers, swatch):
    """An SVG's opening, styles (light and dark), background, title and a legend
    of provers (swatch: 'line' or 'box')."""
    css = ("svg{font:12px system-ui,-apple-system,'Segoe UI',sans-serif}"
           ".bg{fill:#fcfcfb}.t1{fill:#0b0b0b}.t2{fill:#52514e}.grid{stroke:#e4e3df;stroke-width:1}"
           ".ax{stroke:#a8a7a1;stroke-width:1}.ring{stroke:#fcfcfb}" +
           "".join(f".s{i}{{stroke:{c[0]}}}.f{i}{{fill:{c[0]}}}" for i, c in enumerate(SERIES)) +
           "@media (prefers-color-scheme:dark){.bg{fill:#1a1a19}.t1{fill:#f0efec}.t2{fill:#c3c2b7}"
           ".grid{stroke:#353533}.ax{stroke:#6b6a65}.ring{stroke:#1a1a19}" +
           "".join(f".s{i}{{stroke:{c[1]}}}.f{i}{{fill:{c[1]}}}" for i, c in enumerate(SERIES)) + "}")
    e = html.escape
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-style="normal" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'role="img" aria-label="{e(title)}"><style>{css}</style>',
           f'<rect class="bg" width="{W}" height="{H}"/>',
           f'<text class="t1" x="{L}" y="24" font-size="15" font-weight="600">{e(title)}</text>']
    lx, ly = L, 50
    for b in provers:
        name = PROVER_NAMES.get(b, b)
        wdt = 34 + 7 * len(name)
        if lx + wdt > W - R:
            lx, ly = L, ly + 20
        i = SLOT.get(b, 7) % len(SERIES)
        mark = (f'<line class="s{i}" x1="{lx}" y1="{ly - 4}" x2="{lx + 18}" y2="{ly - 4}" '
                f'stroke-width="2" stroke-linecap="round"/>' if swatch == "line" else
                f'<rect class="f{i}" x="{lx + 4}" y="{ly - 10}" width="10" height="10" rx="2"/>')
        out.append(mark + f'<text class="t2" x="{lx + 24}" y="{ly}">{e(name)}</text>')
        lx += wdt
    return out


def svg_bars(groups, provers, ylabel, title):
    """A grouped bar chart as a standalone SVG: groups = [(label, {prover: (percent,
    proved, of)})], in order; one bar per prover, in its fixed colour, a 2px gap
    between bars, a <title> tooltip on each."""
    W, H, L, R, T, B = 760, 440, 64, 24, 92, 56
    pw, ph = W - L - R, H - T - B
    if not groups or not provers:
        return None
    fy = lambda y: T + ph - ph * y / 100
    gw = pw / len(groups)
    bw = min(28, (gw * 0.8 - 2 * (len(provers) - 1)) / len(provers))
    out = _svg_head(W, H, L, R, title, provers, "box")
    e = html.escape
    for i in range(6):
        y = fy(20 * i)
        out.append(f'<line class="grid" x1="{L}" x2="{L + pw}" y1="{y:.1f}" y2="{y:.1f}"/>'
                   f'<text class="t2" x="{L - 8}" y="{y + 4:.1f}" text-anchor="end">{20 * i}</text>')
    for g, (label, vals) in enumerate(groups):
        x0 = L + g * gw + (gw - len(provers) * bw - 2 * (len(provers) - 1)) / 2
        n = max((v[2] for v in vals.values()), default=0)
        out.append(f'<text class="t2" x="{L + g * gw + gw / 2:.1f}" y="{T + ph + 20}" '
                   f'text-anchor="middle">{e(label)} ({n} TQs)</text>')
        for k, b in enumerate(provers):
            if b not in vals:
                continue
            pct, ok, of = vals[b]
            x, top, base = x0 + k * (bw + 2), fy(pct), T + ph
            r = min(4, bw / 2, max(base - top, 0))
            d = (f"M{x:.1f},{base:.1f}V{top + r:.1f}Q{x:.1f},{top:.1f} {x + r:.1f},{top:.1f}"
                 f"H{x + bw - r:.1f}Q{x + bw:.1f},{top:.1f} {x + bw:.1f},{top + r:.1f}V{base:.1f}Z")
            tip = f"{PROVER_NAMES.get(b, b)}, {label}: {ok} of {of} TQs proved ({pct:.0f}%)"
            out.append(f'<path class="f{SLOT.get(b, 7) % len(SERIES)}" d="{d}"><title>{e(tip)}</title></path>')
    out.append(f'<line class="ax" x1="{L}" x2="{L + pw}" y1="{T + ph}" y2="{T + ph}"/>'
               f'<text class="t2" transform="translate(16 {T + ph / 2}) rotate(-90)" '
               f'text-anchor="middle">{e(ylabel)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def sine_groups(by, provers):
    """svg_bars groups for the sine-* sources, in VARIANTS order (TQs expecting yes)."""
    out = []
    for v in VARIANTS:
        items = [x for (s, _), x in by.items() if s == f"sine-{v}" and _expects_yes(x)]
        if not items:
            continue
        vals = {}
        for b in provers:
            ran = [x for x in items if b in x]
            if ran:
                ok = sum(1 for x in ran if _proved(x[b]))
                vals[b] = (100.0 * ok / len(ran), ok, len(ran))
        out.append((f"sine-{v}", vals))
    return out


def svg_chart(series, provers, xlabel, ylabel, title, log_x, step=False, y_max=None):
    """A line chart as a standalone SVG: one 2px line per prover, a legend above,
    hairline grid, a <title> tooltip on each point, light and dark styles."""
    W, H, L, R, T, B = 760, 440, 64, 24, 92, 56
    pw, ph = W - L - R, H - T - B
    xs = [x for b in provers for x, *_ in series.get(b, [])]
    ys = [y for b in provers for _, y, *_ in series.get(b, [])]
    if not xs:
        return None
    if log_x:
        x0, x1 = math.floor(math.log10(max(min(xs), 1))), math.ceil(math.log10(max(max(xs), 10)))
        x1 = max(x1, x0 + 1)
        fx = lambda x: L + pw * (math.log10(max(x, 1)) - x0) / (x1 - x0)
        xticks = [10 ** e for e in range(x0, x1 + 1)]
    else:
        top, st = _nice(max(xs))
        fx = lambda x: L + pw * x / top
        xticks = [st * i for i in range(6)]
    ytop, yst = (y_max, y_max / 5) if y_max else _nice(max(ys) or 1)
    fy = lambda y: T + ph - ph * y / ytop
    out = _svg_head(W, H, L, R, title, provers, "line")
    e = html.escape
    for i in range(6):
        y = fy(yst * i)
        out.append(f'<line class="grid" x1="{L}" x2="{L + pw}" y1="{y:.1f}" y2="{y:.1f}"/>'
                   f'<text class="t2" x="{L - 8}" y="{y + 4:.1f}" text-anchor="end">{_fmt(yst * i)}</text>')
    for xt in xticks:
        x = fx(xt)
        out.append(f'<line class="ax" x1="{x:.1f}" x2="{x:.1f}" y1="{T + ph}" y2="{T + ph + 4}"/>'
                   f'<text class="t2" x="{x:.1f}" y="{T + ph + 18}" text-anchor="middle">{_fmt(xt)}</text>')
    out.append(f'<line class="ax" x1="{L}" x2="{L + pw}" y1="{T + ph}" y2="{T + ph}"/>')
    out.append(f'<text class="t2" x="{L + pw / 2}" y="{H - 12}" text-anchor="middle">{e(xlabel)}</text>'
               f'<text class="t2" transform="translate(16 {T + ph / 2}) rotate(-90)" '
               f'text-anchor="middle">{e(ylabel)}</text>')
    for b in provers:
        pts = series.get(b, [])
        if not pts:
            continue
        cls = f"s{SLOT.get(b, 7) % len(SERIES)}"
        if step:
            d = f"M{fx(0):.1f},{fy(0):.1f}"
            for x, y in pts:
                d += f"H{fx(x):.1f}V{fy(y):.1f}"
        else:
            d = "M" + "L".join(f"{fx(p[0]):.1f},{fy(p[1]):.1f}" for p in pts)
        out.append(f'<path class="{cls}" d="{d}" fill="none" stroke-width="2" '
                   f'stroke-linejoin="round" stroke-linecap="round"/>')
        marks = pts[-1:] if step else pts
        for p in marks:
            tip = (f"{PROVER_NAMES.get(b, b)}: {p[1]} proved within {p[0]:.1f}s" if step else
                   f"{PROVER_NAMES.get(b, b)}: {p[1]:.0f}% of {p[2]} TQs (median size {_fmt(p[0])})")
            out.append(f'<circle class="f{cls[1:]} ring" cx="{fx(p[0]):.1f}" cy="{fy(p[1]):.1f}" r="4" '
                       f'stroke-width="2"><title>{e(tip)}</title></circle>')
    out.append("</svg>")
    return "\n".join(out)


def _write_jpeg(svg, path):
    """Render svg to the JPEG file path at twice its size with ImageMagick; False when
    ImageMagick is missing or fails."""
    tool = shutil.which("magick") or shutil.which("convert")
    if not tool:
        return False
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg)
    try:
        r = subprocess.run([tool, "-density", "192", f.name, "-quality", "90", path],
                           capture_output=True)
        return r.returncode == 0 and os.path.exists(path)
    finally:
        os.remove(f.name)


def graphs(run_dir, rows, provers):
    """Write RUN/graphs/*.jpg; return [(file, caption)] for those drawn."""
    by = _by_tq(rows)
    kb = lambda key: lambda v: next((r["kb"][key] for r in v.values() if r.get("kb")), None)
    pa = lambda v: next((r["problem_axioms"] for r in v.values() if r.get("problem_axioms")), None)
    data = {"kb-formulas": size_series(by, provers, kb("formulas")),
            "kb-symbols": size_series(by, provers, kb("symbols")),
            "problem-axioms": size_series(by, provers, pa),
            "cactus": cactus_series(by, provers)}
    gdir = os.path.join(run_dir, "graphs")
    os.makedirs(gdir, exist_ok=True)
    charts = []
    for name, xlabel, title in GRAPHS:
        cactus = name == "cactus"
        charts.append((name, title, svg_chart(data[name], provers, xlabel,
                                              "TQs proved" if cactus else "% of TQs proved", title,
                                              log_x=not cactus, step=cactus,
                                              y_max=None if cactus else 100)))
    name, title = SINE_GRAPH
    groups = sine_groups(by, provers)
    charts.append((name, title,
                   svg_bars(groups, provers, "% of TQs proved", title) if len(groups) > 1 else None))
    made = []
    for name, title, svg in charts:
        for ext in (".svg", ".jpg"):
            if os.path.exists(os.path.join(gdir, name + ext)):
                os.remove(os.path.join(gdir, name + ext))
        if not svg:
            continue
        if _write_jpeg(svg, os.path.join(gdir, name + ".jpg")):
            made.append((f"graphs/{name}.jpg", title))
        else:
            print(f"graphs: could not render {name}.jpg (is ImageMagick installed?)",
                  file=sys.stderr)
    return made


GRAPH_NOTE = ("Only TQs whose expected answer is yes are counted.  Sizes are binned evenly on a "
              f"log scale; a point is the median size of its bin's TQs, and bins of fewer than {MIN_BIN} "
              "TQs are left out.  The cactus graph counts the TQs each prover proved within each time.")


# ------------------------------------------------------------------ leaderboard

CASC_CSS = """
body{font-family:Arial,Helvetica,sans-serif;margin:16px;color:#000;background:#fff}
h1{font-size:20px} h2{font-size:16px;margin-top:28px}
table{border-collapse:collapse;margin:8px 0 18px}
th,td{border:1px solid #888;padding:2px 6px;font-size:13px}
th{font-weight:bold;text-align:center} td{text-align:center}
td.l,th.l{text-align:left}
.small{font-size:11px;font-weight:normal}
.key span{padding:1px 6px;margin-right:4px}
tr.prob td{font-size:12px;white-space:nowrap}
td.ok{background:#d7f5d7} td.uv{background:#eef7c9} td.bad{background:#ffc0cb}
img{max-width:100%;height:auto;border:1px solid #ccc;margin:6px 0}
"""
PLACE = ("SKYBLUE", "LIME", "YELLOW")
SIGMA_RS = "https://github.com/ontologyportal/sigma-rs"
TQ_BATCH = "https://github.com/apease/tq-batch"
# backend: (home page or repository, description)
SYSTEMS = {
    "embedded": (SIGMA_RS, "Vampire linked into Sigma-rs as a library (the sumo executable's "
                 "embedded backend), on Sigma-rs's TPTP translation."),
    "subprocess": ("https://vprover.github.io/", "The Vampire executable, run by Sigma-rs as a "
                   "separate process with its default strategy (its CASC portfolio when the prover "
                   "selects the axioms)."),
    "e": ("https://www.eprover.org/", "E, the equational superposition prover, run by Sigma-rs "
          "with --auto."),
    "native": (SIGMA_RS, "SUPr (SUMO Prover), Sigma-rs's own saturation prover built for SUMO. "
               "It prints no proof, so its proofs are not checked."),
    "cvc5": ("https://cvc5.github.io/", "The cvc5 SMT solver, with its CASC package's strategy "
             "schedule, on SMT-LIB converted from the TPTP problem; conjecture use is checked "
             "with its unsat core."),
    "iprover": ("https://gitlab.com/korovin/iprover", "iProver, an instantiation-based prover "
                "(Inst-Gen) combined with superposition."),
    "leo3": ("https://github.com/leoprover/Leo-III", "Leo-III, a higher-order prover, with E as "
             "its first-order back end. Proofs E closes cite every clause, so they are not checked."),
    "tha": ("https://github.com/apease/vampire/tree/thf-arith", "THA-Vampire: a Vampire build "
            "that handles arithmetic in THF (higher-order) input, run with its portfolio on "
            "Sigma-rs's THF translation. Its proofs are checked for the negated conjecture."),
}
SINE_TEXT = ("TQs some run proved, rewritten to load {}, to show how axiom selection copes when "
             "most of the knowledge base is irrelevant.")
# source (or the prefix of a grouped source's label): (page, description)
CATEGORIES = {
    "sumo": ("https://github.com/ontologyportal/sumo/tree/master/tests", "SUMO's own test "
             "questions, against the whole SUMO knowledge base unless a TQ names its files."),
    "chaining": ("https://github.com/ontologyportal/sumo/tree/master/tests/Chaining", "Proofs "
                 "that chain several SUMO rules, such as parent, ancestor and location rules."),
    "combined": ("https://github.com/ontologyportal/sumo/tree/master/tests/Combined", "Modal, "
                 "temporal and spatial reasoning combined in one proof."),
    "medicine": ("https://github.com/ontologyportal/sumo/tree/master/tests", "SUMO's "
                 "MedicalConditions and Pharmacology tests: medical conditions, anatomy and drugs."),
    "temporal": ("https://github.com/apease/temporal", "Gregorian calendar arithmetic in SUMO."),
    "spatial": ("https://github.com/apease/spatial", "Spatial word problems in SUMO."),
    "winograd": ("https://github.com/apease/winograd", "Winograd schemas (WSC285) formalized "
                 "in SUMO."),
    "modal": ("https://github.com/ontologyportal/modal", "The possible-worlds (Kripke) THF "
              "translation of SUMO's modal operators."),
    "sine-merge": (TQ_BATCH, SINE_TEXT.format("only Merge.kif, with the axioms their proofs cite "
                                              "from other files written into the TQ")),
    "sine-milo": (TQ_BATCH, SINE_TEXT.format("Merge.kif and Mid-level-ontology.kif, with the "
                                             "axioms their proofs cite from other files written "
                                             "into the TQ")),
    "sine-all": (TQ_BATCH, SINE_TEXT.format("every ontology of SUMO's config.xml")),
    "energy": ("https://github.com/apease/energy", "Scenarios of an OutBack/MATE3 home power "
               "system, against SUMO and the energy project's EnergySystems.kif."),
    "buildings": ("https://github.com/apease/buildings", "Building materials, components and construction tools."),
    "tha": (None, "Vampire THF arithmetic suite: what Vampire handles when arithmetic occurs "
            "inside THF input, arithmetic alone and mixed with higher-order reasoning."),
}


def _bytes(n):
    if n is None:
        return "?"
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if n < 1024 or unit == "TiB":
            return f"{n:.0f} {unit}" if unit in ("B", "KiB") or n >= 100 else f"{n:.1f} {unit}"
        n /= 1024


def _count(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def machine_rows(m):
    """[(label, text)] describing a run's machine (from machine.json); [] when not recorded."""
    if not m:
        return []
    c, mem = m.get("cpu", {}), m.get("memory", {})
    parts = [_count(c[k], w) for k, w in (("sockets", "socket"), ("cores", "core"), ("threads", "thread"))
             if c.get(k)]
    if c.get("max_mhz"):
        parts.append(f"up to {c['max_mhz'] / 1000:.2f} GHz")
    if c.get("usable") and c["usable"] != c.get("threads"):
        parts.append(f"{c['usable']} usable by this run")
    rows = [("CPU", c.get("model", "unknown") + (f" ({', '.join(parts)})" if parts else "")),
            ("Memory", _bytes(mem.get("total"))
             + (f" ({_bytes(mem['available'])} free at the start)" if mem.get("available") else ""))]
    same = {}
    for label, s in m.get("storage", {}).items():
        kind = " ".join(x for x in (s.get("kind"), s.get("fstype")) if x) or "unknown"
        free = f", {_bytes(s['free'])} free" if s.get("free") is not None else ""
        same.setdefault(f"{kind}, {_bytes(s.get('total'))}{free}", []).append(label)
    rows += [(f"Storage ({', '.join(labels)})", text) for text, labels in same.items()]
    s = m.get("slurm")
    if s:
        rows.append(("Slurm", ", ".join(x for x in (
            s.get("partition") and f"partition {s['partition']}", s.get("cpus") and f"{s['cpus']} CPUs",
            s.get("mem") and f"{_bytes(s['mem'])} memory") if x) or "yes"))
    o = m.get("os", {})
    os_text = ", ".join(x for x in (o.get("name"), o.get("kernel"), o.get("arch"),
                                     o.get("python") and f"Python {o['python']}") if x)
    return rows + ([("OS", os_text)] if os_text else []) + ([("Note", m["note"])] if m.get("note") else [])


COMPARE_TEXT = ("The last part of the budget re-ran {n} of these TQs, in the same order, with "
                "--selection prover: Sigma-rs sends the whole KB, and each prover that can selects its "
                "own axioms (Vampire's portfolio, E's --auto, Leo-III's relevance filter); the others "
                "get the whole KB.  A is this run, with Sigma-rs's SInE; B is the re-run ({dir}/).  "
                "Counts are TQs whose result agrees with the expected answer.")


PREVIOUS_TEXT = ("The TQs this run and the previous run ({prev}) both ran: {n} TQs.  A is the "
                 "previous run, B this one.  Counts are TQs whose result agrees with the expected "
                 "answer; a change is a TQ whose agreement flipped for a prover.")


def comparison_summary(run_dir, name="comparison.md"):
    """The summary of RUN/NAME (as compare_runs writes it): {a, b, common, table, any,
    changes}, the tables as markdown rows; None when there is none."""
    try:
        text = open(os.path.join(run_dir, name)).read()
    except OSError:
        return None
    m = re.search(r"\n## Summary\n\n(.*?)\n\nProved by at least one prover: ([^\n]*)", text, re.S)
    n = re.search(r"; (\d+) TQs ran in both", text)
    runs = re.search(r"^# Comparison of runs (\S+) and (\S+)", text)
    if not m or not n or not runs:
        return None
    ch = re.search(r"\n## TQs whose result changed\n\n[^\n]*\n\n(.*?)(?:\n\n|\n?$)", text, re.S)
    return {"a": runs.group(1), "b": runs.group(2), "common": int(n.group(1)),
            "table": m.group(1).splitlines(), "any": m.group(2),
            "changes": ch.group(1).splitlines() if ch else []}


def _md_table_html(lines):
    e = html.escape
    rows = [[x.strip() for x in line.strip().strip("|").split("|")] for line in lines
            if not re.fullmatch(r"\|[-:| ]+\|", line.strip())]
    if not rows:
        return []
    cell = lambda tag, i, x: f'<{tag} class="{"l" if i < 2 and not re.match(r"^[0-9 /s.-]+$", x) else ""}">{e(x)}</{tag}>'
    return (["<table>", "<tr>" + "".join(cell("th", i, x) for i, x in enumerate(rows[0])) + "</tr>"] +
            ["<tr>" + "".join(cell("td", i, x) for i, x in enumerate(r)) + "</tr>" for r in rows[1:]] +
            ["</table>"])


def _comparison_html(run_dir, href):
    c = comparison_summary(run_dir)
    if not c:
        return []
    e = html.escape
    return (['<h2 id="selection">Axiom selection: Sigma-rs\'s SInE against the provers\' own</h2>',
             f"<p>{e(COMPARE_TEXT.format(n=c['common'], dir='prover-selection'))}  "
             f'The <a href="{e(href)}">full comparison</a> breaks this down by source, KB size and '
             "problem size, and lists every TQ whose result changed.</p>"] + _md_table_html(c["table"]) +
            [f"<p>Proved by at least one prover: {e(c['any'])}</p>"])


def _previous_html(run_dir, href):
    c = comparison_summary(run_dir, "previous.md")
    if not c and not re.fullmatch(r"\d{8}-\d{6}", os.path.basename(run_dir.rstrip("/"))):
        return []
    if not c:
        return ['<h2 id="previous">Changes since the previous run</h2>',
                "<p>There is no earlier run to compare with.</p>"]
    e = html.escape
    h = ['<h2 id="previous">Changes since the previous run</h2>',
         f"<p>{e(PREVIOUS_TEXT.format(prev=c['a'], n=c['common']))}  "
         f'The <a href="{e(href)}">full comparison</a> breaks this down by source, KB size and '
         "problem size.</p>"] + _md_table_html(c["table"]) + [
         f"<p>Proved by at least one prover: {e(c['any'])}</p>"]
    rows = [l for l in c["changes"] if l.startswith("|")][2:]
    if not c["common"]:
        return h
    if not rows:
        return h + ["<p>No changes: every prover agreed with the expected answer on the same TQs "
                    "in both runs.</p>"]
    return h + [f"<p>{len(rows)} TQs changed.  <b>+</b> = agrees with the expected answer in this "
                "run but not in the previous one; <b>-</b> = the reverse.</p>"] + _md_table_html(c["changes"])


def categories_html(by, info):
    """The table of test categories: TQs available, selected for this run, and (when the
    run has one) re-run in its axiom-selection comparison."""
    e = html.escape
    avail = (info or {}).get("available", {})
    sel = {}
    for s_, _ in by:
        sel[s_] = sel.get(s_, 0) + 1
    labels = sorted(set(avail) | set(sel), key=source_key)
    note = (" (counted when this page was made, not when the run started)"
            if (info or {}).get("counted_after") else "")
    h = ['<h2 id="categories-run">TQs per category</h2>',
         f"<p><b>Available</b>: the TQs in the category's directory{note}. <b>Selected</b>: the TQs "
         'this run tested (see <a href="methods.html#selection">how TQs are selected</a>).</p>',
         '<table><tr><th class="l">category</th><th>available</th><th>selected</th></tr>']
    for l in labels:
        h.append(f'<tr><td class="l">{_link(CATEGORIES, "cat", l, l)}</td>'
                 f"<td>{avail.get(l, '?')}</td><td>{sel.get(l, 0)}</td></tr>")
    h.append(f'<tr><td class="l"><b>all</b></td><td>{sum(avail.values()) if avail else "?"}</td>'
             f"<td>{len(by)}</td></tr></table>")
    return h


def read_run_info(run_dir):
    """RUN/run.json: the settings and category sizes a run recorded, or None."""
    try:
        with open(os.path.join(run_dir, "run.json")) as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _anchor(kind, key):
    return f"{kind}-{re.sub(r'[^A-Za-z0-9]+', '-', key)}"


def _info(table, key):
    return table.get(key) or table.get(re.sub(r"-[^-]+$", "", key)) or (None, None)


def _link(table, kind, key, text):
    """text linked to key's page, or to its description on this page."""
    url, _ = _info(table, key)
    return f'<a href="{html.escape(url or "#" + _anchor(kind, key))}">{html.escape(text)}</a>'


def _descriptions(title, table, kind, keys, name=lambda k: k):
    h = [f"<h2>{title}</h2>", "<dl>"]
    for k in keys:
        url, text = _info(table, k)
        more = f' <a href="{html.escape(url)}">{html.escape(url)}</a>' if url else ""
        h.append(f'<dt id="{_anchor(kind, k)}"><b>{html.escape(name(k))}</b></dt>'
                 f"<dd>{html.escape(text or 'No description yet.')}{more}</dd>")
    return h + ["</dl>"]


def tptp_files(tptp_root, source, tq):
    """{version: path relative to tptp_root} of a TQ's archived problems."""
    name = os.path.basename(tq)[:-len(".kif.tq")]
    out = {}
    pdir = os.path.join(tptp_root, "Problems", source)
    for fc in "+_^":
        for ver in "12":
            rel = f"Problems/{source}/{name}{fc}{ver}.p"
            if os.path.exists(os.path.join(tptp_root, rel)):
                out[ver] = rel
    return out if os.path.isdir(pdir) else {}


def _division(title, items, provers, source=None):
    """A CASC-style summary table for these TQs, provers ranked by TQs solved."""
    yes = [v for v in items if _expects_yes(v)]
    no = [v for v in items if not _expects_yes(v)]
    stats = {}
    for b in provers:
        solved = [v[b] for v in yes if _proved(v.get(b))]
        stats[b] = {"solved": len(solved),
                    "solutions": sum(1 for r in solved if r.get("proof") and r.get("verdict") == "ok"),
                    "time": sum(r["seconds"] for r in solved) / len(solved) if solved else None,
                    "wrong": sum(1 for v in no if _proved(v.get(b)))}
    order = sorted(provers, key=lambda b: (-stats[b]["solved"], stats[b]["time"] or 1e9))
    ranks = sorted({s["solved"] for s in stats.values() if s["solved"]}, reverse=True)[:len(PLACE)]
    place = {b: PLACE[ranks.index(stats[b]["solved"])] for b in order if stats[b]["solved"] in ranks}
    e = html.escape
    head = _link(CATEGORIES, "cat", source, title) if source else e(title)
    h = [f'<table><tr><th class="l" bgcolor="GREY"><span class="small">{head}</span></th>']
    for b in order:
        bg = f' bgcolor="{place[b]}"' if b in place else ""
        h.append(f"<th{bg}>{_link(SYSTEMS, 'sys', b, PROVER_NAMES.get(b, b))}</th>")
    h.append("</tr>")
    rows_ = [(f"Solved/{len(yes)}", lambda s: f"{s['solved']}/{len(yes)}"),
             (f"Solutions/{len(yes)}", lambda s: f"{s['solutions']}/{len(yes)}"),
             ("Av. time over solved", lambda s: "-" if s["time"] is None else f"{s['time']:.2f}")]
    if no:
        rows_.append((f"Wrong/{len(no)}", lambda s: f"{s['wrong']}/{len(no)}"))
    for label, f in rows_:
        h.append(f'<tr><td class="l">{e(label)}</td>' + "".join(f"<td>{f(stats[b])}</td>" for b in order)
                 + "</tr>")
    h.append("</table>")
    return h


def _cell(r, expects_yes):
    if r is None:
        return "<td>-</td>"
    short = SHORT.get(r["status"], r["status"])
    if r["status"] in PROVED:
        cls = "ok" if expects_yes and r.get("proof") else ("uv" if expects_yes else "bad")
        return f'<td class="{cls}">{r["seconds"]:.1f}{"" if r.get("proof") else "*"}</td>'
    if r["status"] in ("ContradictoryAxioms", "TQContradiction"):
        return f'<td class="bad">{html.escape(short)}</td>'
    return f"<td>{html.escape(short)}</td>"


def leaderboard(run_dir, rows, provers, meta, tptp_root=None, linked=None, graph_files=(),
                href_root=None, suffix=""):
    """Write RUN/leaderboard.html and return its path.  linked: the problem
    paths (relative to tptp_root) the page may link to; default all that exist.
    Links go to href_root/PATH+suffix (default: tptp_root relative to run_dir)."""
    by = _by_tq(rows)
    e = html.escape
    info = read_run_info(run_dir)
    methods_page(run_dir, meta, provers, info)
    tptp_root = tptp_root or os.path.join(run_dir, "tptp")
    rel_root = href_root or (os.path.relpath(tptp_root, run_dir) if os.path.isdir(tptp_root) else None)
    sel = {"sigma": "Sigma-rs's SInE selected the axioms; every prover got that selection.",
           "prover": "Sigma-rs sent the whole knowledge base; provers that can select axioms did."}
    h = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
         f"<title>tq-batch results {e(meta['stamp'])}</title>",
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f"<style>{CASC_CSS}</style></head><body>",
         f"<h1>tq-batch results: run {e(meta['stamp'])}</h1>",
         '<p><b><a href="methods.html">How this run was conducted</a></b>: how TQs were selected '
         "from the categories, the time limit of each TQ and prover, and how the budget was spent.  "
         '<a href="#previous">Changes since the previous run</a>.</p>',
         f"<p>SUMO test questions (TQs) translated to TPTP by Sigma-rs and given to each prover. "
         f"Started {e(meta.get('start', '?'))}, finished {e(meta.get('end', '?'))}; {len(by)} TQs. "
         f"{e(sel.get(meta.get('selection', 'sigma'), ''))}</p>",
         *([f"<p><b>Machine</b>: " + "; ".join(f"{e(k)} {e(v)}" for k, v in machine_rows(meta.get("machine")))
            + ".</p>"] if meta.get("machine") else []),
         '<hr><span class="key">Colour key: <span style="background-color:SKYBLUE">1st place</span>'
         '<span style="background-color:LIME">2nd place</span>'
         '<span style="background-color:YELLOW">3rd place</span></span><hr>',
         "<p>Prover and category names link to their home pages or repositories; "
         '<a href="#systems">Systems</a> and <a href="#categories">Test categories</a> at the end '
         "describe each.</p>",
         "<p><b>Solved</b>: TQs with expected answer yes that the prover proved. <b>Solutions</b>: "
         "those proved with a proof that was checked to use the conjecture (SUPr prints no proof, "
         "and Leo-III's proofs closed by E are not checked). "
         "<b>Wrong</b>: TQs with expected answer no that the prover proved. Times are wall-clock "
         "seconds.</p>"]
    h += categories_html(by, info)
    h += _division("All TQs", list(by.values()), provers)
    n_yes = sum(1 for v in by.values() if _expects_yes(v))
    h.append(f"<p>{len(by)} TQs: {n_yes} expect yes, counted in Solved and Solutions; "
             f"{len(by) - n_yes} expect no, counted in Wrong.</p>")
    for src in sorted({s for s, _ in by}, key=source_key):
        if src == "sine-" + VARIANTS[0]:
            sine = next((f for f, _ in graph_files if f.endswith(SINE_GRAPH[0] + ".jpg")), None)
            if sine:
                h += ["<h2>SInE stress test: Merge only, Merge + MILO, all ontologies</h2>",
                      "<p>The same TQs, with the knowledge base growing from Merge.kif alone to "
                      "Merge.kif and Mid-level-ontology.kif to every ontology of SUMO.  Bars are the "
                      "share of each version's TQs (expected answer yes) that each prover proved.</p>",
                      f'<div><img src="{e(sine)}" width="760" alt="{e(SINE_GRAPH[1])}"></div>']
        h += _division(src, [v for (s, _), v in by.items() if s == src], provers, src)
    size_graphs = [(f, cap) for f, cap in graph_files if not f.endswith(SINE_GRAPH[0] + ".jpg")]
    if size_graphs:
        h.append("<h2>Performance by problem size</h2>")
        h.append(f"<p>{e(GRAPH_NOTE)}</p>")
        for f, cap in size_graphs:
            h.append(f'<div><img src="{e(f)}" width="760" alt="{e(cap)}"></div>')
    gz_note = (" The files are gzipped: <code>gunzip</code> them after downloading, and for a KB "
               "problem also download the axiom files it includes, from <code>tptp/Axioms/</code>."
               if suffix == ".gz" else "")
    h += _comparison_html(run_dir, "comparison.md")
    h += _previous_html(run_dir, "previous.md")
    h += ["<h2>Every TQ</h2>",
          "<p>Each TQ links to its TPTP problems: <b>SInE</b> is exactly the problem the provers were "
          "given (Sigma-rs's SInE selection); <b>KB</b> is the whole knowledge base, by "
          "<code>include('Axioms/...')</code> (set <code>$TPTP</code> to the directory holding "
          "<code>Axioms/</code>)." + gz_note + " A cell gives the prover's time when it proved the TQ (* = no "
          "checked proof), otherwise its status.</p>",
          '<table class="key"><tr><th class="l" colspan="2">Cell key</th></tr>'
          '<tr><td class="ok">2.3</td><td class="l">proved, with a proof checked to use the '
          "conjecture (time in seconds)</td></tr>"
          '<tr><td class="uv">2.3*</td><td class="l">proved, but the prover gave no proof that '
          "could be checked (SUPr, Leo-III via E)</td></tr>"
          '<tr><td class="bad">2.3</td><td class="l">wrong: proved a TQ whose expected answer is '
          "no</td></tr>"
          '<tr><td class="bad">CONTRA</td><td class="l">proof that did not use the conjecture: the '
          "knowledge base is inconsistent (TQ-CONTRA: the TQ's own assertions contradict it)</td></tr>"
          '<tr><td>T/O</td><td class="l">not proved: T/O = timeout, GaveUp = search ended without '
          "a proof, CSat/Sat = counter-model found, Hang = killed after ignoring its time limit, "
          "Unknown = finished with no verdict, Error / TypeError / Inappropriate = the prover failed "
          "or rejected the input</td></tr>"
          '<tr><td>-</td><td class="l">not run</td></tr></table>',
          '<table><tr><th class="l">source</th><th class="l">TQ</th><th>TPTP</th><th>expected</th>'
          "<th>KB formulas</th><th>axioms given</th>" +
          "".join(f"<th>{_link(SYSTEMS, 'sys', b, PROVER_NAMES.get(b, b))}</th>" for b in provers)
          + "</tr>"]
    for (src, tq), v in sorted(by.items(), key=lambda kv: (source_key(kv[0][0]), kv[0][1])):
        name = os.path.basename(tq)[:-len(".kif.tq")]
        files = tptp_files(tptp_root, src, tq) if os.path.isdir(tptp_root) else {}
        links = []
        for ver, label in (("2", "SInE"), ("1", "KB")):
            p = files.get(ver)
            if p and (linked is None or p in linked):
                links.append(f'<a href="{e(rel_root + "/" + p + suffix)}">{label}</a>')
        any_r = next(iter(v.values()))
        kbf = next((r["kb"]["formulas"] for r in v.values() if r.get("kb")), None)
        pax = any_r.get("problem_axioms")
        h.append(f'<tr class="prob"><td class="l">{_link(CATEGORIES, "cat", src, src)}</td><td class="l">{e(name)}</td>'
                 f'<td>{" ".join(links) or "-"}</td><td>{e(any_r.get("answer") or "yes")}</td>'
                 f'<td>{kbf if kbf is not None else "-"}</td><td>{pax if pax is not None else "-"}</td>' +
                 "".join(_cell(v.get(b), _expects_yes(v)) for b in provers) + "</tr>")
    h.append("</table>")
    h += [f'<div id="systems"></div>'] + _descriptions("Systems", SYSTEMS, "sys", provers,
                                                        lambda b: PROVER_NAMES.get(b, b))
    h += [f'<div id="categories"></div>'] + _descriptions("Test categories", CATEGORIES, "cat",
                                                           sorted({s for s, _ in by}, key=source_key))
    h += ['<p class="small">Made by <code>tq_batch.py</code> '
          '(<a href="https://github.com/apease/tq-batch">github.com/apease/tq-batch</a>). '
          "Layout after CASC's division summaries (tptp.org/CASC).</p>", "</body></html>"]
    path = os.path.join(run_dir, "leaderboard.html")
    open(path, "w").write("\n".join(h) + "\n")
    return path


def _dur(secs):
    s_ = int(secs or 0)
    return f"{s_ // 3600}h{s_ % 3600 // 60:02d}m" if s_ >= 3600 else f"{s_ // 60}m{s_ % 60:02d}s"


def methods_page(run_dir, meta, provers, info):
    """Write RUN/methods.html: how the run picked its TQs, set each prover's time limit,
    spent its budget and checked results."""
    e = html.escape
    info = info or {}
    timeout, max_to = info.get("timeout"), info.get("max_timeout")
    to_text = (f"{timeout:g} s" if timeout else "60 s by default")
    max_text = (f"{max_to:g} s" if max_to else "300 s by default")
    weights = info.get("weights", {})
    same = len(set(weights.values())) <= 1
    budget, main_b, comp = info.get("budget"), info.get("main_budget"), info.get("compare_secs")
    h = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
         f"<title>How tq-batch run {e(meta['stamp'])} was conducted</title>",
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f"<style>{CASC_CSS} p,li{{max-width:52em}}</style></head><body>",
         f"<h1>How tq-batch run {e(meta['stamp'])} was conducted</h1>",
         '<p><a href="index.html">Back to the results</a></p>',
         "<h2>What is tested</h2>",
         "<p>A test question (TQ) is a SUO-KIF file of assertions and one query, with the expected "
         "answer (yes unless it says <code>(answer no)</code>), optionally the knowledge-base files it "
         "needs (<code>(file F)</code>) and a time limit (<code>(time N)</code>).  For each TQ, "
         "Sigma-rs loads the knowledge base, adds the TQ's assertions, and translates the problem to "
         "TPTP; every prover is given that problem.  The test categories, and the TQs each holds, are "
         'listed on the <a href="index.html#categories-run">results page</a>.</p>',
         '<h2 id="selection">How TQs were selected from the categories</h2>',
         *(["<p>This run was given a fixed list of TQs (<code>--tq-list</code>), and ran them in "
            "its order, as far as the budget allowed; nightly runs draw them as follows.</p>"]
           if info.get("tq_list") else []),
         "<ol><li>A category is drawn at random" +
         (", each with the same chance, however many TQs it holds" if same else
          ", with these weights: " + ", ".join(f"{e(k)} {v:g}" for k, v in sorted(weights.items()))) +
         ".  The three versions of the SInE stress test (sine-merge, sine-milo, sine-all) count as "
         "one category, <i>sine</i>.</li>"
         "<li>The category's next TQ is taken from a shuffled list of all its TQs, so no TQ repeats "
         "until the category has run out.</li>"
         "<li>When a version of a SInE stress-test TQ is drawn, its other two versions run right "
         "after it, so the three versions of a TQ are compared on the same run.</li>"
         "<li>A TQ whose text is the same as one already run (the same file in two categories) is "
         "run once.</li>"
         "<li>Before a TQ starts, tq-batch checks that its time limit, plus 30 s, plus the time "
         "archiving a TQ's TPTP has been taking, fits in what is left of the budget.  If not, it "
         "draws another; it stops when 200 draws in a row do not fit, or under 31 s is left.</li></ol>" +
         (f"<p>The random seed was {info['seed']}; <code>tq_batch.py --seed {info['seed']}</code> "
          "draws the same TQs from the same categories.</p>" if info.get("seed") is not None else ""),
         '<h2 id="timeouts">How the time limit was chosen for each TQ and prover</h2>',
         f"<p>A TQ that gives <code>(time N)</code> gets N seconds, capped at {e(max_text)}; any other "
         f"TQ gets {e(to_text)}.  Every prover gets the same limit for a TQ, and all of them run on "
         "it at the same time, on the same machine.  Each is passed the limit as its own time-limit "
         "option: <code>sumo test --timeout</code> for embedded and standalone Vampire, E, SUPr and "
         "THA-Vampire; <code>--time_out_real</code> for iProver; <code>-t</code> for Leo-III; and "
         "cvc5's CASC schedule is scaled to fit the limit.  Times are wall-clock seconds, from "
         "starting the prover to its answer.  A prover still running 30 s after its limit is killed "
         "and reported as <i>Hang</i>.</p>",
         '<h2 id="budget">How the time budget was spent</h2>',
         ("<p>The run's budget was " + e(_dur(budget)) + "." if budget else "<p>") +
         (f"  The first {e(_dur(main_b))} tested TQs as above, with Sigma-rs's SInE choosing each "
          f"problem's axioms; the remaining {e(_dur(comp))} re-ran those TQs, in the same order, with "
          "the whole knowledge base, so that provers that can select axioms did it themselves (see "
          '<a href="index.html#selection">the comparison</a>).  Since those problems are larger, the '
          "re-run covers the first part of the run's TQs.</p>" if comp else
          "  It was all spent testing TQs as above.</p>"),
         "<h2>Axiom selection</h2>",
         "<p>Sigma-rs's SInE picks the axioms relevant to each TQ's query, and every prover gets the "
         "same selection, so differences between provers come from the provers.  The <b>SInE</b> link "
         "of each TQ on the results page is that problem; the <b>KB</b> link is the whole knowledge "
         "base.</p>",
         "<p>The provers that read THF (cvc5, Leo-III, THA-Vampire, and Sigma-rs's Vampires when "
         "they are given THF) get Sigma-rs's modal (possible-worlds) THF translation when the "
         "problem has a modal operator such as <code>holdsDuring</code>.  In plain THF a formula "
         "argument is a bare truth value, so a formula that holds at one time would hold at every "
         "time.</p>",
         "<h2>How results are checked</h2>",
         "<ul><li><b>Thm</b>: proved, with a proof that uses the negated conjecture.</li>"
         "<li><b>Thm*</b>: proved without a proof that could be checked (SUPr prints none; "
         "Leo-III's proofs closed by E cite every clause handed to E).  Every other prover's proof, "
         "THA-Vampire's included, is checked.</li>"
         "<li><b>CONTRA</b>: a proof that does not use the conjecture: the axioms contradict each "
         "other.  It is reported separately, with the cited axioms.</li>"
         "<li><b>Wrong</b>: a proof of a TQ whose expected answer is no.</li></ul>",
         "<h2>Changes since the previous run</h2>",
         "<p>The results page compares this run with the newest earlier run that shares a TQ with it "
         "(a short test run that shares none is passed over), on the TQs both ran, and "
         "lists each TQ where a prover's agreement with the expected answer changed.</p>"]
    if meta.get("machine"):
        h += ["<h2>Machine</h2>", "<table>"] + [
            f'<tr><td class="l">{e(k)}</td><td class="l">{e(v)}</td></tr>'
            for k, v in machine_rows(meta["machine"])] + ["</table>"]
    h += ['<p class="small">Made by <code>tq_batch.py</code> '
          '(<a href="https://github.com/apease/tq-batch">github.com/apease/tq-batch</a>).</p>',
          "</body></html>"]
    path = os.path.join(run_dir, "methods.html")
    open(path, "w").write("\n".join(h) + "\n")
    return path


# ------------------------------------------------------------------ retention

def prune_tptp(runs_dir, keep):
    """Delete the tptp/ archive of every run but the newest `keep` that have one.
    Returns the run directories pruned."""
    have = sorted(d for d in os.listdir(runs_dir)
                  if re.fullmatch(r"\d{8}-\d{6}", d) and os.path.isdir(os.path.join(runs_dir, d, "tptp")))
    old = have[:-keep] if keep > 0 else []
    for d in old:
        shutil.rmtree(os.path.join(runs_dir, d, "tptp"), ignore_errors=True)
    return old


# ------------------------------------------------------------------ publish

def _size(path):
    return os.path.getsize(path) if os.path.isfile(path) else sum(
        os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(path) for f in fs)


def _git(*args, cwd=None, check=True):
    return subprocess.run(["git", *args], cwd=cwd, check=check, capture_output=True, text=True)


def _owner_repo(url):
    m = re.search(r"github\.com[:/]([^/]+)/([^/.]+?)(?:\.git)?$", url.strip())
    return (m.group(1), m.group(2)) if m else (None, None)


def disk_usage(owner, repo):
    """(KB the repository uses, KB all the owner's repositories use), as GitHub
    reports them, or None when gh cannot tell."""
    try:
        run = lambda *a: subprocess.run(["gh", *a], capture_output=True, text=True, check=True).stdout
        mine = json.loads(run("repo", "view", f"{owner}/{repo}", "--json", "diskUsage"))["diskUsage"]
        every = json.loads(run("repo", "list", owner, "--limit", "1000", "--json", "diskUsage",
                               "--jq", "map(.diskUsage)"))
        return mine, sum(every)
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError):
        return None


def copy_gzipped(tptp_root, by, cap, dest):
    """Gzip the archive files to publish into dest, within cap bytes compressed:
    every TQ's SInE problem first (what the provers were given), then whole-KB
    problems with the axiom files they include, while they fit.  Returns
    ({rel path of the uncompressed file}, bytes written, note)."""
    chosen, used, dropped = set(), 0, {"1": 0, "2": 0}

    def put(rel):
        out = os.path.join(dest, rel + ".gz")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(os.path.join(tptp_root, rel), "rb") as src, open(out, "wb") as raw, \
                gzip.GzipFile(fileobj=raw, mode="wb", compresslevel=9, mtime=0) as gz:
            shutil.copyfileobj(src, gz)
        return os.path.getsize(out)

    probs = [tptp_files(tptp_root, s, tq) for s, tq in sorted(by)]
    for ver in ("2", "1"):
        for files in probs:
            rel = files.get(ver)
            if not rel:
                continue
            need = [rel]
            if ver == "1":
                body = open(os.path.join(tptp_root, rel), errors="replace").read()
                need += [f"Axioms/{a}" for a in re.findall(r"include\('Axioms/([^']+)'\)", body)]
            new = [p for p in need if p not in chosen]
            extra = sum(put(p) for p in new)
            if used + extra > cap:
                for p in new:
                    os.remove(os.path.join(dest, p + ".gz"))
                dropped[ver] += 1
                continue
            chosen.update(new)
            used += extra
    note = ""
    if dropped["2"] or dropped["1"]:
        note = (f"To stay within the {cap // 2**20} MB publishing cap, {dropped['2']} SInE problems and "
                f"{dropped['1']} whole-KB problems are not published.")
    return chosen, used, note


PUBLISH_MODES = ("auto", "partial", "full")
PUBLISHED = re.compile(r"(?:Update r|R)esults of tq-batch run (\d{8}-\d{6})")


def _published(origin, site, log):
    """Fetch the live gh-pages commit and its trees (no file contents) into site's
    repository; return the run it shows, '' for another kind of commit, or None
    when there is no gh-pages branch or it cannot be fetched."""
    _git("remote", "add", "origin", origin, cwd=site)
    got = _git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", "gh-pages", cwd=site, check=False)
    if got.returncode != 0:
        if "couldn't find remote ref" not in got.stderr:
            log(f"could not read the published site: {got.stderr.strip()[-200:]}")
        return None
    m = PUBLISHED.match(_git("log", "-1", "--format=%s", "FETCH_HEAD", cwd=site).stdout.strip())
    return m.group(1) if m else ""


def publish(run_dir, rows, provers, meta, repo_dir, cap=SITE_CAP, repo_cap=REPO_CAP, log=print,
            dry_run=False, mode="auto"):
    """Put RUN's leaderboard, graphs and TPTP problems on repo_dir's GitHub
    repository's gh-pages branch.  A full publish is one commit that replaces
    the branch, so old runs' problems do not pile up in the repository.  A
    partial one is a commit on top of the live site, so only the files that
    changed are uploaded (the gzipped problems are byte-identical when the run
    is).  mode 'auto' is partial when the live site shows the same run, full
    otherwise.  Refuses when the site would exceed cap bytes, or when the
    repository's size on GitHub plus what is uploaded would exceed repo_cap
    bytes.  Returns (ok, message)."""
    origin = _git("remote", "get-url", "origin", cwd=repo_dir).stdout.strip()
    owner, repo = _owner_repo(origin)
    if not owner:
        return False, f"origin {origin} is not a GitHub repository"
    tptp_root = os.path.join(run_dir, "tptp")
    by = _by_tq(rows)
    site = tempfile.mkdtemp(prefix="tqb-site-")
    try:
        graph_files = graphs(site, rows, provers)
        budget = cap - 4 * 2**20 - sum(_size(os.path.join(site, f)) for f, _ in graph_files)
        chosen, used, note = (copy_gzipped(tptp_root, by, budget, os.path.join(site, "tptp"))
                              if os.path.isdir(tptp_root)
                              else (set(), 0, "This run has no TPTP archive, so no problems are linked."))
        if os.path.exists(os.path.join(tptp_root, "README.md")):
            shutil.copy(os.path.join(tptp_root, "README.md"), os.path.join(site, "tptp", "README.md"))
        for f in ("comparison.md", "previous.md", "run.json"):
            if os.path.exists(os.path.join(run_dir, f)):
                shutil.copy(os.path.join(run_dir, f), os.path.join(site, f))
        page = leaderboard(site, rows, provers, meta, tptp_root, chosen, graph_files,
                           href_root="tptp", suffix=".gz")
        if note:
            text = open(page).read().replace("<h2>Every TQ</h2>", f"<h2>Every TQ</h2><p>{html.escape(note)}</p>")
            open(page, "w").write(text)
        os.rename(page, os.path.join(site, "index.html"))
        open(os.path.join(site, ".nojekyll"), "w").close()
        total = _size(site)
        big = [f for dp, _, fs in os.walk(site) for f in fs if os.path.getsize(os.path.join(dp, f)) > 50 * 2**20]
        if total > cap or big:
            return False, f"site is {total / 2**20:.0f} MB (cap {cap / 2**20:.0f} MB); files over 50 MB: {big}"
        _git("init", "-q", "-b", "gh-pages", cwd=site)
        for k in ("user.name", "user.email"):
            v = _git("config", k, cwd=repo_dir, check=False).stdout.strip()
            if v:
                _git("config", k, v, cwd=site)
        live = _published(origin, site, log)
        partial = live is not None and (mode == "partial" or (mode == "auto" and live == meta["stamp"]))
        if mode == "partial" and live is None:
            log("no published site to update: publishing in full")
        if partial:
            _git("reset", "-q", "--soft", "FETCH_HEAD", cwd=site)
        _git("add", "-A", cwd=site)
        if partial:
            changed = _git("diff", "--cached", "--no-renames", "--name-status", "FETCH_HEAD",
                           cwd=site).stdout.split("\n")
            changed = [l.split("\t", 1) for l in changed if l]
            if not changed:
                return True, f"the published site already shows run {meta['stamp']} as it is now"
            upload = sum(_size(os.path.join(site, f)) for st, f in changed if st != "D")
            what = (f"partial: {len(changed)} files changed ("
                    + ", ".join(f for _, f in changed[:5]) + (", ..." if len(changed) > 5 else "") + ")")
        else:
            upload, what = total, "full: replaces the published site"
        usage = disk_usage(owner, repo)
        if usage is None:
            return False, "could not read the repository's size from GitHub (gh repo view)"
        if usage[0] * 1024 + upload > repo_cap:
            return False, (f"{owner}/{repo} uses {usage[0] / 1024:.0f} MB on GitHub; adding "
                           f"{upload / 2**20:.0f} MB would pass the {repo_cap / 2**20:.0f} MB cap")
        log(f"site: {total / 2**20:.1f} MB ({len(chosen)} TPTP files, {used / 2**20:.1f} MB); {what}, "
            f"{upload / 2**20:.1f} MB to upload; {owner}/{repo} uses {usage[0] / 1024:.1f} MB, all of "
            f"{owner}'s repositories {usage[1] / 1024:.0f} MB")
        if dry_run:
            dst = os.path.join(run_dir, "site")
            shutil.rmtree(dst, ignore_errors=True)
            shutil.copytree(site, dst, ignore=shutil.ignore_patterns(".git"))
            return True, f"dry run: site written to {dst}"
        verb = "Update results" if partial else "Results"
        _git("commit", "-q", "-m", f"{verb} of tq-batch run {meta['stamp']}", cwd=site)
        for attempt in range(1, PUSH_TRIES + 1):
            pushed = subprocess.run(["git", *PUSH_OPTS, "push", "-q", *([] if partial else ["--force"]),
                                     origin, "gh-pages:gh-pages"],
                                    cwd=site, capture_output=True, text=True)
            if pushed.returncode == 0:
                break
            log(f"push {attempt} of {PUSH_TRIES} failed: {pushed.stderr.strip()[-300:]}")
        else:
            return False, f"git push failed {PUSH_TRIES} times; the published site is unchanged"
        url = f"https://{owner}.github.io/{repo}/"
        pages = subprocess.run(["gh", "api", f"repos/{owner}/{repo}/pages"], capture_output=True, text=True)
        if pages.returncode != 0:
            subprocess.run(["gh", "api", "-X", "POST", f"repos/{owner}/{repo}/pages",
                            "-f", "source[branch]=gh-pages", "-f", "source[path]=/"],
                           capture_output=True, text=True)
        return True, f"published run {meta['stamp']} to {url} ({'partial' if partial else 'full'})"
    except subprocess.CalledProcessError as ex:
        return False, f"git {' '.join(ex.cmd[1:3])} failed: {ex.stderr.strip()[-400:]}"
    finally:
        shutil.rmtree(site, ignore_errors=True)


# Filled in by tq_batch.py so the names match its report.
PROVER_NAMES, SHORT = {}, {}
