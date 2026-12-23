#!/bin/bash
# After the screening: the same first answers once more, now with the mapping in the feedback. `with_hints.sh [PID to wait for]`
cd "$(dirname "$0")" || exit 1
[ -n "$1" ] && tail --pid="$1" -f /dev/null
one() { a=results/$1 b=results/$1-hints; echo "=== $1 with hints"; mkdir -p "$b"
  for f in "$a"/*.1.1.answer.md "$a"/*.1.1.info; do [ -f "$f" ] && cp -n "$f" "$b"/; done
  HINTS=1 TASK_STYLE=$3 python3 trial.py "$1-hints" "python3 writers/ollama.py $2" 1 3 1; }
one goedel-v2-8b alessandrorumampuk/Goedel-Prover-V2:8b ""
one oprover-8b hf.co/mradermacher/OProver-8B-GGUF:Q8_0 oprover
one goedel-code-8b codecraftersllc/goedel-code-prover:q8_0 ""
one kimina-8b hf.co/gabriellarson/Kimina-Prover-Distill-8B-GGUF:Q8_0 ""
one deepseek-v2-7b yothgewalt/DeepSeek-Prover-V2-7B-GGUF:Q4_K_M ""
python3 summary.py
