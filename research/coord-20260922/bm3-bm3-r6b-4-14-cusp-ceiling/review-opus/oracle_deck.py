#!/usr/bin/env python3
"""Reviewer oracle (independent code path) for Thm C414, Case A.
p=b t^4+t^3+t^2, H=sum_{k=4..12} h_k p^k, q=trunc_14(H).
 N>=2m+1  <=> coeffs t^15..t^(2m) of H vanish                (linear in h)
 level j>=J <=> coeffs t^13..t^(15-J) of q(s)-q(t) vanish,
   s=-t+eps(1/t) the deck involution of p AT INFINITY          (linear in h)
No approximate root, no Groebner basis: for each (J,N) the question
"exists b!=0, h with all conditions and c14!=0" is linear algebra over Q(b).
We compute gcd of maximal minors g(b); exceptional b are roots of g."""
import sympy as sp, itertools, sys
b, x = sp.symbols('b x')
t = sp.Symbol('t')
p = b*t**4 + t**3 + t**2
KS = list(range(4, 13))
P = {k: sp.Poly(sp.expand(p**k), t) for k in KS}
def cp(k, n): return P[k].coeff_monomial(t**n) if n <= 4*k else 0
# deck series at infinity: eps in Q[ib][[x]], ib=1/b, x=1/t, from
# 2b eps -2b x eps^2 + b x^2 eps^3 + 1 - x eps + x^2 eps^2 + x^2 eps = 0
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
R, X, IB = ring('X,IB', QQ)
ORD = 12
def trunc(f): return R({m: c for m, c in f.terms() if m[0] <= ORD})
e = R(0)
for _ in range(ORD+2):   # eps = -(ib/2)(1 - x eps + x^2 eps^2 + x^2 eps) + x eps^2 - x^2 eps^3/2
    e = trunc(-IB*(1 - X*e + X**2*e**2 + X**2*e)/2 + X*e**2 - X**2*e**3/2)
# check: s=-1/x+eps satisfies p(s)=p(t): multiply by x^4 and by ib
S = -1 + X*e            # s*x
lhs = trunc(S**4 + IB*X*S**3 + IB*X**2*S**2 - (1 + IB*X + IB*X**2))
assert all(m[0] > ORD for m, c in lhs.terms()), 'deck series wrong'
Fk = {}
pw = R(1)
for k in range(0, 15):
    Fk[k] = trunc(pw - 1); pw = trunc(pw*S)
def Fcoef(k, i):   # coefficient of x^i in F_k, as sympy expr in b
    return sum(sp.Rational(int(c.numerator), int(c.denominator))*b**(-m[1])
               for m, c in Fk[k].terms() if m[0] == i)
def levrow(m):  # coefficient of t^(14-m) in q(s)-q(t), as row over h4..h12
    row = []
    for kh in KS:
        v = 0
        for k in range(14-m, 15):
            c = cp(kh, k)
            if c: v += c*Fcoef(k, k-14+m)
        row.append(sp.together(sp.expand(v)))
    return row
def Nrow(n): return [cp(kh, n) for kh in KS]
c14row = [cp(kh, 14) for kh in KS]
def clear(r):
    d = sp.lcm([sp.denom(sp.together(e)) for e in r])
    return [sp.expand(sp.cancel(e*d)) for e in r]
LEV = {m: clear(levrow(m)) for m in range(1, 9)}
def system(J, N):
    nmax = N-1                     # rows t^15..t^(N-1)
    rows = [Nrow(n) for n in range(15, nmax+1)] + [LEV[m] for m in range(1, J)]
    K = max(7, nmax//2)
    cols = [KS.index(k) for k in range(4, K+1)]
    M = sp.Matrix([[r[c] for c in cols] for r in rows])
    return M, sp.Matrix([[c14row[c] for c in cols]])
from sympy.polys.matrices import DomainMatrix
def dm(M):
    return DomainMatrix.from_Matrix(M).convert_to(sp.QQ[b])
def analyse(J, N):
    M, c = system(J, N)
    n = M.shape[1]
    D = dm(M)
    rk = D.rank()
    out = {'J': J, 'N': N, 'rows': M.shape[0], 'unknowns': n, 'generic_rank': rk}
    if rk == n:
        g = sp.Integer(0)
        for S in itertools.combinations(range(M.shape[0]), n):
            d = dm(M.extract(list(S), list(range(n)))).det()
            g = sp.gcd(g, D.domain.to_sympy(d))
            if g != 0 and len(sp.Poly(g, b).terms()) == 1:
                break
        out['maxminor_gcd'] = str(sp.factor(g))
    else:
        out['generic_rank_with_c14_row'] = dm(M.col_join(c)).rank()
    return out
if __name__ == '__main__':
    for J, N in [(1, 25), (1, 23), (3, 23), (3, 21), (5, 19), (5, 17), (7, 17), (7, 15), (9, 15)]:
        print(analyse(J, N)); sys.stdout.flush()
