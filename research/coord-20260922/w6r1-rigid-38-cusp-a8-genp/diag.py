import sys, os, time, numpy as np, sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'r3-tube-generation'))
from tube import *
X0 = -0.3-1.5j
def P(z): return z**3/sp.Integer(3) - z**2/sp.Integer(2)
def Q(z): return (z**8 - 6*z**7 + sp.Rational(4,9)*z**6 + sp.Rational(71,3)*z**5
                   - sp.Rational(71,4)*z**4 - sp.Rational(2,3)*z**3 - 7*z**2 - 2)
f, co = implicit(P, Q)
T = Tracker(co, X0)
print("roots at X0:", T.r)
# sample minsep along straight line to 0
for s in np.linspace(0,1,50):
    x = X0 + s*(0 - X0)
    r = np.roots([complex(c(x)) if callable(c) else complex(c) for c in co])
    r = np.sort_complex(r)
    ms = min(abs(r[i]-r[j]) for i in range(3) for j in range(i+1,3))
    print(s, x, ms)
