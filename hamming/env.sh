# Source this on hamming to run tq-batch: `. ~/workspace/tq-batch/hamming/env.sh`.
# Settings come from ~/.tq-batch.conf, which hamming/install.sh writes.

[ -f "$HOME/.tq-batch.conf" ] && . "$HOME/.tq-batch.conf"
: "${TQB_DATA:=/data/$USER}"
: "${TQB_ENV:=$TQB_DATA/tq-batch-env}"
: "${CONDA_MODULE:=lang/miniconda3/4.10.3}"
export RUSTUP_HOME="${RUSTUP_HOME:-$TQB_DATA/rustup}"
export CARGO_HOME="${CARGO_HOME:-$TQB_DATA/cargo}"
export OPAMROOT="${OPAMROOT:-$TQB_DATA/opam}"

if ! command -v conda >/dev/null 2>&1; then
    [ -f /etc/profile ] && . /etc/profile
    module load "$CONDA_MODULE" >/dev/null 2>&1
fi
# hamming's conda is old: `source activate` works where `conda activate` may not.
. "$(conda info --base)/bin/activate" "$TQB_ENV"

export PATH="$HOME/.sigmakee/bin:$CARGO_HOME/bin:$PATH"
# Provers built with the environment's compilers need its libstdc++ and
# libgmp, and iProver needs opam's libz3.
export LD_LIBRARY_PATH="$TQB_ENV/lib:$OPAMROOT/tq-batch/lib/stublibs${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

# Knowledge-base caches (LMDB) and the provers' scratch copies belong on a
# local disk, not on network storage: /local when the node has it.
if [ -z "${TQB_CACHE:-}" ]; then
    if mkdir -p "/local/$USER/tq-batch-cache" 2>/dev/null; then
        TQB_CACHE="/local/$USER/tq-batch-cache"
    else
        TQB_CACHE="$TQB_DATA/tq-batch-cache"
    fi
fi
export TQB_CACHE
mkdir -p "$TQB_CACHE"
if [ -z "${TMPDIR:-}" ] || [ "$TMPDIR" = /tmp ]; then
    if mkdir -p "/local/$USER/tmp" 2>/dev/null; then
        export TMPDIR="/local/$USER/tmp"
    fi
fi
