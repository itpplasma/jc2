import sys, os, time, numpy as np, sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'r3-tube-generation'))
os.environ['RHO']='0.002'
from tube import *
from present import X0, RHO, xloop_relations
def P(z): return z**3/sp.Integer(3) - z**2/sp.Integer(2)
def Q(z): return (z**8 - 6*z**7 + sp.Rational(4,9)*z**6 + sp.Rational(71,3)*z**5
                   - sp.Rational(71,4)*z**4 - sp.Rational(2,3)*z**3 - 7*z**2 - 2)
f, co = implicit(P, Q)
print("RHO=",RHO)
t0=time.time()
rels=xloop_relations(co, 0.0)
print("c=0 done", time.time()-t0, rels[:1])
t0=time.time()
rels=xloop_relations(co, sp.Rational(-1,6))
print("c=-1/6 done", time.time()-t0)
