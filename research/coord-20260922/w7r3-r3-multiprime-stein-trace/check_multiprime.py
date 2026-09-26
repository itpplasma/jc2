#!/usr/bin/env python3
"""hM-prime Stein-trace arithmetic (w7r3).  Two independent routes:
 (S) symbolic: transfer + orbifold Euler + E_fill=-1/Pi  ->  Q, c, L0;
 (G) geometric oracle: numerical Gauss linking integrals of actual fibres of
     the standard Seifert action (z1,z2)->(e^{iA th} z1, e^{-iB th} z2) on S3.
Then an exhaustive pattern census, the hM=2 regression to (4.7), and the
three-missing-line affine control.  Compact output; exit 1 on any failure."""
import sys, itertools
from math import gcd, pi
from fractions import Fraction as F
import numpy as np
import sympy as sp
FAIL = []
def ok(c, msg):
    if not c: FAIL.append(msg)

# ---------- (S) symbolic formulas ----------
def symbolic(hM, A, a):
    """A: inherited orders, a: cap orders. Returns L0, E_fill, Q, c (Fractions)."""
    Pi = 1
    for x in list(A) + list(a): Pi *= x
    t = len(A)
    L0 = Pi * (hM - 2 + t - sum(F(1, x) for x in A) + sum(F(1, x) for x in a))
    # orbifold Euler: L0*E = 2-hM-t+sum 1/A - sum 1/a
    E = (2 - hM - t + sum(F(1, x) for x in A) - sum(F(1, x) for x in a)) / L0
    # transfer: h*E = sum lambda_i/a_i  -> coefficient of lambda_i in h
    hcoef = [1 / (E * x) for x in a]
    # h = a_i ell_i + (a_i n_i - 1) lambda_i, ell_i = sum_{j!=i} lk_ij lambda_j
    Q = [[None] * hM for _ in range(hM)]
    for i in range(hM):
        for j in range(hM):
            Q[i][j] = (hcoef[j] / a[i]) if i != j else (hcoef[i] + 1) / a[i]
    e = [(L0 - 1) / x for x in a]
    c = [1 - x for x in e]
    return L0, E, Pi, Q, c, e

# symbolic E_fill = -1/Pi check with free symbols (hM general): L0 defined by (4.4)
hMs, tS = sp.symbols('hM t', positive=True, integer=True)
SA, Sa, P = sp.symbols('SA Sa Pi', positive=True)   # SA=sum 1/A, Sa=sum 1/a
L0s = P * (hMs - 2 + tS - SA + Sa)
Es = (2 - hMs - tS + SA - Sa) / L0s
ok(sp.simplify(Es + 1 / P) == 0, "E_fill != -1/Pi symbolically")

# ---------- (G) geometric oracle: Gauss linking in S3 ----------
rng = np.random.default_rng(20260923)
pole = rng.normal(size=4); pole /= np.linalg.norm(pole)
basis = np.linalg.qr(np.column_stack([pole, rng.normal(size=(4, 3))]))[0][:, 1:]
def stereo(X):
    s = X @ pole
    Y = X - np.outer(s, pole)
    return (Y @ basis) / (1 - s)[:, None]
def fibre(A, B, kind, phi=None, alpha=0.0, beta=0.0, N=2400):
    th = np.linspace(0, 2 * pi, N, endpoint=False)
    if kind == 'reg':      # regular fibre, closes after 2pi
        z1 = np.cos(phi) * np.exp(1j * (alpha + A * th))
        z2 = np.sin(phi) * np.exp(1j * (beta - B * th))
    elif kind == 'Aax':    # z2=0, oriented by positive z1 (flow direction)
        z1 = np.exp(1j * (alpha + th)); z2 = 0 * th
    else:                  # z1=0, oriented by the flow: negative z2
        z1 = 0 * th; z2 = np.exp(1j * (beta - th))
    return stereo(np.column_stack([z1.real, z1.imag, z2.real, z2.imag]))
def gauss_lk(C1, C2):
    d1 = np.roll(C1, -1, 0) - C1; m1 = C1 + d1 / 2
    d2 = np.roll(C2, -1, 0) - C2; m2 = C2 + d2 / 2
    R = m1[:, None, :] - m2[None, :, :]
    cr = np.cross(d1[:, None, :], d2[None, :, :])
    return float(np.sum(np.einsum('ijk,ijk->ij', R, cr) / np.linalg.norm(R, axis=2) ** 3) / (4 * pi))
geo = 0
for (A, B) in [(1, 1), (2, 3), (3, 5), (1, 4)]:
    Pi = A * B
    curves = {'r1': (fibre(A, B, 'reg', 0.7, 0.1, 0.3), 1),
              'r2': (fibre(A, B, 'reg', 1.0, 1.9, 2.2), 1),
              'Aax': (fibre(A, B, 'Aax', alpha=0.4), A),
              'Bax': (fibre(A, B, 'Bax', beta=0.8), B)}
    for (n1, (c1, m1)), (n2, (c2, m2)) in itertools.combinations(curves.items(), 2):
        lk = gauss_lk(c1, c2)
        ok(abs(lk - (-Pi / (m1 * m2))) < 0.05, f"geo lk {A,B} {n1}-{n2}: {lk} vs {-Pi/(m1*m2)}")
        geo += 1
# (S) vs (G): symbolic hcoef = lk(h,K_i) = -Pi/a_i and Q_ij = -Pi/(a_i a_j)
for hM, A, a in [(3, [], [2, 3, 1]), (3, [5], [1, 1, 7]), (4, [2, 3], [1, 1, 1, 1]), (2, [], [2, 3])]:
    L0, E, Pi, Q, c, e = symbolic(hM, A, a)
    ok(E == F(-1, Pi), f"E_fill {hM,A,a}")
    for i in range(hM):
        for j in range(hM):
            if i != j: ok(Q[i][j] == F(-Pi, a[i] * a[j]), f"Q offdiag vs geo {hM,A,a}")
        ok(Q[i][i] == F(1, a[i]) * (1 - F(Pi, a[i])), f"framing {hM,A,a}")
print(f"geometric oracle: {geo} Gauss-linking pairs agree with lk=-Pi/(mu_i mu_j)")

# ---------- census of every cap pattern allowed by (4.2) ----------
def is_int(x): return F(x).denominator == 1
ORD = range(2, 14)
stat = {'hM>=3 with >=2 regular caps, sphere(2,0)': 0, 'hM>=3 two-exc nonintegral': 0,
        'hM>=3 survivors': 0, 'hM=2 one-exc sphere excess>=0': 0, 'hM=2 two-exc nonintegral': 0,
        'hM=2 two-reg sphere(2,0)': 0, 'L0<5 or bad': 0}
for hM in range(2, 8):
    for t in range(0, 3):
        for A in itertools.combinations_with_replacement(ORD, t):
            for k in range(0, min(2 - t, hM) + 1):
                for ex in itertools.combinations_with_replacement(ORD, k):
                    a = list(ex) + [1] * (hM - k)
                    L0, E, Pi, Q, c, e = symbolic(hM, A, a)
                    if not is_int(L0) or L0 < 5:
                        stat['L0<5 or bad'] += 1; continue
                    integral = all(is_int(x) for x in e) and all(is_int(Q[i][j]) for i in range(hM) for j in range(hM))
                    # integrality of a_i | L0-1 is equivalent to integrality of the framings here
                    ok(integral == all((L0 - 1) % x == 0 for x in a), f"int-equiv {hM,A,a}")
                    reg = [i for i in range(hM) if a[i] == 1]
                    if len(reg) >= 2:
                        i, j = reg[0], reg[1]
                        sq = Q[i][i] + Q[j][j] - 2 * Q[i][j]; ch = c[i] - c[j]
                        ok(sq == 2 and ch == 0, f"annulus sphere {hM,A,a}: {sq},{ch}")
                        stat['hM>=3 with >=2 regular caps, sphere(2,0)' if hM >= 3 else 'hM=2 two-reg sphere(2,0)'] += 1
                    elif hM >= 3:
                        if integral: stat['hM>=3 survivors'] += 1; FAIL.append(f"survivor {hM,A,a}")
                        else: stat['hM>=3 two-exc nonintegral'] += 1
                    else:
                        if k == 1:
                            if integral:
                                ok(Q[0][0] + abs(c[0]) >= 0, f"hM2 one-exc {A,a}")
                                stat['hM=2 one-exc sphere excess>=0'] += 1
                        else:
                            ok(not integral, f"hM2 two-exc integral {A,a}")
                            stat['hM=2 two-exc nonintegral'] += 1
for kk, v in stat.items(): print(f"  {kk}: {v}")
# symbolic statement of the hM=3 two-exceptional line: L0-1 = 2ab+a+b-1
a_, b_ = sp.symbols('a b', positive=True, integer=True)
L3 = symbolic(3, [], [5, 7, 1])[0]
ok(L3 == 2 * 5 * 7 + 5 + 7, "L0(3;a,b,1)")
ok(sp.expand(a_ * b_ * (1 + 1 / a_ + 1 / b_ + 1)) == 2 * a_ * b_ + a_ + b_, "L0 formula hM=3")
# regression: hM=2 matrix equals (4.7) of the two-prime packet
for A, a in [([3], [1, 1]), ([2, 5], [1, 1]), ([5], [2, 1]), ([], [2, 3])]:
    L0, E, Pi, Q, c, e = symbolic(2, A, a)
    D = Pi // (a[0] * a[1])
    ok(Q == [[F(1 - a[1] * D, a[0]), -D], [-D, F(1 - a[0] * D, a[1])]], f"(4.7) {A,a}")

# ---------- affine control with three missing lines ----------
x, y, z, tt = sp.symbols('x y z t')
f = y * (y**2 - 1) * (y - 2)
Yeq = x * z - f
par = {y: x * tt, z: tt * (x**2 * tt**2 - 1) * (x * tt - 2)}
ok(sp.expand(Yeq.subs(par)) == 0, "control: plane lies on Y")
sing = sp.solve([sp.diff(Yeq, v) for v in (x, y, z)] + [Yeq], [x, y, z], dict=True)
ok(sing == [], "control: Y smooth")
M = sp.diag(0, 0, -1, -1, -1, -1)                  # basis Fx,Fy,E0,E1,E2,E3 ; Fx.Fy=1
M[0, 1] = M[1, 0] = 1
vs = [sp.Matrix([0, 0, 1, -1 if k == 1 else 0, -1 if k == 2 else 0, -1 if k == 3 else 0]) for k in (1, 2, 3)]
Qc = sp.Matrix(3, 3, lambda i, j: (vs[i].T * M * vs[j])[0])
ok(Qc == sp.Matrix([[-2, -1, -1], [-1, -2, -1], [-1, -1, -2]]), "control lattice")
_, _, _, Qk, _, _ = symbolic(3, [], [1, 1, 1])          # Keller prediction, Hopf (Pi=1)
ok(Qk[0][0] == 0 and Qc[0, 0] == -2, "control fails the Keller cap framing (2.4)")
Sq = (vs[0] - vs[1]).T * M * (vs[0] - vs[1])
ok(Sq[0] == -2, "control annulus sphere square -2 (adjunction equality, c1=0)")
jac = sp.factor(sp.diff(par[z], tt))                  # Jac of (x,t)->(x,z) on the plane
ok(sp.degree(jac, tt) > 0, "control Jacobian constant?")
print(f"control: Q={Qc.tolist()}, Keller-predicted diag={Qk[0][0]}, Jac(x,z)={jac}")
print("FAILURES:", FAIL if FAIL else "none")
sys.exit(1 if FAIL else 0)
