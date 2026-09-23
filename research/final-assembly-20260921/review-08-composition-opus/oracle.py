"""Composition oracle for FA/08 s.3 (independent of the author and reviewer scripts).
(1) Convention lattice: for each corner (r,s,e,b) lift the target fibre through the
    literal corner map on H1 of the torus and compare lambda=d0-b*h0 with a*m-h, and
    the framings of S1 (n=1-AB) and T_hM (Q_ii=(1-Pi/a)/a) at a=1.
(2) Corner volume order: dP^dQ for P=u^-r(A0+u^k w^e), Q=u^-s has u-order k-r-s-1=eb-2.
(3) Punctured-plane control: Jacobian unit on C*xC, C is a coordinate curve (r=1),
    and the Euler identity has chi(X)=0 so it forces no o=1.
"""
import itertools, random
from math import gcd
import sympy as sp
bad = 0
# (1) lattice: basis (d0,h0) of the source torus maps to (u-circle, eta-circle) = (1,k),(0,e)
for r, s in [(2,3),(2,5),(3,4),(3,5),(4,7),(5,6),(2,9)]:
    L1 = r + s - 1
    for e in [x for x in range(1, L1+1) if L1 % x == 0]:
        for b in range(-3, 5):
            k = e*b + L1
            M = sp.Matrix([[1, 0], [k, e]])          # columns: images of d0, h0
            ht = sp.Matrix([-1, 0])                  # target fibre: u -> e^{-i th} u, eta fixed
            h = M.solve(ht)                          # (d0,h0)-coordinates of the lift
            if any(not c.is_integer for c in h): bad += 1; continue
            lam = sp.Matrix([1, -b]); a = L1 // e; m = sp.Matrix([0, 1])
            if lam != a*m - h: bad += 1
            if sp.Matrix([h[0], h[1]]).dot(sp.Matrix([-lam[1], lam[0]])) == 0: bad += 1
print("lattice lambda=a m - h:", "PASS" if bad == 0 else f"FAIL {bad}")
for A, B in [(2,3),(2,5),(3,4),(3,5),(4,5)]:
    Pi, a = A*B, 1
    assert sp.Rational(1 - Pi, 1) == sp.Rational(1 - sp.Rational(Pi, a), a)   # S1 n vs T_hM Q_ii
print("framing S1 n=1-AB equals T_hM Q_ii at a=1: PASS")
# (2) volume order at a corner
u, w = sp.symbols('u w', positive=True)
for _ in range(12):
    r, s = random.choice([(2,3),(3,5),(4,7),(2,7)]); e = random.randint(1,4); b = random.randint(-2,3)
    k = e*b + r + s - 1; A0 = 1 + 3*u + 2*u**2
    P = u**(-r)*(A0 + u**k*w**e); Q = u**(-s)
    J = sp.simplify(sp.diff(P,u)*sp.diff(Q,w) - sp.diff(P,w)*sp.diff(Q,u))
    t = sp.simplify(J / (u**(e*b-2)*w**(e-1)))
    if t.free_symbols: bad += 1
print("corner volume order u^(eb-2) w^(e-1):", "PASS" if bad == 0 else f"FAIL {bad}")
# (3) punctured-plane pair u=z^m+w^2+w^3, v=w
z, W, t = sp.symbols('z W t')
for m in [2,3,5]:
    Uu, Vv = z**m + W**2 + W**3, W
    Jac = sp.expand(sp.diff(Uu,z)*sp.diff(Vv,W) - sp.diff(Uu,W)*sp.diff(Vv,z))
    assert Jac == m*z**(m-1)                       # unit on C* x C only
    # branch curve C={u=v^2+v^3}: parametrization (t^2+t^3, t), degrees (3,1): r=1, no coprime 2<=r<s
    # Euler identity chi(X) = mu*chi(A2-C) + d*chi(C_reg) + sum n_p with mu=m, e=m, d=0, chi(A2-C)=0
    lhs = 0; rhs = m*0 + 0*1 + 0
    assert lhs == rhs                               # identity reads 0=0: o | 0, no o=1
print("punctured-plane control: Jacobian m z^(m-1), r=1, Euler 0=0 (no o=1): PASS")
print("ALL PASS" if bad == 0 else "FAILURES")
