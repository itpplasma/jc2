#!/usr/bin/env python3
"""Exact R2-family and all-polynomial-K corrected-J2 valuation check."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
s, t = sp.symbols("s t")
a, b = sp.Integer(2), sp.Integer(5)
rho = (s-a)**5*(s-b)
p, q, w, h, k = 12, 8, 6, 3, 2
A0, B0, G0 = rho**6, rho**4, rho**3
A1 = 12*(s-a)**15*(s-b)**3*s**16
B1 = sp.cancel(sp.Rational(2, 3)*rho**-2*A1)
Z = (2*(s-a)+(b-a))/(27*(s-a)**4)
G1 = sp.cancel(sp.Rational(w, p)*rho**((w-p)//2)*A1+G0*Z)
kappa = sp.Integer(-2)
A2p = sp.cancel(A1**2/(6*A0))

assert (sp.expand(A2p-24*s**32) == 0)

# Verify the complete R2 family for an arbitrary generic polynomial of degree 5.
coeffs = sp.symbols("c0:6")
Kgen = sum(coeffs[i]*s**i for i in range(len(coeffs)))
A2gen = A2p+rho**2*Kgen
B2gen = sp.Rational(2, 3)*Kgen
R2gen = sp.expand(3*B0**2*B2gen+3*B0*B1**2-2*A0*A2gen-A1**2)
assert R2gen == 0

def F2(A2):
    return sp.expand(
        (w-1)*sp.diff(A1,s)*G1-(p-1)*A1*sp.diff(G1,s)
        +w*sp.diff(A2,s)*G0-(p-2)*A2*sp.diff(G0,s)
        -h*(h-1)*kappa*B0**(h-2)*B1
    )

Fbase = F2(A2p)
Fgen = F2(A2gen)
delta_expected = 6*rho**4*(rho*sp.diff(Kgen,s)-3*sp.diff(rho,s)*Kgen)
assert sp.expand(Fgen-Fbase-delta_expected) == 0

# Generic local Taylor jets verify the lower-order vanishing at both roots.
# A jet through degree 4 is enough at a; through degree 1 is enough at b.
ca = sp.symbols("ca0:5")
Ka = sum(ca[i]*t**i for i in range(len(ca)))
rhoa = sp.expand(rho.subs(s,a+t))
Da = sp.expand(6*rhoa**4*(rhoa*sp.diff(Ka,t)-3*sp.diff(rhoa,t)*Ka))
Pa = sp.Poly(Da,t)
assert all(Pa.nth(j) == 0 for j in range(24))

cb = sp.symbols("cb0:2")
Kb = cb[0]+cb[1]*t
rhob = sp.expand(rho.subs(s,b+t))
Db = sp.expand(6*rhob**4*(rhob*sp.diff(Kb,t)-3*sp.diff(rhob,t)*Kb))
Pb = sp.Poly(Db,t)
assert all(Pb.nth(j) == 0 for j in range(4))

def order_and_lead(poly, root):
    local = sp.Poly(sp.expand(poly.subs(s,root+t)),t)
    order = min(i[0] for i,c in local.terms() if c != 0)
    return order, local.nth(order)

va, vb = order_and_lead(Fbase,a), order_and_lead(Fbase,b)
assert va == (14,sp.Integer(-208735410585600))
assert vb == (2,sp.Integer(120271149091422557830810546875000))
assert va[0] < 5*p//2-1 and vb[0] < p//2-1

# Re-run the reviewed fixed-slice behavioral oracle, then check the frozen
# source hashes and this continuation's isolated patch digest.
old = ROOT/"research/jobs/W16/delta-one-survivor-lifts/quintic-simple/children/j2-forced-g2-slice-20260925/verify_gate_slice.py"
old_run = subprocess.run([sys.executable,str(old)],text=True,capture_output=True,check=True)
assert "below required (29,5)" in old_run.stdout
freeze = json.loads((HERE/"freeze.json").read_text())
for rel, expected in freeze["inputs_sha256"].items():
    actual = sha256((ROOT/rel).read_bytes()).hexdigest()
    assert actual == expected, rel
patch_hash = sha256((HERE/"candidate.patch").read_bytes()).hexdigest()
assert patch_hash == freeze["worktree_patch_digest_sha256"]

print("generic-polynomial R2 family and exact K-variation identity pass")
print("generic local K jets give ord(delta_K F2) >= 24 at a=2 and >= 4 at b=5")
print(f"K=0 corrected F2 orders/leads: {va}; {vb}; both orders are K-invariant and fail (29,5)")
print("preserved fixed-slice verifier and frozen input hashes pass")
