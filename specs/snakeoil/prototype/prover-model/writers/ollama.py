"""A writer of proofs: task on stdin, answer on stdout. `ollama.py MODEL SEED`

Some uploads have no chat format (their template is only `{{ .Prompt }}`). Those here are based on Qwen, so its format
is written by hand and sent raw; all others use the format they bring along."""
import json, sys, urllib.request
def call(path, body):
    r = urllib.request.Request("http://localhost:11434/api/" + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=1500))
model, seed, task = sys.argv[1], int(sys.argv[2]), sys.stdin.read().strip()
options = {"seed": seed, "temperature": 0.7, "top_p": 0.95, "num_ctx": 20000, "num_predict": 10000}
bare = call("show", {"model": model}).get("template", "").strip() in ("", "{{ .Prompt }}")
if bare:
    a = call("generate", {"model": model, "stream": False, "raw": True, "prompt": f"<|im_start|>user\n{task}<|im_end|>\n<|im_start|>assistant\n", "options": {**options, "stop": ["<|im_end|>", "<|endoftext|>"]}})
    print(a["response"])
else:
    a = call("chat", {"model": model, "stream": False, "messages": [{"role": "user", "content": task}], "options": options})
    print((a["message"].get("thinking") or "") + "\n" + a["message"]["content"])
print(f"{a.get('eval_count')} tokens at {a['eval_count'] / a['eval_duration'] * 1e9:.0f}/s, ended by {a.get('done_reason')}, {'own' if bare else 'its'} format", file=sys.stderr)
