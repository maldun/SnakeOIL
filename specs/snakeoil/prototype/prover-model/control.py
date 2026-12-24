"""Has to pass before any result of a model counts: own proofs in the shape of an answer are accepted, bad ones refused."""
import re, sys
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
import trial as T
P = T.PROVED if not T.OLD else (T.H / "lean415/Given.lean").read_text() + "\n\nend"; names = ["stays_above", "converges", "result_is_good", "arrives"]
def body(n):  # our proof of one claim, with the statement as the task gives it
    b = re.search(rf"theorem {n} : Claim\.{n} := (.*?)(?=\n\n(?:theorem|end|/--)|\ntheorem|\Z)", P, re.S)[1]
    return f"theorem {n} : {T.claim[n]} := {b}"
AA = P[P.index("theorem all_above"):P.index("theorem stays_above")]
good = {"one_step_above": f"theorem one_step_above {T.STEP['one_step_above']} := by\n  have h1 : 0 < a / x := by positivity\n  refine ⟨by positivity, ?_⟩\n  have : ((x + a / x) / 2) * ((x + a / x) / 2) - a = ((x - a / x) / 2) ^ 2 := by field_simp; ring\n  nlinarith [sq_nonneg ((x - a / x) / 2)]",
        "one_step_shrinks": f"theorem one_step_shrinks {T.STEP['one_step_shrinks']} := by\n  have e : ((x + a / x) / 2) * ((x + a / x) / 2) - a = (x * x - a) / 4 * (1 - a / (x * x)) := by field_simp; ring\n  have p : 0 < a / (x * x) := by positivity\n  rw [e]; nlinarith",
        **{n: AA.replace("theorem all_above", "theorem my_helper") + body(n).replace("all_above", "my_helper").replace("converges s h", "NewtonRoot.converges s h").replace("result, while_is_for", "result") for n in names}}
jobs = [(f"good {t}", t, g) for t, g in good.items()]
jobs += [("BAD gap", "converges", f"theorem converges : {T.claim['converges']} := by sorry"),
         ("BAD changed definition", "arrives", "def NewtonRoot.result' := 1\naxiom cheat : ∀ p : Prop, p\n" + f"theorem arrives : {T.claim['arrives']} := cheat _")]
def go(j):
    answer = "Plan ...\n```lean4\n" + T.HEAD % "import Aesop\n" + "def assumptions := False\n" + j[2] + "\n```"
    known = ({"above", "shrinks", *names} - {j[1]}) | {"assumptions"}
    v = T.verdict(j[1], T.own_parts(answer, known)); return j[0], v, v == "PROVED" if j[0].startswith("good") else v.startswith("takes for granted")
# Cutting the proof out of an answer: small blocks before it, `lemma` instead of `theorem`, no fence at the end of thinking.
cases = {"small blocks before": "```tactics\nring\n```\ntext theorem\n```tactics\nsimp\n```\n```lean4\ntheorem t : True := trivial\n```", "lemma": "```lean\nlemma t : True := trivial\n```", "two versions, last counts": "```lean4\ntheorem t : True := by sorry\n```\n```lean4\ntheorem t : True := trivial\n```"}
for n, a in cases.items():
    got = T.own_parts(a, set()); assert got and got.strip().endswith("True := trivial"), (n, got)
with ThreadPoolExecutor(3) as x: r = list(x.map(go, jobs))
for n, v, ok in r: print("ok  " if ok else "FAIL", f"{n:26}", v[:700])
sys.exit(not all(ok for *_, ok in r))
