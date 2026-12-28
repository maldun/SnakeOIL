"""A writer of proofs: task on stdin, answer on stdout. `ollama.py MODEL SEED`

Some uploads have no chat format (their template is only `{{ .Prompt }}`). Those here are based on Qwen, so its format
is written by hand and sent raw; all others use the format they bring along."""
import json, os, sys, urllib.error, urllib.request
INVENTED = ("You are a friendly assistant.",)
def circles(text):
    """The end of the text is one short passage at least twelve times in a row."""
    end = text[-6000:]
    if len(text) > 3000 and not text[-1500:].strip(): return True  # nothing but blanks
    return any(len(end) >= 12 * n and end.endswith(end[-n:] * 12) and end[-n:].strip() for n in range(20, 480))
def call(path, body):
    """Streams the answer. A model that goes round in circles is stopped: that is its answer, not a fault of the server."""
    r = urllib.request.Request("http://localhost:11434/api/" + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    text, last, count = "", {}, 0
    with urllib.request.urlopen(r, timeout=600) as answer:
        for line in answer:
            last = json.loads(line); count += 1
            if "repeat limit" in last.get("error", ""): return text, {"eval_count": count, "done_reason": "circles"}
            if "error" in last: raise RuntimeError(last["error"])
            m = last.get("message", {}); text += last.get("response", "") + (m.get("thinking") or "") + m.get("content", "")
            if count % 200 == 0 and circles(text): return text, {"eval_count": count, "done_reason": "circles"}
    return text, last
model, seed, task = sys.argv[1], int(sys.argv[2]), sys.stdin.read().strip()
options = {"seed": seed, "temperature": 0.7, "top_p": 0.95, "num_ctx": 30000, "num_predict": 24000}
shown = call("show", {"model": model})[1]
# no format, or a system message the uploader invented: write the format by hand. A system message of the makers stays.
bare = shown.get("template", "").strip() in ("", "{{ .Prompt }}") or shown.get("system") in INVENTED
def ask():
    if bare: return call("generate", {"model": model, "raw": True, "prompt": f"<|im_start|>user\n{task}<|im_end|>\n<|im_start|>assistant\n", "options": {**options, "stop": ["<|im_end|>", "<|endoftext|>"]}})
    return call("chat", {"model": model, "messages": [*([{"role": "system", "content": os.environ["SYSTEM"]}] if os.environ.get("SYSTEM") else []), {"role": "user", "content": task}], "options": options})
note = ""
for _ in range(4):  # a break of the server is not the fault of the model: again with another seed
    try: text, a = ask(); break
    except (RuntimeError, urllib.error.HTTPError) as e:
        note += f", again after: {str(e)[:80]}"; options["seed"] += 1000
else: sys.exit(note)
print(text)
print(f"{a.get('eval_count')} tokens, ended by {a.get('done_reason')}, {'own' if bare else 'its'} format{note}", file=sys.stderr)
