#!/usr/bin/env python3
"""Fresh-review oracle for Proposition K7 (bl2 target-keyroot, h_N=7). No sympy, no reuse of check_hn7.
Dict polynomials {(i,j): coeff} over GF(p). Run: timeout 120 python3 oracle.py
A twig data from the intersection matrix (generic row solve), NQ(Q2) degree filter
B weight -7 forms: brute-force squares of random generators against the E3 bound
C GF(p) rank of G -> J(f^6u^2,G) on weight-rho monomials, rho in (-42,-22]
D behavioural: random non-Keller pairs of the forced shape; v_N(R) window and v_N(J(P,Q))=v_N(R)+22
E control: Morrow-shaped pair in f^3u; (c) admits rho=-28, (d) has no input
"""
import random, sys
p = 1000003
rng = random.Random(20260923)
ok = True
def chk(c, m):
    global ok
    print(("PASS " if c else "FAIL ") + m); ok &= bool(c)
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = (C.get(k, 0) + s * v) % p
    return {k: v for k, v in C.items() if v}
def mul(A, B):
    C = {}
    for (i, j), a in A.items():
        for (k, l), b in B.items():
            C[(i+k, j+l)] = (C.get((i+k, j+l), 0) + a*b) % p
    return {k: v for k, v in C.items() if v}
def df(A): return {(i-1, j): i*a % p for (i, j), a in A.items() if i}
def du(A): return {(i, j-1): j*a % p for (i, j), a in A.items() if j}
def jac(A, B): return add(mul(df(A), du(B)), mul(du(A), df(B)), -1)
vN = lambda k: 4*k[0] - 19*k[1]
vE3 = lambda k: k[0] - 5*k[1]
def val(A, w): return min(w(k) for k in A)
def inw(A, w):
    m = val(A, w); return {k: v for k, v in A.items() if w(k) == m}
# A: E_i.E_i = -1,-2,-4 ; chain Mbar-E1-E2-E3-N; ord_Mbar=0, ord_E1=-r; (divP).E_i=0 solved row by row
def poles(r, z):
    self_int = [-1, -2, -4]; o = [0, -r]  # ord along Mbar, E1, E2, E3, N
    for i in range(3):  # equation at E_{i+1}: o[i] + self*o[i+1] + o[i+2] + z_i = 0
        o.append(-(o[i] + self_int[i]*o[i+1] + z[i]))
    return [-x for x in o[1:]]  # p1,p2,p3,pN
sols = []
for m1 in range(5):
    for m2 in range(5):
        for m3 in range(20):
            P = poles(2, (2*m1, 2*m2, 2*m3)); Q = poles(3, (3*m1, 3*m2, 3*m3))
            if P[3] == 14: sols.append(((m1, m2, m3), P, Q))
print("A:", sols)
chk(len(sols) == 2 and all(s[2][3] == 21 for s in sols), "A two data with p_N=14, all q_N=21")
for m, P, Q in sols:  # max u-degree on L0 allowed by p3>=5d and pN>=19d
    dP = min(P[2]//5, P[3]//19); dQ = min(Q[2]//5, Q[3]//19)
    print("  m", m, "p3,pN", P[2], P[3], "q3,qN", Q[2], Q[3], "degP(0,u)<=", dP, "degQ(0,u)<=", dQ)
chk([ (s[0], min(s[1][2]//5, s[1][3]//19), min(s[2][2]//5, s[2][3]//19)) for s in sols] == [((0,0,4),0,0), ((0,1,0),0,1)],
    "A (Q1) kills (0,0,4); (0,1,0) has P const, deg Q(0,u)<=1 on L0")
# B: any weight -7 form m=sum g_k f^(3+19k)u^(1+4k); c m^2 must have all v_E3 >= -4
w7 = [(i, j) for j in range(0, 40) for i in range(0, 200) if 4*i - 19*j == -7]
print("B: weight -7 monomials", w7[:4])
good = True
for trial in range(200):
    K = rng.randrange(0, 4); mm = {w7[k]: rng.randrange(1, p) for k in range(K+1)}
    if val(mul(mm, mm), vE3) >= -4 and K > 0: good = False
chk(good and val(mul({(3,1):1},{(3,1):1}), vE3) == -4, "B only m=gamma f^3u passes the E3 bound (200 random generators)")
# C: rank of J(f^6u^2, .) on weight-rho monomials with j<=Jmax
H = {(6, 2): 1}
ker = {}
for rho in range(-41, -21):
    mons = [(i, j) for j in range(0, 30) for i in range(0, 200) if 4*i - 19*j == rho]
    images = [jac(H, {mo: 1}) for mo in mons]
    ker[rho] = [mo for mo, im in zip(mons, images) if not im]
    targets = set(k for im in images for k in im)
    chk(len(targets) == sum(1 for im in images if im), "C rho=%d images of monomials are distinct monomials (injective off kernel)" % rho) if rho in (-22, -28, -35, -38) else None
print("C: kernel monomials by rho:", {r: k for r, k in ker.items() if k})
chk({r for r, k in ker.items() if k} == {-28, -35} and ker[-28] == [(12, 4)] and ker[-35] == [(15, 5)], "C kernel only at rho=-28,-35: (f^3u)^4,(f^3u)^5")
im22 = {mo: jac(H, {mo: 1}) for mo in [(i, j) for j in range(30) for i in range(200) if 4*i-19*j == -22]}
chk([mo for mo, im in im22.items() if (9, 3) in im] == [(4, 2)], "C rho=-22: only f^4u^2 reaches f^9u^3")
# D: behavioural test on random pairs of the forced shape (not Keller)
t = rng.randrange(2, p); lam = pow(t, 3, p); c, cq = t, 1  # c^3 = lam cq^2
def rand_tail(minN_strict, minE3, extra):
    T = {}
    for (i, j) in [(i, j) for i in range(1, 30) for j in range(0, 8)]:
        if vN((i, j)) > minN_strict and vE3((i, j)) >= minE3 and rng.random() < 0.3: T[(i, j)] = rng.randrange(1, p)
    return add(T, extra)
nd = 0
for trial in range(40):
    p0v, av, bv = rng.randrange(p), rng.randrange(p), rng.randrange(1, p)
    P = rand_tail(-14, -4, {(6, 2): c, (0, 0): p0v})
    Q = rand_tail(-21, -6, {(9, 3): cq, (0, 0): av, (0, 1): bv})
    R = add(mul(mul(P, P), P), mul(Q, Q), -lam)
    rho = val(R, vN); JPQ = jac(P, Q)
    if not (-42 < rho <= -38 and rho % 7 and val(JPQ, vN) == rho + 22 and (0, 2) in R): nd += 1
chk(nd == 0, "D 40 random forced-shape pairs: rho in (-42,-38], 7 !| rho, v_N(J(P,Q)) = rho+22 < 0")
# identity J(P,R) = -2 lam Q J(P,Q) on the last sample
chk(jac(P, R) == mul({(0, 0): (-2*lam) % p}, mul(Q, JPQ)), "D identity J(P,P^3-lam Q^2) = -2 lam Q J(P,Q)")
# E: Morrow-shaped control P=c f^6u^2+p0, Q=f^9u^3+a (functions of f^3u): no L0 monomial u, (Q1) fails, J=0
PM = {(6, 2): c, (0, 0): 7}; QM = {(9, 3): cq, (0, 0): 5}
RM = add(mul(mul(PM, PM), PM), mul(QM, QM), -lam)
print("E: Morrow control rho =", val(RM, vN), "in R:", inw(RM, vN), "J:", jac(PM, QM))
chk(val(RM, vN) == -28 and list(inw(RM, vN)) == [(12, 4)] and (0, 2) not in RM and not jac(PM, QM),
    "E Morrow control: rho=-28 (allowed by (c)), no u^2 in R, J=0: fails exactly at (Q1)/(d)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
