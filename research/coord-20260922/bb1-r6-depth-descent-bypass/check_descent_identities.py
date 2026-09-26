"""Exact checks for proof.md (bb1-r6-depth-descent-bypass).
(1) Symbolic: the depth-free B=0 framing formula (*) reproduces the reviewed
    depth-1 per-piece term (nu L - F)/a of B0-continuation (5.3), using only
    the reviewed relations (2.4) [h_* = mu, M0/rho = ((m/nu)H - mu)/Delta],
    [H]=F mu, delta = nu Delta / a, Delta = m L - 1.
(2) Oracle for edge distances: for random characteristic chains, the
    determinant of adjacent fibres computed from the Theorem E recursion
    (a_i, beta_i) equals t_{i+1} - p_{i+1} t_i = (j_{i+1}-j_i)/d_{i+1} > 0
    (and t_1 at T_0), computed from the exponents only.
(3) Lattice: w = (delta - x)/p equals (delta/p)(1 - lk(m~,K)) where m~ is the
    rational lift of m_{g-1} on the edge torus, by enumerating integer data.
"""
import random, sys
from fractions import Fraction as Fr
from math import gcd
import sympy as sp

ok = True
# (1)
m, L, F, nu = sp.symbols('m L F nu', positive=True)
Delta = m*L - 1
a = sp.symbols('a', positive=True)
delta = nu*Delta/a
ell = ((m/nu)*F - 1)/Delta          # rational lk of lift of m_0, from (2.4)
w_star = (delta/m)*(1 - ell)
w_ref = (nu*L - F)/a
r1 = sp.simplify(w_star - w_ref)
print("(1) (*) minus B0-cont (5.3) term:", r1)
ok &= (r1 == 0)

# (2)
random.seed(1)
cnt = 0
CNT4 = [0]
for _ in range(3000):
    g = random.randint(1, 4)
    ds = [1]
    for _ in range(g):
        ds.append(ds[-1]*random.choice([2, 3, 5]))
    ds = ds[::-1]            # d_0 > d_1 > ... > d_g = 1
    d0 = ds[0]
    while True:
        r, s = random.randint(1, 9), random.randint(2, 12)
        if r < s and gcd(r, s) == 1:
            break
    M, N = d0*r, d0*s
    js = []
    prev = 0
    for i in range(1, g+1):
        # j_i: multiple of d_i, not of d_{i-1}, > previous
        k = prev//ds[i] + 1
        while (k*ds[i]) % ds[i-1] == 0:
            k += 1
        k += random.randint(0, 3)
        while (k*ds[i]) % ds[i-1] == 0:
            k += 1
        js.append(k*ds[i]); prev = k*ds[i]
    beta = Fr(M*N, d0*d0); A = []; B = [beta]
    for i in range(1, g+1):
        p = ds[i-1]//ds[i]; t = js[i-1]//ds[i]
        ai = p*B[-1] - t; A.append(ai); B.append(p*ai + t)
    # fibre of piece below T_i: i=0 -> torus fibre ell+beta0 m ; i>=1 -> ell + p_i a_i m
    for i in range(0, g):
        below = B[0] if i == 0 else (ds[i-1]//ds[i])*A[i-1]
        p_next = ds[i]//ds[i+1]
        det = p_next*below - A[i]
        pred = Fr(js[0], ds[1]) if i == 0 else Fr(js[i]-js[i-1], ds[i+1])
        if det != pred or det <= 0:
            ok = False; print("MISMATCH", ds, js, i, det, pred)
        cnt += 1
    # (4) Bridge-B B = p_g a_g - c_inf with c_inf = 2 genus(K_g) (positive cables)
    #     must equal source_lift B_g = M+N-1-j_g
    if all(x > 0 for x in A):
        gen = Fr((r-1)*(s-1), 2)
        for i in range(1, g+1):
            p = ds[i-1]//ds[i]
            gen = p*gen + Fr((p-1)*(A[i-1]-1), 2)
        if (ds[g-1]//ds[g])*A[g-1] - 2*gen != M+N-1-js[-1]:
            ok = False; print("B MISMATCH", ds, js)
        CNT4[0] += 1
    # closed form beta_i
    for i in range(1, g+1):
        cf = Fr(M*N - sum((ds[l-1]-ds[l])*js[l-1] for l in range(1, i+1)), ds[i]**2)
        if cf != B[i]:
            ok = False; print("BETA MISMATCH")
print("(2) edge determinants checked:", cnt)
print("(4) B_g = p_g a_g - 2 genus(J) chains:", CNT4[0])

# (3) enumerate edge-torus maps: pi(mu)=(a_g,p) in (m,ell); pi(ell_K)=(y,x);
cnt3 = 0
for _ in range(3000):
    p = random.randint(2, 7); ag = random.randint(-30, 60)
    if gcd(p, ag) != 1:
        continue
    x = random.randint(-20, 20); y = random.randint(-20, 20)
    dlt = ag*x - p*y
    if dlt <= 0:
        continue
    # solve m_{g-1}=(1,0) = alpha*pi(mu)+beta*pi(ell) by brute rational solve
    Mx = sp.Matrix([[ag, y], [p, x]]); sol = Mx.LUsolve(sp.Matrix([1, 0]))
    lk = Fr(int(sp.fraction(sol[0])[0]), int(sp.fraction(sol[0])[1]))
    w1 = Fr(dlt, p)*(1 - lk); w2 = Fr(dlt - x, p)
    if w1 != w2:
        ok = False; print("W MISMATCH", p, ag, x, y)
    cnt3 += 1
print("(3) lattice cases:", cnt3)
print("ALL-OK" if ok else "FAIL")
sys.exit(0 if ok else 1)
