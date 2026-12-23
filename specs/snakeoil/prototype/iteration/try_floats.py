"""Runs the claims as they stand, exact and with floats, with both ways to write the loop."""
import importlib.machinery, importlib.util, sys
from fractions import Fraction as F
sys.path.insert(0,"stub"); sys.dont_write_bytecode=True
def load(p):
    l=importlib.machinery.SourceFileLoader(p[:-6],p); m=importlib.util.module_from_spec(importlib.util.spec_from_loader(p[:-6],l)); sys.modules[p[:-6]]=m; l.exec_module(m); return m.NewtonRoot
A,B=load("newton_for.pyoil"),load("newton_while.pyoil")
def holds(o,c):
    try: getattr(o,c)(); return True
    except AssertionError: return False
CL=("stays_above","converges","result_is_good","arrives"); same=0
for conv,top in ((F,7),(float,60)):
    for a in (2,3,2*10**10):
        for tol in (F(1,10**9),F(1,10**17)):
            mk=lambda K,n: K(a=conv(a),first_guess=conv(a),tol=conv(tol),max_steps=n)
            # the number of steps is an input: the smallest one for which a claim fails names the step
            f={c:next((n for n in range(top+1) if not holds(mk(A,n),c)),None) for c in CL}
            for n in range(top+1): assert mk(A,n).result()==mk(B,n).result(); same+=1
            r=mk(A,top).result()
            print(conv.__name__,a,f"{float(tol):.0e}","fails with max_steps =",{c:n for c,n in f.items() if n is not None} or "-","| result",r if r is None else float(r))
print("for and while agree on",same,"runs")
o=A(a=2.0,first_guess=2.0,tol=1e-9,max_steps=5); i=iter(o.guesses); print("by hand:",next(i),next(i),"| a new loop begins anew:",next(iter(o.guesses)))
