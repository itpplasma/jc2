#!/usr/bin/env python3
"""Exact local kill tests; no Keller source admission or degree search."""
import hashlib
import json
from pathlib import Path
import subprocess

import sympy as sp
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
checks = []


def check(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


def eq(a, b=0):
    return sp.cancel(a - b) == 0


def jac(f, g, x, y):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y)-sp.diff(f, y)*sp.diff(g, x))


def degree(f, u):
    a, b = sp.fraction(sp.cancel(f))
    return max(sp.degree(a, u), sp.degree(b, u))


u, z, w, x, y, r, t = sp.symbols("u z w x y r t")
c = u*(u-2)/(u-1)**2
phi = (u-1)**5
psi = sp.Rational(3, 5)*u*(u-2)/(u-1)**4
p = sp.Rational(5, 6)
q = -sp.Rational(1, 3)
check("audit primitive derivative", eq(sp.diff(c, u), 2/(u-1)**3))
check("audit nonzero finite limit", sp.limit(c, u, sp.oo) == 1)
check("audit degree two", degree(c, u) == 2)
check("audit SAME leading Jacobian equation", eq(p*phi*sp.diff(psi,u)-q*sp.diff(phi,u)*psi, 1))
check("audit kappa three", 5*(1-sp.Rational(1,2))/p == 3)
check("audit divisor multiplicity one", 6*p/5 == 1)
check("mutation primitive rejected", not eq(sp.diff(u*(u-3)/(u-1)**2,u), 2/(u-1)**3))
check("mutation leading Jacobian rejected", not eq(p*phi*sp.diff(psi+1,u)-q*sp.diff(phi,u)*(psi+1), 1))

# One-pole classification: the general integration is proved in result.md.
# These checks exercise each integral case, not a finite-search theorem.
integer_cases = []
for h in (2, 3):
    for s in sp.divisors(h):
        d = h//s
        C = 1 - sp.Rational(s,h)/(u-1)**d
        check(f"h={h},s={s}: primitive", eq(sp.diff(C,u), (u-1)**(-1-d)))
        check(f"h={h},s={s}: degree", degree(C,u) == d)
        check(f"h={h},s={s}: infinity order", sp.limit((C-1)*u**d,u,sp.oo) == -sp.Rational(s,h))
        check(f"h={h},s={s}: sheet budget", s*d == h)
        integer_cases.append(dict(h=h,s=s,kappa=1+d,new_eta=1,mu_D=s,degree=d))

# Zero-limit branches with nonintegral kappa, and the logarithmic obstruction.
for h, s in ((2,3), (2,5), (3,2), (3,4)):
    g = sp.gcd(h,s)
    eta = s//g
    check(f"zero-limit h={h},s={s}: divisor budget", g*(h//g) == h)
    check(f"zero-limit h={h},s={s}: minimal exponent", sp.denom(sp.Rational(h,s)) == eta)
check("log negative control residue", sp.residue(1/(u-1),u,1) == 1)
check("two-pole positive primitive", eq(sp.diff(u/(u*u-1),u), -(u*u+1)/(u*u-1)**2))
check("two-pole negative residue", sp.residue(1/(u*(u-1)),u,1) == 1)

# Heitmann 1.10(4): exact rational J=1 host, not polynomial on A2.
F = w**5*(z-1)**10
root = w*(z-1)**2
H = sp.Rational(1,5)*w**(-4)*(z-1)**(-9)
extra = root**(-4)
G = H + extra
check("rational host exact J=1", eq(jac(F,G,z,w),1))
check("rational host F is fifth power", eq(root**5,F))
check("rational host leading residual mate", eq(jac(F,H,z,w),1))
check("rational host extra commutes", eq(jac(F,extra,z,w)))
check("rational host genuinely has forbidden denominator", sp.denom(sp.cancel(G)) != 1)
eps = sp.Rational(1,100)
# v(z)=0,v(w)=-1; v'(z)=-eps,v'(w)=-1.
check("Heitmann first strict sign", (10-5)*((-1)*0-(-eps)*(-1)) < 0)
check("Heitmann second strict sign", (10-5)*(-1) < 0)
check("Heitmann third strict sign", (-1)+0 < 0)
check("Heitmann exceptional primitive weight", abs(-1) == 1)
check("nearby extra precedes residual", 4+8*eps < 4+9*eps)
check("nearby cancellation reveals nonzero J", eq(jac(w**5*z**10,sp.Rational(1,5)*w**(-4)*z**(-9),z,w),1))
check("rational host mutation rejected", not eq(jac(F,G+z,z,w),1))

# Whole polynomial degree-five map and its actual finite normalization.
# Z=x(y-1), A=C[Z,y], Z^5=P; L=C(Z,y)=C(x,y).
P = (x*(y-1))**5
Q = y
Z = x*(y-1)
check("polynomial one-pole source has nonconstant J", eq(jac(P,Q,x,y),5*x**4*(y-1)**5))
check("polynomial host rejected by Keller gate", sp.Poly(jac(P,Q,x,y),x,y).total_degree() > 0)
check("normalization integral equation", eq(Z**5,P))
check("normalization rational inverse", eq(Z/(y-1),x))
check("nonproper witness P", eq(P.subs({x:1/t,y:1+t},simultaneous=True),1))
check("nonproper witness Q", eq(Q.subs({x:1/t,y:1+t},simultaneous=True),1+t))
check("one-pole chart phi", eq(P.subs(y,u)/x**5,(u-1)**5))

# Automorphisms have A=S, no actual missing primes; arbitrary m,n in proof.
for m,n in ((2,3),(7,4),(11,13)):
    P0=x+y**m
    Q0=y+P0**n
    a=r-(t-r**n)**m
    b=t-r**n
    check(f"automorphism {m},{n} J", eq(jac(P0,Q0,x,y),1))
    check(f"automorphism {m},{n} inverse x", eq(a.subs({r:P0,t:Q0},simultaneous=True),x))
    check(f"automorphism {m},{n} inverse y", eq(b.subs({r:P0,t:Q0},simultaneous=True),y))
    check(f"automorphism {m},{n} forward P", eq(P0.subs({x:a,y:b},simultaneous=True),r))
    check(f"automorphism {m},{n} forward Q", eq(Q0.subs({x:a,y:b},simultaneous=True),t))

# Freeze a bounded retrieval receipt, not third-party source extracts.
terms = ("one-pole", "one pole", "heitmann", "abhyankar", "dicritical", "puncture", "missing prime")
graphs = {
    "live": (ROOT/"docs/proof-graph.yaml").read_bytes(),
    "c63b7036": subprocess.check_output(["git","show","c63b7036:docs/proof-graph.yaml"],cwd=ROOT),
}
retrieval = {}
for label, data in graphs.items():
    graph = yaml.safe_load(data)
    nodes = graph["nodes"]
    retrieval[label] = {
        "sha256": hashlib.sha256(data).hexdigest(),
        "matches": {term:[node["id"] for node in nodes if term in json.dumps(node).lower()] for term in terms},
    }
report = dict(status="VERIFIED", checks=len(checks), passed=checks, integer_cases=integer_cases,
              graph_retrieval=retrieval,
              scope="Exact control identities only; no mu=5 exclusion or Keller chart admission.")
(HERE/"checks.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(dict(status="PASS",checks=len(checks),integer_cases=integer_cases),indent=2))
