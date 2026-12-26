#!/bin/bash
# A night's tq-batch run on the fsg node.  Submit once from the submit node:
#
#   sbatch --begin=22:00 ~/workspace/tq-batch/hamming/tq-batch.sbatch
#
# Each run queues the next weeknight's (22:00 Monday-Friday) before it starts
# testing, so the chain survives a failed run.  Stop it with
# `scancel --name=tq-batch`.  Settings (pass with sbatch --export=ALL,NAME=...):
#   TQB_BUDGET    time budget              (default 9h; keep it under --time)
#   TQB_ARGS      more tq_batch.py options (e.g. "--timeout 120")
#   TQB_PUBLISH   1: publish the run to github.io (needs `gh auth login` once)
#   TQB_ONCE      1: do not queue the next night's run
#
#SBATCH --job-name=tq-batch
#SBATCH --partition=fsg
#SBATCH --nodes=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=96G
#SBATCH --time=10:00:00
#SBATCH --output=/data/%u/tq-batch-logs/tq-batch-%j.out

set -o pipefail
SCRIPT="$HOME/workspace/tq-batch/hamming/tq-batch.sbatch"
mkdir -p "/data/$USER/tq-batch-logs"

next_weeknight() {
    local d=1
    while :; do
        case "$(date -d "+$d day" +%u)" in 6|7) d=$((d + 1)) ;; *) break ;; esac
    done
    date -d "+$d day 22:00" +%Y-%m-%dT%H:%M
}

if [ "${TQB_ONCE:-0}" != 1 ] && \
        [ -z "$(squeue --me --name=tq-batch --states=PENDING --noheader 2>/dev/null)" ]; then
    sbatch --begin="$(next_weeknight)" --export=ALL "$SCRIPT" \
        && echo "queued the next run for $(next_weeknight)"
fi

. "$HOME/workspace/tq-batch/hamming/env.sh"
cd "$HOME/workspace/tq-batch" || exit 1
git pull -q --ff-only || echo "git pull failed; running the checked-out tq-batch"

args=(--budget "${TQB_BUDGET:-9h}")
[ "${TQB_PUBLISH:-0}" = 1 ] && args+=(--publish)
# shellcheck disable=SC2086
python3 tq_batch.py "${args[@]}" ${TQB_ARGS:-}
