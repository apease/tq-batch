#!/bin/bash
# Install tq-batch and its provers on the hamming cluster, for the fsg partition.
#
#   hamming/install.sh            fetch, then build (run it on fsg, see below)
#   hamming/install.sh fetch      needs internet: conda environment, Rust, OCaml,
#                                 the sources of every prover and test project
#   hamming/install.sh build      offline: build sumo, Vampire, THA-Vampire,
#                                 iProver (and E if hamming/stage.sh did not copy it)
#   hamming/install.sh check      run one TQ on every prover and say what is missing
#
# Run it on the fsg node, not the submit node, since the builds use many cores:
#
#   srun --partition=fsg --cpus-per-task=64 --mem=64G --time=6:00:00 --pty bash
#   ~/workspace/tq-batch/hamming/install.sh
#
# If fsg cannot reach the internet, run `install.sh fetch` on the submit node
# first, then `install.sh build` on fsg.  Each step is skipped when its result
# is already there (FORCE=1 redoes them).  cvc5's CASC package, Leo-III's jar,
# E and the THA test corpus come from the laptop: run hamming/stage.sh there.
#
# Settings (environment variables, saved to ~/.tq-batch.conf on first run):
#   TQB_DATA      large, backed-up storage          (default /data/$USER)
#   TQB_ENV       the conda environment             (default $TQB_DATA/tq-batch-env)
#   CONDA_MODULE  hamming's miniconda module        (default lang/miniconda3/4.10.3;
#                 a newer one from `module avail lang/miniconda3` solves faster)
#   SUMO_BRANCH   branch of ontologyportal/sumo     (default master)
#   VAMPIRE_REF   commit of apease/vampire for standalone Vampire
#   JOBS          parallel build jobs               (default: the CPUs Slurm gave)

set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TQB="$(dirname "$HERE")"
CONF="$HOME/.tq-batch.conf"
[ -f "$CONF" ] && . "$CONF"
: "${TQB_DATA:=/data/$USER}"
: "${TQB_ENV:=$TQB_DATA/tq-batch-env}"
: "${CONDA_MODULE:=lang/miniconda3/4.10.3}"
: "${SUMO_BRANCH:=master}"
: "${VAMPIRE_REF:=17b2c85ad}"
: "${JOBS:=${SLURM_CPUS_PER_TASK:-$(nproc)}}"
: "${FORCE:=0}"
export RUSTUP_HOME="${RUSTUP_HOME:-$TQB_DATA/rustup}"
export CARGO_HOME="${CARGO_HOME:-$TQB_DATA/cargo}"
export OPAMROOT="${OPAMROOT:-$TQB_DATA/opam}"

WS="$HOME/workspace"
BIN="$HOME/.sigmakee/bin"
SRC="$TQB_DATA/src"

say() { printf '\n== %s\n' "$*"; }
die() { printf 'install.sh: %s\n' "$*" >&2; exit 1; }
need() { [ "$FORCE" = 1 ] || [ ! -e "$1" ]; }

save_conf() {
    [ -f "$CONF" ] && return
    cat > "$CONF" <<EOF
# tq-batch on hamming (written by hamming/install.sh; read by hamming/env.sh)
TQB_DATA=$TQB_DATA
TQB_ENV=$TQB_ENV
CONDA_MODULE=$CONDA_MODULE
RUSTUP_HOME=$RUSTUP_HOME
CARGO_HOME=$CARGO_HOME
OPAMROOT=$OPAMROOT
EOF
}

# ~/workspace, ~/Programs and ~/.sigmakee are where tq-batch looks for
# projects and provers.  Home directories are small, so these live in
# TQB_DATA, linked from home (unless they already exist).
layout() {
    say "directories in $TQB_DATA"
    mkdir -p "$TQB_DATA" "$SRC"
    for d in workspace Programs .sigmakee; do
        if [ ! -e "$HOME/$d" ]; then
            mkdir -p "$TQB_DATA/$d"
            ln -s "$TQB_DATA/$d" "$HOME/$d"
            echo "linked ~/$d -> $TQB_DATA/$d"
        fi
    done
    mkdir -p "$BIN" "$HOME/.sigmakee/KBs" "$TQB_DATA/tq-batch-logs"
    if [ "$TQB" != "$WS/tq-batch" ] && [ ! -e "$WS/tq-batch" ]; then
        ln -s "$TQB" "$WS/tq-batch"
        echo "linked ~/workspace/tq-batch -> $TQB"
    fi
}

load_conda() {
    if ! command -v conda >/dev/null 2>&1; then
        [ -f /etc/profile ] && set +u && . /etc/profile && set -u
        module load "$CONDA_MODULE" || die "cannot load $CONDA_MODULE (module avail lang/miniconda3)"
    fi
}

activate() {
    load_conda
    set +u
    . "$(conda info --base)/bin/activate" "$TQB_ENV"
    set -u
    export PATH="$BIN:$CARGO_HOME/bin:$PATH"
    export LD_LIBRARY_PATH="$TQB_ENV/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
}

conda_env() {
    load_conda
    if need "$TQB_ENV/bin/python"; then
        say "conda environment $TQB_ENV (the first solve can take a long time)"
        local tool=conda
        command -v mamba >/dev/null 2>&1 && tool=mamba
        "$tool" env create -p "$TQB_ENV" -f "$HERE/environment.yml" \
            || "$tool" env update -p "$TQB_ENV" -f "$HERE/environment.yml"
    fi
}

rust() {
    if need "$CARGO_HOME/bin/cargo"; then
        say "Rust (rustup, in $CARGO_HOME)"
        curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \
            | sh -s -- -y --no-modify-path --profile minimal
    fi
}

# clone URL DIR [REF]: clone, or fetch when DIR is already a clone; check out REF.
clone() {
    local url=$1 dir=$2 ref=${3:-}
    if [ -d "$dir/.git" ]; then
        git -C "$dir" fetch -q --tags origin || echo "  (could not fetch $url; keeping $dir as it is)"
    else
        say "clone $url"
        git clone -q "$url" "$dir"
    fi
    if [ -n "$ref" ]; then
        git -C "$dir" checkout -q "$ref"
        git -C "$dir" merge -q --ff-only "origin/$ref" 2>/dev/null || true
    fi
}

sources() {
    say "projects and prover sources"
    clone https://github.com/ontologyportal/sumo "$WS/sumo" "$SUMO_BRANCH"
    clone https://github.com/apease/temporal "$WS/temporal"
    clone https://github.com/apease/spatial "$WS/spatial"
    clone https://github.com/apease/winograd "$WS/winograd"
    clone https://github.com/ontologyportal/modal "$WS/modal"
    clone https://github.com/ontologyportal/sigma-rs "$SRC/sigma-rs" main
    clone https://github.com/ontologyportal/sigma-rs "$WS/sigma-rs-tha" feat/thf-arith
    clone https://github.com/apease/vampire "$SRC/vampire" "$VAMPIRE_REF"
    clone https://github.com/apease/vampire "$SRC/vampire-tha" thf-arith
    for v in vampire vampire-tha; do
        git -C "$SRC/$v" submodule update -q --init cadical viras
    done
    clone https://gitlab.com/korovin/iprover "$WS/iprover"
    [ -x "$HOME/Programs/E/PROVER/eprover" ] || clone https://github.com/eprover/eprover "$SRC/eprover"
    activate
    for d in "$SRC/sigma-rs" "$WS/sigma-rs-tha"; do
        (cd "$d" && cargo fetch -q)
    done
}

ocaml() {
    activate
    if need "$OPAMROOT/tq-batch"; then
        say "OCaml for iProver (opam, in $OPAMROOT)"
        [ -d "$OPAMROOT" ] || opam init -y -q --bare --disable-sandboxing --no-setup
        opam switch create -y tq-batch \
            --packages=ocaml-variants.4.14.1+options,ocaml-option-flambda
    fi
    eval "$(opam env --switch=tq-batch --set-switch)"
    opam install -y -q ocamlfind ocamlgraph zarith yojson z3
}

fetch() {
    save_conf
    layout
    conda_env
    rust
    sources
    ocaml
}

build_sumo() {
    local dir=$1 out=$2
    if need "$out"; then
        say "sumo from $dir"
        (cd "$dir" && OPENSSL_DIR="$CONDA_PREFIX" CMAKE_BUILD_PARALLEL_LEVEL="$JOBS" \
            cargo build -q --release --offline --bin sumo -j "$JOBS")
        [ "$dir/target/release/sumo" = "$out" ] || install -m 755 "$dir/target/release/sumo" "$out"
    fi
}

build_vampire() {
    local dir=$1 out=$2
    if need "$out"; then
        say "Vampire from $dir"
        cmake -S "$dir" -B "$dir/build" -DCMAKE_BUILD_TYPE=Release >/dev/null
        cmake --build "$dir/build" -j "$JOBS" --target vampire
        install -m 755 "$dir/build/vampire" "$out"
    fi
}

build() {
    layout
    activate
    build_sumo "$SRC/sigma-rs" "$BIN/sumo"
    build_sumo "$WS/sigma-rs-tha" "$WS/sigma-rs-tha/target/release/sumo"
    build_vampire "$SRC/vampire" "$BIN/vampire"
    build_vampire "$SRC/vampire-tha" "$BIN/vampire-tha"
    if need "$WS/iprover/iproveropt"; then
        say "iProver"
        eval "$(opam env --switch=tq-batch --set-switch)"
        (cd "$WS/iprover" && ./configure && make -j "$JOBS")
    fi
    if [ ! -x "$HOME/Programs/E/PROVER/eprover" ] && [ -d "$SRC/eprover" ]; then
        say "E (hamming/stage.sh did not copy one)"
        (cd "$SRC/eprover" && ./configure && make -j "$JOBS")
        mkdir -p "$HOME/Programs/E/PROVER"
        install -m 755 "$SRC/eprover/PROVER/eprover" "$HOME/Programs/E/PROVER/eprover"
    fi
    check_staged
}

check_staged() {
    local missing=()
    [ -f "$HOME/.sigmakee/KBs/config.xml" ] || missing+=("~/.sigmakee/KBs/config.xml")
    compgen -G "$HOME/Programs/CVC5/cvc5---*/do_THM_NAR" >/dev/null || missing+=("cvc5's CASC package")
    compgen -G "$HOME/Programs/LEO-III-STC/leo3*.jar" >/dev/null || missing+=("Leo-III's jar")
    [ -d "$WS/vamp-thf-test/tq" ] || missing+=("the THA test corpus (~/workspace/vamp-thf-test/tq)")
    if [ ${#missing[@]} -gt 0 ]; then
        say "still to copy from the laptop with hamming/stage.sh:"
        printf '  %s\n' "${missing[@]}"
    fi
}

check() {
    set +u
    . "$HERE/env.sh"
    set -u
    check_staged
    say "provers and sources"
    local tq="$WS/sumo/tests/PartWhole/BIO012+1.kif.tq"
    [ -f "$tq" ] || tq="$(find "$WS/winograd/tests" -name '*.kif.tq' | head -1)"
    local out="$TQB_DATA/tq-batch-check"
    printf 'check\t%s\n' "$tq" > "$out.list"
    python3 "$TQB/tq_batch.py" --budget 15m --tq-list "$out.list" --timeout 30 \
        --out "$out" --no-archive --no-halt 2>&1 | grep -v '^\s*$'
    echo "check run in $out"
}

case "${1:-all}" in
    fetch) fetch ;;
    build) build ;;
    check) check ;;
    all) fetch; build; check ;;
    *) die "usage: install.sh [fetch|build|check|all]" ;;
esac
