"""Independent reviewer oracle (sympy over Q; shares no code with ../oracle.py).
R1: random tame automorphisms (P,Q) of C[f,u] (target shears + source shears/affine).
    For each ordering (P,Q),(Q,P): d=deg_u P>=2, reduce Q to Q~ by u-leading terms,
    n=deg_u Q~.  If gcd(d,n)=1, C_cop predicts: A=lc_u P constant, b=B/(d a^(d-1)) in C[f],
    P(f,(v-b)/a) = h(v) + lam f + c with h in C[v], lam != 0, and n == 1.
    Counts: coprime cases, predicted-form hits, violations; also gcd>1 cases where the form fails
    (shows the hypothesis is used).
R2: Lemma S at random integer weights w: w(P)*n == w(Q~)*d for pairs from R1 with d>=2 and
    deg_f P, deg_f Q~ >= 1 (the lemma's hypothesis; deg_f Q~=0 cases are counted as skipped).
Usage: timeout 120 python3 oracle_opus.py SEED NSAMPLES"""
import sys, random
from math import gcd
from sympy import symbols, Poly, expand, Rational, QQ, cancel, together, fraction, S
f, u, v = symbols('f u v')
seed = int(sys.argv[1]); N = int(sys.argv[2]); rng = random.Random(seed)
def ri(): return rng.choice([-3, -2, -1, 1, 2, 3])
def rpoly(x, k, const=True):
    return sum(ri() * x**j for j in range(0 if const else 1, k + 1))
def tame():
    P, Q = f, u
    for _ in range(rng.randrange(1, 3)):
        k = rng.randrange(2, 4)
        if rng.random() < 0.5: P = expand(P + rpoly(Q, k))
        else: Q = expand(Q + rpoly(P, k))
    # source change: one shear and maybe an affine map
    r = rng.random()
    if r < 0.4: sub = {u: u + rpoly(f, rng.randrange(1, 3))}
    elif r < 0.8: sub = {f: f + rpoly(u, rng.randrange(1, 3))}
    else: sub = {f: f + ri() * u, u: u + ri() * f + 1}
    P, Q = expand(P.subs(sub, simultaneous=True)), expand(Q.subs(sub, simultaneous=True))
    return P, Q
def jac(P, Q): return expand(P.diff(f) * Q.diff(u) - P.diff(u) * Q.diff(f))
def lcu(X, k): return Poly(X, u).coeff_monomial(u**k) if k else Poly(X, u).coeff_monomial(1)
def reduce_mate(P, Q):
    d = Poly(P, u).degree(); A = lcu(P, d)
    while True:
        n = Poly(Q, u).degree()
        if n % d: return Q, n
        c = cancel(lcu(Q, n) / A**(n // d))
        assert c.free_symbols == set(), "q/A^(n/d) not constant"
        Q = expand(Q - c * P**(n // d))
def form(P):
    d = Poly(P, u).degree(); A = lcu(P, d); B = lcu(P, d - 1)
    if A.free_symbols: return False, "A nonconstant"
    a = A**Rational(1, d)            # constant; complex root fine symbolically
    b = cancel(B / (d * a**(d - 1)))
    if b.free_symbols - {f}: return False, "b"
    if fraction(together(b))[1].free_symbols: return False, "b not polynomial"
    R = expand(P.subs(u, (v - b) / a))
    pv = Poly(R, v)
    for j in range(1, d + 1):
        if S(pv.coeff_monomial(v**j)).free_symbols: return False, f"p coeff v^{j} depends on f"
    c0 = Poly(pv.coeff_monomial(1), f)
    if c0.degree() != 1: return False, "p_d not linear"
    return True, "ok"
def wdeg(X, w):
    return max(w[0] * i + w[1] * j for (i, j) in Poly(X, f, u).monoms())
cop = hit = viol = ncop = ncopfail = s_ok = s_tot = s_skip = 0
for t in range(N):
    P0, Q0 = tame()
    J = jac(P0, Q0); assert J.free_symbols == set() and J != 0
    for P, Q in ((P0, Q0), (Q0, P0)):
        d = Poly(P, u).degree()
        if d < 2: continue
        Qt, n = reduce_mate(P, Q)
        # Lemma S hypothesis (from noninvertibility): deg_f P, deg_f Q~ >= 1
        if Poly(P, f).degree() >= 1 and Poly(Qt, f).degree() >= 1:
          for _ in range(3):
            w = (rng.randrange(1, 6), rng.randrange(1, 6))
            s_tot += 1; s_ok += wdeg(P, w) * n == wdeg(Qt, w) * d
        else: s_skip += 1
        ok, why = form(P)
        if gcd(d, n) == 1:
            cop += 1; good = ok and n == 1; hit += good; viol += not good
            if not good: print("VIOLATION", d, n, why, P)
        else:
            ncop += 1; ncopfail += not ok
print(f"seed {seed}: coprime cases {cop}, predicted form {hit}, violations {viol}; "
      f"gcd>1 cases {ncop} (form fails in {ncopfail}); LemmaS {s_ok}/{s_tot} (skipped deg_f Q~=0: {s_skip})")
sys.exit(1 if viol or s_ok != s_tot else 0)
