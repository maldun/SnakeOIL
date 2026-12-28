# SPDX-License-Identifier: MPL-2.0
"""Prototype PROOF: do z3 and TLC say the same about the model, 13 planted bugs and one harmless change?

Run: python3 compare.py MODEL.pyoil
"""

import re
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import prove
import tla

CHANGES = [  # the last one is harmless
    ("close leaves the alarm on", "        ac.alarm = Status.CLOSED\n", "        pass\n"),
    ("sound leaves the clock on", "        ac.clock = Status.CLOSED\n        ac.alarm", "        ac.alarm"),
    ("sound does not switch the alarm on", "        ac.alarm = Status.OPEN\n", "        pass\n"),
    ("start forgets the time", "        ac.run_time = time\n", "        pass\n"),
    ("start does not switch the clock on", "        ac.clock = Status.OPEN\n", "        pass\n"),
    ("the timer is fixed to 10 s", "so.after(AlarmClock.run_time", "so.after(so.seconds(10)"),
    ("the alarm is on at the beginning", "alarm: so.attribute[Status] = Status.CLOSED", "alarm: so.attribute[Status] = Status.OPEN"),
    ("close demands the wrong thing", "assert ac.clock == Status.CLOSED", "assert ac.clock == Status.OPEN"),
    ("the timer goes back to Idle", "CountDown, Alarm)", "CountDown, Idle)"),
    ("no way out of Alarm", '"close",Alarm, Idle', '"close",Alarm, Alarm'),
    ("start adds a second", "ac.run_time = time", "ac.run_time = time + 1"),
    ("sound happens on an event", "so.after(AlarmClock.run_time, ", 'so.on("sound", '),
    ("start takes any time", "        assert time > 0", "        # assert time > 0"),
    ("start takes 0 but no less", "assert time > 0", "assert time >= 0"),
]


def by_z3(model: prove.Model) -> dict[str, bool]:
    out = StringIO()
    with redirect_stdout(out):
        prove.prove(model, prove.Report())
    found = re.findall(r"^  (PROVED  |UNPROVED)  (REQ-\S+|assert \d+ of '\w+'|it is never stuck)", out.getvalue(), re.M)
    return {name.replace("'", "").replace("it is ", ""): word == "PROVED  " for word, name in found}


def by_tlc(model: prove.Model) -> dict[str, bool]:
    return {n: v == "holds" for n, (v, _) in tla.check(model).items() if not n.startswith("reach ")}


def both(case: tuple[str, str]) -> tuple[str, dict[str, bool], dict[str, bool]]:
    return case[0], by_z3(prove.read(case[1])), by_tlc(prove.read(case[1]))


def main() -> int:
    source = Path(sys.argv[1]).read_text(encoding="utf-8")
    cases = [("the model as it is", source)]
    for name, old, new in CHANGES:
        if source.count(old) != 1:
            raise SystemExit(f"'{name}' does not fit the model")
        cases.append((name, source.replace(old, new)))
    differ = 0
    for name, z3, tlc in map(both, cases):
        only_tlc = [n for n in tlc if n not in z3]
        apart = [n for n in z3 if z3[n] != tlc[n]]
        differ += len(apart)
        print(f"{name}\n    both object to: {', '.join(n for n in z3 if not z3[n] and not tlc[n]) or '-'}")
        for n in apart:
            print(f"    DIFFER on {n}: z3 {'proves it' if z3[n] else 'cannot prove it'}, TLC says it {'holds' if tlc[n] else 'fails'}")
        print("".join(f"    only TLC: {n} {'holds' if tlc[n] else 'FAILS'}\n" for n in only_tlc), end="")
    print(f"{differ} differences")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
