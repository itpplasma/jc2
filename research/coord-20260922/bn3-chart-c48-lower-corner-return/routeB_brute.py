"""Route B (independent of routeA's closed forms):
(1) brute-force enumeration of the clause-(8) data (k, m_lambda) and of the face lattice
    points, including the conjugate-root multiplicity bound, for every step of every chain;
(2) the Thm 2.6 auxiliary equation [F, l] = l solved as an exact linear system (sympy,
    derivatives computed by sympy.diff) over the FULL Laurent ansatz of eta-weight b-a in
    L(1)=C[X^+-1, Y], for the forced faces; plus a random-q top-coefficient scan (C48a face).
"""
import random
from fractions import Fraction as Fr
import sympy as sp

X, Y = sp.symbols("X Y")
CH = {
    "C48a": (2, [(12, 36), (12, 33), (Fr(11, 3), 8)]),
    "C48b": (2, [(12, 36), (9, 24), (Fr(11, 3), 8)]),
    "C48c": (2, [(12, 36), (Fr(21, 4), 9), (Fr(19, 4), 8)]),
    "C48d": (2, [(12, 36), (Fr(21, 4), 9), (Fr(3), 5)]),
    "C48e": (3, [(12, 36), (12, 30), (Fr(16, 3), 10), (Fr(11, 6), 3)]),
}
print("(1) clause (8) brute force: all (rho,sigma) in I with small entries orthogonal to A-B;"
      " all integer k<=200, m_lam<=300 with (k/m,0)+(m_lam/m)(-s/r,1)=B, m|m_lam,"
      " conjugate-orbit bound r*m_lam<=deg_z (=en_y)")
for name, (m, ch) in CH.items():
    for i in range(len(ch) - 1):
        A, B = [tuple(Fr(c) for c in P) for P in (ch[i], ch[i + 1])]
        dirs = [(r, s) for r in range(1, 21) for s in range(-20, 1)
                if (r, s) != (0, 0) and r * (A[0] - B[0]) + s * (A[1] - B[1]) == 0
                and sp.igcd(r, s) == 1]
        (r, s), = dirs
        sols = [(k, ml) for ml in range(1, 301) if ml % m == 0 and Fr(ml, m) == B[1]
                for k in range(0, 201) if Fr(k, m) + Fr(ml, m) * Fr(-s, r) == B[0]]
        en = (m * A[0], m * A[1])
        ok = [(k, ml) for (k, ml) in sols if (r, s) != (1, 0) and ml * r <= en[1] * (1 if r > 1 else 1)
              and (r == 1 or ml * r <= en[1])]
        iia = all(c.denominator == 1 for c in B) and B[0] < B[1]
        # face lattice for IIb: points (a,b) with r*a+s*b=r*en0+s*en1, 0<=b<=en1, a>=0 integer
        w = r * en[0] + s * en[1]
        pts = [(a, b) for b in range(0, int(en[1]) + 1) for a in range(0, 200)
               if r * a + s * b == w]
        stc = [(a, b) for (a, b) in pts if a - b > 0 and Fr(a, m).denominator == 1
               and Fr(b, m).denominator == 1]
        print(f" {name} step{i} dir=({r},{s}) clause8 sols={sols} admissible={ok} IIa-possible={iia}"
              f" face pts={len(pts)} st-candidates(v11>0, /m integral)={stc[:3]}")
        if not iia:
            break  # first IIb step = t; later steps live in L(l>1) after a nonlinear map


def aux_solve(rho, s0, q, J=14):
    """Solve [F,l]=l, F=sum_{j=0..J} c_j X^(rho(j-1)+1) Y^j (all L(1) monomials of eta-weight rho-1)."""
    t = X**rho * Y
    ell = sp.expand(Y**s0 * q.subs(sp.Symbol("t"), t))
    cs = sp.symbols(f"c0:{J+1}")
    F = sum(cs[j] * X**(rho * (j - 1) + 1) * Y**j for j in range(J + 1))
    br = sp.expand(sp.diff(F, X) * sp.diff(ell, Y) - sp.diff(F, Y) * sp.diff(ell, X) - ell)
    eqs = sp.Poly(sp.expand(br * X**(rho + 2)), X, Y).coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    return sol


tt = sp.Symbol("t")
print("(2) auxiliary solves (alpha normalized to 1 by X-scaling)")
cases = [("C48b", 3, 2, (tt - 1)**16), ("C48c/d", 4, 6, (tt - 1)**18), ("C48e", 3, 4, (tt - 1)**20),
         ("C48a(=C45 face, rational pt)", 3, 2, (tt - 1)**16 * (tt - sp.Rational(1, 9))**6)]
for name, rho, s0, q in cases:
    sol = aux_solve(rho, s0, q)
    if not sol:
        print(f" {name}: NO auxiliary F (Thm 2.6 already contradicted)")
        continue
    for so in sol:
        nz = [j for j in range(15) if so.get(sp.Symbol(f"c{j}"), sp.Symbol(f"c{j}")) != 0]
        free = [j for j in nz if sp.Symbol(f"c{j}") not in so]
        top = max(nz)
        stF = (rho * (top - 1) + 1, top)
        print(f" {name}: F solved, nonzero j={nz}, free={free}, c0={so.get(sp.Symbol('c0'))},"
              f" st(F)={stF}")

print("(2b) random q (deg 22, q(0)!=0), rho=3, s0=2: K with vanishing top coefficient of"
      " [X^(1+3K)Y^(1+K), l] by sympy.diff")
random.seed(48)
for trial in range(3):
    q = sum(sp.Rational(random.randint(1, 50), random.randint(1, 50)) * tt**i for i in range(23))
    ell = sp.expand(Y**2 * q.subs(tt, X**3 * Y))
    Ks = []
    for K in range(0, 41):
        Fm = X**(1 + 3 * K) * Y**(1 + K)
        br = sp.expand(sp.diff(Fm, X) * sp.diff(ell, Y) - sp.diff(Fm, Y) * sp.diff(ell, X))
        top = sp.Poly(br, X, Y).coeff_monomial(X**(66 + 3 * K) * Y**(24 + K + 1 - 1) * 1) \
            if br != 0 else 0
        if top == 0:
            Ks.append(K)
    print(f"  trial {trial}: K with zero top coefficient: {Ks}")
