#!/bin/bash
# Tests the open candidates one after the other. First all of them with Lean 4.15, which they know best; then
# `run_all.sh NAME` for the best one: Lean 4.36, and Lean 4.36 with the successors of vanished lemmas in the feedback.
# By default only the two tasks about one step, four attempts each; TASKS="converges arrives" ATTEMPTS=1 for others.
# All ways start from the same first answers. Answers already given are kept, so it can be stopped and started again.
cd "$(dirname "$0")" || exit 1
declare -A model=( [oprover-8b]=hf.co/mradermacher/OProver-8B-GGUF:Q8_0 [goedel-code-8b]=codecraftersllc/goedel-code-prover:q8_0
  [kimina-8b]=hf.co/gabriellarson/Kimina-Prover-Distill-8B-GGUF:Q8_0 [goedel-v2-8b]=alessandrorumampuk/Goedel-Prover-V2:8b )
declare -A style=( [oprover-8b]=oprover [goedel-code-8b]=code [kimina-8b]=kimina )  # the wording each was trained with
declare -A system=( [kimina-8b]="You are an expert in mathematics and Lean 4." )
load() { for i in 1 2 3 4; do podman exec ollama ollama pull "${model[$1]}" >/dev/null 2>&1 && return; echo "download of $1 interrupted, try $i"; sleep 15; done; }
same_start() { mkdir -p "results/$2"; for f in results/"$1"/*.1.answer.md results/"$1"/*.1.info; do [ -f "$f" ] && cp -n "$f" "results/$2/"; done; }
try() { echo "=== $1"; TASK_STYLE=${style[$2]} SYSTEM=${system[$2]} python3 trial.py "$1" "python3 writers/ollama.py ${model[$2]}" ${ATTEMPTS:-4} 3 1 ${TASKS:-one_step_above one_step_shrinks}; }
if [ -n "$1" ]; then
  load "$1"; same_start "$1-lean415" "$1"; try "$1" "$1"; same_start "$1" "$1-hints"; HINTS=1 try "$1-hints" "$1"
else
  for m in oprover-8b goedel-code-8b kimina-8b goedel-v2-8b; do load $m; same_start $m $m-lean415; LEAN=4.15 try $m-lean415 $m; done
fi
python3 summary.py
