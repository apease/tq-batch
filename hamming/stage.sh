#!/bin/bash
# Run on the laptop: copy to hamming what hamming/install.sh cannot download.
#
#   hamming/stage.sh USER@HOST        (your login on hamming's submit node;
#                                     or set TQB_HAMMING=USER@HOST)
#
# Copies cvc5's CASC package, Leo-III's jar, E (a static-enough binary, so
# hamming runs the same version as the laptop), the THA test corpus, and
# config.xml with this machine's home directory replaced by hamming's.
# Run hamming/install.sh fetch on hamming first, so these land in /data.

set -euo pipefail

DEST="${1:-${TQB_HAMMING:-}}"
[ -n "$DEST" ] || { echo "usage: hamming/stage.sh USER@HOST (or set TQB_HAMMING)" >&2; exit 2; }
RHOME="$(ssh "$DEST" 'echo $HOME')"
[ -n "$RHOME" ] || { echo "stage.sh: cannot read the home directory on $DEST" >&2; exit 1; }

put() {     # put LOCAL REMOTE-DIR (REMOTE-DIR relative to the remote home)
    if [ -e "$1" ]; then
        ssh "$DEST" "mkdir -p \"\$HOME/$2\""
        rsync -az --info=stats0 "$1" "$DEST:$2/"
        echo "copied $1 -> $DEST:~/$2/"
    else
        echo "not found here, skipped: $1"
    fi
}

cvc5="$(ls -d "$HOME"/Programs/CVC5/cvc5---* 2>/dev/null | sort | tail -1 || true)"
[ -n "$cvc5" ] && put "$cvc5" Programs/CVC5
leo3="$(ls "$HOME"/Programs/LEO-III-STC/leo3*.jar 2>/dev/null | sort -V | tail -1 || true)"
[ -n "$leo3" ] && put "$leo3" Programs/LEO-III-STC
put "$HOME/Programs/E/PROVER/eprover" Programs/E/PROVER
put "$HOME/workspace/vamp-thf-test/tq" workspace/vamp-thf-test

config="$HOME/.sigmakee/KBs/config.xml"
if [ -f "$config" ]; then
    tmp="$(mktemp)"
    sed -e "s|$HOME|$RHOME|g" \
        -e "s|name=\"eproverExec\" value=\"[^\"]*\"|name=\"eproverExec\" value=\"$RHOME/Programs/E/PROVER/eprover\"|" \
        -e "s|name=\"vampireExec\" value=\"[^\"]*\"|name=\"vampireExec\" value=\"$RHOME/.sigmakee/bin/vampire\"|" \
        "$config" > "$tmp"
    ssh "$DEST" 'mkdir -p "$HOME/.sigmakee/KBs"'
    rsync -a "$tmp" "$DEST:.sigmakee/KBs/config.xml"
    rm -f "$tmp"
    echo "copied config.xml ($HOME -> $RHOME) -> $DEST:~/.sigmakee/KBs/"
fi
echo "now run on hamming: ~/workspace/tq-batch/hamming/install.sh check"
