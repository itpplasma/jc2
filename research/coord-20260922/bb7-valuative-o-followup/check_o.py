"""Independent oracle for cr1 (O): value group of F_* v_N on C[P,Q].
Route (differs from cr1 s.3, which builds the norm Nm from the fractional expansion):
  1. random P = a u^2 + 6 random terms of v_N-weight in (-38,30], f^0..8 u^-2..3;
  2. Q built weight by weight (-57..23) so that J(P,Q) = k + (weight > 0 terms), see build();
  3. value set of span{P^i Q^j : 2i+3j <= D} by weight-ordered echelon (exact over GF(p)).
v_N(f^i u^j) = 4i - 19j (NQ s.2(i)).  Output: attained values not divisible by 19, gcd.
Usage: python3 check_o.py [seed] [control]   (control = P0=u^2, Q0=u^3+lam f/u). Log: check_o.log"""
import random, sys
from math import gcd
p = 1000003
W = lambda m: 4*m[0] - 19*m[1]
def mul(A, B):
    C = {}
    for (a, b), x in A.items():
        for (c, d), y in B.items():
            k = (a+c, b+d); C[k] = (C.get(k, 0) + x*y) % p
    return {k: v for k, v in C.items() if v}
def jac(A, B):  # A_f B_u - A_u B_f
    C = {}
    for (a, b), x in A.items():
        for (c, d), y in B.items():
            co = (a*d - b*c) * x * y % p
            if co:
                k = (a+c-1, b+d-1); C[k] = (C.get(k, 0) + co) % p
    return {k: v for k, v in C.items() if v}
def box(lo):  # monomials f^i u^j, i<=6, -1<=j<=3, weight > lo
    return [(i, j) for i in range(7) for j in range(-1, 4) if W((i, j)) > lo]
def solve_mod(rows, ncol):  # nullspace basis of rows (list of dict col->coef)
    piv = {}; R = []
    for r in rows:
        r = dict(r)
        for c in sorted(piv):
            if c in r and r[c]:
                f = r[c]; pr = R[piv[c]]
                for cc, v in pr.items(): r[cc] = (r.get(cc, 0) - f*v) % p
        r = {c: v for c, v in r.items() if v}
        if not r: continue
        c0 = min(r); inv = pow(r[c0], p-2, p); r = {c: v*inv % p for c, v in r.items()}
        for c in list(piv):
            pr = R[piv[c]]
            if c0 in pr and pr[c0]:
                f = pr[c0]; R[piv[c]] = {cc: (pr.get(cc, 0) - f*r.get(cc, 0)) % p for cc in set(pr) | set(r)}
                R[piv[c]] = {cc: v for cc, v in R[piv[c]].items() if v}
        piv[c0] = len(R); R.append(r)
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fc in free:
        v = [0]*ncol; v[fc] = 1
        for c, ri in piv.items(): v[c] = (-R[ri].get(fc, 0)) % p
        basis.append(v)
    return basis
def build(seed):
    """Graded solve: Q_b from J(a u^2, Q_b) = k*delta - [weight-(b-23) part of J(P - a u^2, Q_<b)],
    J(a u^2, G) = -2 a u G_f, integrate in f; random kernel u^(-b/19) when 19 | b."""
    rnd = random.Random(seed)
    al = rnd.randrange(1, p); P = {(0, 2): al}
    cand = [(i, j) for i in range(9) for j in range(-2, 4) if -38 < W((i, j)) <= 30]
    for m in rnd.sample(cand, 6): P[m] = rnd.randrange(1, p)
    Pr = {m: c for m, c in P.items() if m != (0, 2)}
    k = rnd.randrange(1, p); Q = {}
    inv2a = pow(2*al, p-2, p)
    for b in range(-57, 24):
        t = b - 23
        S = {m: c for m, c in jac(Pr, Q).items() if W(m) == t}
        if t == 0: S[(0, 0)] = (S.get((0, 0), 0) - k) % p
        for (i, j), c in S.items():   # G_f = S/(2 a u)  ->  G = sum c/(2a) f^(i+1) u^(j-1)/(i+1)
            m = (i+1, j-1); v = c * inv2a % p * pow(i+1, p-2, p) % p
            Q[m] = (Q.get(m, 0) + v) % p
        if b % 19 == 0:
            m = (0, -b//19); Q[m] = (Q.get(m, 0) + rnd.randrange(1 if b == -57 else 0, p)) % p
        Q = {m: c for m, c in Q.items() if c}
    return P, Q
def values(P, Q, D):
    gens, pw = [], {}
    for i in range(D//2 + 1):
        for j in range(D//3 + 1):
            if 2*i + 3*j <= D:
                A = {(0, 0): 1}
                for _ in range(i): A = mul(A, P)
                for _ in range(j): A = mul(A, Q)
                gens.append(A)
    cols = sorted(set().union(*[set(g) for g in gens]), key=lambda m: (W(m), m))
    idx = {m: k for k, m in enumerate(cols)}
    rows = [{idx[m]: v for m, v in g.items()} for g in gens]
    piv = {}
    for r in rows:              # echelon: leading column = smallest weight
        r = dict(r)
        while r:
            c0 = min(r)
            if c0 not in piv: break
            pr = piv[c0]; f = r[c0] * pow(pr[c0], p-2, p) % p
            for cc, v in pr.items(): r[cc] = (r.get(cc, 0) - f*v) % p
            r = {c: v for c, v in r.items() if v}
        if r: piv[min(r)] = r
    return sorted(W(cols[c]) for c in piv)
if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    if len(sys.argv) > 2 and sys.argv[2] == "control":
        lam = 7; P, Q = {(0, 2): 1}, {(0, 3): 1, (1, -1): lam}
    else:
        r = build(seed); assert r, "degenerate"; P, Q = r
    J = jac(P, Q); bad = [m for m in J if W(m) <= 0 and m != (0, 0)]
    print("seed", seed, "#P", len(P), "#Q", len(Q), "J const", J.get((0, 0), 0), "J nonpos-weight defects", len(bad))
    print("in_N P weight", min(W(m) for m in P), "in_N Q weight", min(W(m) for m in Q))
    vals = values(P, Q, 12)
    odd = [v for v in vals if v % 19]
    g = 0
    for v in vals: g = gcd(g, v)
    print("values(2i+3j<=12) not div by 19:", odd[:8], "... gcd of all:", g)
