"""Step 1 of A-55: spelling pairs and what the writer makes of them (read-only probe).

Each case is (id, label, A, B, intent): intent "spelling" means the two sources mean the
same model; "meaning" means they mean different models. Result per pair:
  same text + spelling  -> candidate row of the spelling table
  same text + meaning   -> LOSS (the writer erases a difference)
  different text + spelling -> writer is not canonical (harmless for recovery)
  different text + meaning  -> fine
  error                 -> the case needs a fix or the language rejects a form
"""
import sys
from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

def tr(src):
    d = Diagnostics()
    try:
        m = read_source(src, "m.pyoil", d)
        r = read_requirements(src, "m.pyoil", m, d)
        if d.has_errors:
            return None, "; ".join(d.format(p) for p in d.problems)
        text = write_structure(m, d, r, "m.pyoil")
        if d.has_errors:
            return None, "; ".join(d.format(p) for p in d.problems)
        return text, None
    except Exception as e:  # noqa
        return None, f"{type(e).__name__}: {e}"

H = "from typing import Literal\nfrom snakeoil import Attribute, Many, Part, Port, In, Out, Ref, abstract, private, public, comment, requirement, always, implies, attribute\n\n"
def P(body, head=H): return head + body

CASES = []
def case(i, label, a, b, intent, head_a=H, head_b=H):
    CASES.append((i, label, P(a, head_a), P(b, head_b), intent))

# --- names
case("N1", "max_safe vs maxSafe (attribute)", "class A(Part):\n    max_safe: attribute[int]\n", "class A(Part):\n    maxSafe: attribute[int]\n", "meaning")
case("N2", "a__b vs aB", "class A(Part):\n    a__b: attribute[int]\n", "class A(Part):\n    aB: attribute[int]\n", "meaning")
case("N3", "a_b vs a_B", "class A(Part):\n    a_b: attribute[int]\n", "class A(Part):\n    a_B: attribute[int]\n", "meaning")
case("N4", "class My_Part vs MyPart", "class My_Part(Part):\n    pass\n", "class MyPart(Part):\n    pass\n", "meaning")
case("N5", "x vs _x", "class A(Part):\n    x: attribute[int]\n", "class A(Part):\n    _x: attribute[int]\n", "meaning")
case("N6", "x vs x_ (trailing)", "class A(Part):\n    x: attribute[int]\n", "class A(Part):\n    x_: attribute[int]\n", "meaning")
case("N7", "r1_1 vs r11", "class A(Part):\n    r1_1: attribute[int]\n", "class A(Part):\n    r11: attribute[int]\n", "meaning")
case("N8", "keyword name vs quoted look-alike", "class A(Part):\n    abstract_: attribute[int]\n", "class A(Part):\n    abstract: attribute[int]\n", "meaning")
case("N9", "a_b vs a_b_ (two underscores end)", "class A(Part):\n    a_b: attribute[int]\n", "class A(Part):\n    a_b_: attribute[int]\n", "meaning")
case("N10", "unicode name vs ascii", "class A(Part):\n    é: attribute[int]\n", "class A(Part):\n    e: attribute[int]\n", "meaning")

case("N11", "two members max_safe and maxSafe in one class vs one", "class A(Part):\n    max_safe: attribute[int]\n    maxSafe: attribute[int]\n", "class A(Part):\n    max_safe: attribute[int]\n", "meaning")
case("N12", "two classes Max_Safe-like: my_part and myPart", "class my_part(Part):\n    pass\n\nclass myPart(Part):\n    pass\n", "class my_part(Part):\n    pass\n", "meaning")
# --- literals
D = "class A(Part):\n    x: attribute[float] = {}\n"
for i, (a, b, intent) in enumerate([
    ("1.0", "1.00", "spelling"), ("1000.0", "1e3", "spelling"), ("1.0", "1", "meaning"),
    ("0.1", "0.10", "spelling"), ("1e22", "1e+22", "spelling"), ("1e-7", "0.0000001", "spelling"),
    ("0.0", "-0.0", "meaning"), ("True", "1", "meaning"), ("1_000", "1000", "spelling"),
    ("0x10", "16", "spelling"), ("'a'", '"a"', "spelling"), ("'a'", "'b'", "meaning"),
    ("10**2", "100", "meaning"), ("1.0", "1.0000000000000001", "spelling"),
    ("1.0", "1.0000000000000002", "meaning"), ("123456789012345678.0", "123456789012345680.0", "spelling"),
    ("5", "5.0", "meaning"), ("2", "2 + 0", "meaning"),
], 1):
    case(f"L{i}", f"default {a} vs {b}", D.format(a), D.format(b), intent)
S = "class A(Part):\n    x: attribute[str] = {}\n"
for i, (a, b, intent) in enumerate([
    ('"a\\"b"', "'a\"b'", "spelling"), ('"a\\\\b"', "r'a\\b'", "spelling"),
    ('"a\\nb"', '"a\nb"', "spelling"), ('"é"', '"\\u00e9"', "spelling"),
    ('"a"', '"a "', "meaning"), ('"a b"', '"a  b"', "meaning"), ('"\\t"', '" "', "meaning"),
    ('""', '"\\x00"', "meaning"),
], 1):
    pass
for i, (a, b, intent) in enumerate([
    ('"a\\"b"', "'a\"b'", "spelling"), ('"a\\\\b"', "r'a\\b'", "spelling"),
    ('"é"', '"\\u00e9"', "spelling"),
    ('"a"', '"a "', "meaning"), ('"a b"', '"a  b"', "meaning"), ('"\\t"', '" "', "meaning"),
    ('"x"', '"\\x00"', "meaning"), ('"a\\nb"', '"a b"', "meaning"), ('"a\\rb"', '"a\\nb"', "meaning"),
], 1):
    case(f"S{i}", f"string default {a} vs {b}", S.format(a), S.format(b), intent)
case("B1", "bool default True vs False", "class A(Part):\n    x: attribute[bool] = True\n", "class A(Part):\n    x: attribute[bool] = False\n", "meaning")
case("B2", "int default 1 vs int default 01-less spelled 1", "class A(Part):\n    x: attribute[int] = 1\n", "class A(Part):\n    x: attribute[int] = +1\n", "spelling")

# --- multiplicity, marks
M = "class C(Part):\n    pass\n\nclass A(Part):\n    c: {}\n"
for i, (a, b, intent) in enumerate([
    ("C", "Many[C, Literal[1]]", "meaning"), ("Many[C, Literal[4]]", "Many[C, Literal[4], Literal[4]]", "spelling"),
    ("Many[C]", "Many[C, Literal[0], Literal[1]]", "meaning"), ("C", "Ref[C]", "meaning"),
    ("Many[C, Literal[4]]", "Many[C, Literal[04]]", "spelling"), ("Many[C, Literal[0]]", "Many[C, Literal[1]]", "meaning"),
    ("Many[C]", "Many[C, Literal[0], Literal[-1]]", "spelling"),
], 1):
    case(f"M{i}", f"multiplicity {a} vs {b}", M.format(a), M.format(b), intent)
V = "{}class C(Part):\n    pass\n"
for i, (a, b, intent) in enumerate([
    ("", "@public\n", "meaning"), ("", "@private\n", "meaning"), ("@public\n", "@private\n", "meaning"),
    ("", "@abstract\n", "meaning"), ("@abstract\n", "@abstract\n@public\n", "meaning"),
    ("@public\n@abstract\n", "@abstract\n@public\n", "spelling"),
], 1):
    case(f"V{i}", f"decorator {a!r} vs {b!r}", V.format(a), V.format(b), intent)

# --- documentation and layout
case("D1", "docstring one line vs indented block", 'class A(Part):\n    """Text."""\n', 'class A(Part):\n    """\n    Text.\n    """\n', "spelling")
case("D2", "docstring with trailing spaces", 'class A(Part):\n    """Text."""\n', 'class A(Part):\n    """Text.   """\n', "spelling")
case("D3", "docstring inner whitespace", 'class A(Part):\n    """a b"""\n', 'class A(Part):\n    """a  b"""\n', "meaning")
case("D4", "docstring present vs absent", 'class A(Part):\n    """Text."""\n', "class A(Part):\n    pass\n", "meaning")
case("D5", "docstring with */", 'class A(Part):\n    """a */ b"""\n', 'class A(Part):\n    """a * / b"""\n', "meaning")
case("D6", "docstring tab vs spaces inside", 'class A(Part):\n    """a\tb"""\n', 'class A(Part):\n    """a b"""\n', "meaning")
case("D7", "two paragraphs vs one", 'class A(Part):\n    """a\n\n    b"""\n', 'class A(Part):\n    """a\n    b"""\n', "meaning")
case("D8", "comment with markdown blank lines count", 'comment("a\\n\\n\\nb")\n', 'comment("a\\n\\nb")\n', "meaning")
case("D9", "comment text trailing space", 'comment("a")\n', 'comment("a ")\n', "meaning")
case("D10", "comment unnamed vs named", 'comment("a")\n', 'C1 = comment("a")\n', "meaning")
case("D11", "line comment # only", "class A(Part):\n    pass\n", "class A(Part):\n    # note\n    pass\n", "spelling")

# --- Python-level noise
case("P1", "pass vs ... in body", "class A(Part):\n    pass\n", "class A(Part):\n    ...\n", "spelling")
case("P2", "unused import added", "class A(Part):\n    pass\n", "class A(Part):\n    pass\n", "spelling", head_b=H.replace("Part, ", "Part, Port, "))
case("P3", "import order", "class A(Part):\n    pass\n", "class A(Part):\n    pass\n", "spelling", head_b=H.replace("Attribute, Many, Part", "Part, Many, Attribute"))
case("P4", "import module as alias", "class A(Part):\n    pass\n", "class A(Part):\n    pass\n", "spelling", head_b="import snakeoil\nfrom snakeoil import Part\n")
case("P5", "blank lines and trailing newline", "class A(Part):\n    pass\n", "class A(Part):\n\n\n    pass\n\n\n\n", "spelling")
case("P6", "member order", "class A(Part):\n    x: attribute[int]\n    y: attribute[int]\n", "class A(Part):\n    y: attribute[int]\n    x: attribute[int]\n", "meaning")
case("P7", "class order", "class B(Part):\n    pass\n\nclass A(Part):\n    pass\n", "class A(Part):\n    pass\n\nclass B(Part):\n    pass\n", "meaning")
case("P8", "forward-order usage: class defined before vs after", "class C(Part):\n    pass\n\nclass A(Part):\n    c: C\n", "class A(Part):\n    c: 'C'\n\nclass C(Part):\n    pass\n", "meaning")
case("P9", "type given as string vs name", "class C(Part):\n    pass\n\nclass A(Part):\n    c: C\n", "class C(Part):\n    pass\n\nclass A(Part):\n    c: 'C'\n", "spelling")
case("P10", "attribute type int vs float", "class A(Part):\n    x: attribute[int]\n", "class A(Part):\n    x: attribute[float]\n", "meaning")
case("P11", "attribute[bool] vs attribute[Literal]-free: str vs int", "class A(Part):\n    x: attribute[str]\n", "class A(Part):\n    x: attribute[int]\n", "meaning")
case("P12", "port In vs Out", "class A(Part):\n    p: Port[In, bool]\n", "class A(Part):\n    p: Port[Out, bool]\n", "meaning")
case("P13", "Part attribute annotation vs bare type", "class A(Part):\n    x: attribute[int]\n", "class A(Part):\n    x: int\n", "spelling")
case("P14", "class attribute vs derived attribute type: float subclass vs Attribute", "class T(Attribute):\n    pass\n", "class T(float):\n    pass\n", "meaning")

# --- requirements and constraints
R = '''
class T(Part):
    h: attribute[float] = 0.5
    t: attribute[float] = 1.0

@requirement(id="REQ-1")
class R:
    """Text."""

    subject = T
{}
'''
for i, (a, b, intent) in enumerate([
    ("    constraint = lambda t: always(t.h > 0.0)", "    @staticmethod\n    def constraint(t: T) -> bool:\n        return always(t.h > 0.0)", "spelling"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda t: always((t.h > 0.0))", "spelling"),
    ("    constraint = lambda t: always(t.h > 0.0 and t.t > 0.0 and t.t < 9.0)", "    constraint = lambda t: always((t.h > 0.0 and t.t > 0.0) and t.t < 9.0)", "meaning"),
    ("    constraint = lambda t: always(0.0 < t.h < 9.0)", "    constraint = lambda t: always(0.0 < t.h and t.h < 9.0)", "spelling"),
    ("    constraint = lambda t: always(not (t.h == 1.0))", "    constraint = lambda t: always(t.h != 1.0)", "meaning"),
    ("    constraint = lambda t: always(t.h + t.t * 2.0 > 0.0)", "    constraint = lambda t: always((t.h + t.t) * 2.0 > 0.0)", "meaning"),
    ("    constraint = lambda t: always(t.h + t.t + 1.0 > 0.0)", "    constraint = lambda t: always(t.h + (t.t + 1.0) > 0.0)", "meaning"),
    ("    constraint = lambda t: always(t.h - t.t - 1.0 > 0.0)", "    constraint = lambda t: always(t.h - (t.t - 1.0) > 0.0)", "meaning"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda t: t.h > 0.0", "meaning"),
    ("    constraint = lambda t: always(implies(t.h > 1.0, t.t < 2.0))", "    constraint = lambda t: always(t.h <= 1.0 or t.t < 2.0)", "meaning"),
    ("    constraint = lambda t: always(t.h > -1.0)", "    constraint = lambda t: always(t.h > -(1.0))", "spelling"),
    ("    constraint = lambda t: always(t.h > 0.0 or (t.t > 0.0 and t.t < 1.0))", "    constraint = lambda t: always((t.h > 0.0 or t.t > 0.0) and t.t < 1.0)", "meaning"),
    ("    constraint = lambda t: always(-t.h > 0.0)", "    constraint = lambda t: always(0.0 - t.h > 0.0)", "meaning"),
    ("    constraint = lambda t: always(t.h / t.t / 2.0 > 0.0)", "    constraint = lambda t: always(t.h / (t.t / 2.0) > 0.0)", "meaning"),
    ("    constraint = lambda t: always(t.h > 0.0 and (t.t > 0.0 or t.t < 1.0))", "    constraint = lambda t: always(t.h > 0.0 and t.t > 0.0 or t.t < 1.0)", "meaning"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda t: always(0.0 < t.h)", "meaning"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda x: always(x.h > 0.0)", "spelling"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda t: always(t.h > 0)", "meaning"),
    ("    constraint = lambda t: always(t.h > 0.0)", "    constraint = lambda t: always(t.h > 0.0)\n    mock = 1", "spelling"),
], 1):
    case(f"E{i}", f"constraint: {a.strip()[:55]}  vs  {b.strip()[:60]}".replace("\n", " "), R.format(a), R.format(b), intent)
case("E20", "requirement id", 'class Z(Part):\n    pass\n\n@requirement(id="A")\nclass R:\n    """x"""\n    subject = Z\n', 'class Z(Part):\n    pass\n\n@requirement(id="B")\nclass R:\n    """x"""\n    subject = Z\n', "meaning")
case("E21", "requirement text one vs two lines", 'class Z(Part):\n    pass\n\n@requirement(id="A")\nclass R:\n    """x y"""\n    subject = Z\n', 'class Z(Part):\n    pass\n\n@requirement(id="A")\nclass R:\n    """x\n    y"""\n    subject = Z\n', "meaning")

def main():
    rows = []
    for i, label, a, b, intent in CASES:
        ta, ea = tr(a)
        tb, eb = tr(b)
        if ea or eb:
            verdict = "ERROR"
            detail = f"A: {ea}" if ea else f"B: {eb}"
        else:
            same = ta == tb
            verdict = {("spelling", True): "SPELLING-EQUAL", ("meaning", True): "LOSS",
                       ("spelling", False): "spelling-differs", ("meaning", False): "ok"}[(intent, same)]
            detail = ""
        rows.append((i, verdict, label, detail))
    for r in rows:
        print(f"{r[0]:5} {r[1]:17} {r[2]}" + (f"\n        {r[3][:200]}" if r[3] else ""))
    from collections import Counter
    print(Counter(r[1] for r in rows))
if __name__ == "__main__":
    main()
