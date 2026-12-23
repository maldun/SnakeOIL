#!/bin/bash
# Loads the open candidates one after the other and gives each one attempt per task, with up to three rounds.
cd "$(dirname "$0")" || exit 1
one() { # name model style
  echo "=== $1 ($2)"; for i in 1 2 3; do podman exec ollama ollama pull "$2" >/dev/null 2>&1 && break; echo "download interrupted, try $i"; sleep 10; done
  TASK_STYLE=$3 python3 trial.py "$1" "python3 writers/ollama.py $2" 1 3 1; }
one goedel-v2-8b alessandrorumampuk/Goedel-Prover-V2:8b ""
one oprover-8b hf.co/mradermacher/OProver-8B-GGUF:Q8_0 oprover
one goedel-code-8b codecraftersllc/goedel-code-prover:q8_0 ""
one kimina-8b hf.co/gabriellarson/Kimina-Prover-Distill-8B-GGUF:Q8_0 ""
one deepseek-v2-7b yothgewalt/DeepSeek-Prover-V2-7B-GGUF:Q4_K_M ""
