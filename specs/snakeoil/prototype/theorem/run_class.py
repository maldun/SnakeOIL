import sys,types
from fractions import Fraction as Fr
from itertools import islice
m=types.ModuleType("snakeoil")
class V:
    def __init__(s,a,start): s.a,s.start=a,start
class A:
    def __class_getitem__(c,i): return i
m.VerifiedSystem,m.attribute,m.theorem=V,A,lambda f:f
sys.modules["snakeoil"]=m
ns={"__name__":"x"}; exec(open(sys.argv[1]).read(),ns); N=ns["NewtonRoot"]
N.steps=N.guesses
def limited(k):
    N.guesses=lambda s: islice(N.steps(s),k)
def t(o,name):
    try: getattr(o,name)(); return "holds"
    except AssertionError: return "FAILS"
for kind,k,vals in [("exact",7,[Fr(2),Fr(2*10**10)]),("float",40,[2.0,3.0,2e10])]:
    limited(k)
    for a in vals:
        o=N(a,a); print(kind,float(a),"first",k,"steps:",{n:t(o,n) for n in("stays_above","converges")})
