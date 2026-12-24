"""Prints the table of all results: `summary.py`"""
import glob, json, pathlib
H = pathlib.Path(__file__).parent; ORDER = ["one_step_above", "one_step_shrinks", "stays_above", "converges", "result_is_good", "arrives"]
print("| Writer | Attempted | Proved, first answer | Proved in the end | " + " | ".join(ORDER) + " | Median time |\n|" + "---|" * 11)
for d in sorted((H / "results").iterdir()):
    r = [json.loads(p.read_text()) for p in d.glob("*.json")]
    if not r: continue
    ok = lambda x, i: x["log"][i]["verdict"] == "PROVED"
    per = [f"{sum(ok(x, -1) for x in r if x['task'] == t)}/{sum(x['task'] == t for x in r)}" for t in ORDER]
    sec = sorted(l["seconds"] for x in r for l in x["log"])
    print(f"| {d.name} | {len(r)} | {sum(ok(x, 0) for x in r)} | {sum(ok(x, -1) for x in r)} | " + " | ".join(per) + f" | {sec[len(sec) // 2]} s |")
