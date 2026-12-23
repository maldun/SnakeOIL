"""Runs the claims for the first steps: exact (Fraction) and with floats; names claim, number, step."""
import sys, itertools
sys.path.insert(0,"stub")
from fractions import Fraction as F
import importlib.machinery, importlib.util
L=importlib.machinery.SourceFileLoader("nm","newton_method.pyoil"); S=importlib.util.spec_from_loader("nm",L); nm=importlib.util.module_from_spec(S); sys.modules["nm"]=nm; sys.dont_write_bytecode=True; L.exec_module(nm); NewtonRoot=nm.NewtonRoot
def first_fail(o, name, k):
    # run the claim itself on growing prefixes of the sequence: the first length that fails gives the step
    cls=type(o); orig=cls.guesses
    try:
        for n in range(1,k+1):
            cls.guesses=lambda s,n=n: itertools.islice(orig(s),n)
            try: getattr(cls,name)(o)
            except AssertionError: return n-1
            except OverflowError: return f"overflow at {n-1}"
    finally: cls.guesses=orig
def whole(o,name):
    try: getattr(o,name)(); return "holds"
    except AssertionError: return "FAILS"
for kind,conv,k in (("exact",F,7),("float",float,60)):
    for a in (2,3,2*10**10):
        for tol in (F(1,10**9), F(1,10**17)):
            o=NewtonRoot(a=conv(a),first_guess=conv(a),tol=conv(tol),max_steps=50 if kind=="float" else 6)
            r=o.result()
            print(kind,f"a={a:<12} tol={float(tol):.0e}", {n:("holds" if (s:=first_fail(o,n,k)) is None else f"fails at step {s}") for n in ("stays_above","converges")}, {n:whole(o,n) for n in ("result_is_good","arrives")}, "result", None if r is None else float(r))
