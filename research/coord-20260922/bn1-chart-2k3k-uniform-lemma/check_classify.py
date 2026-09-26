"""Theorem C1(iii) classification vs. direct linear solve (independent oracles).
Oracle A: sympy linear solve of J(S,rho)=x*S^2, rho generic form of degree k+3.
Oracle B: the rule of proof.md sec. 3 (only root data: e=mult of x, finite roots u_i, m_i).
S = x^e * prod (y-u_i x)^{m_i}; only S with gcd(e, m_i)=1 and >=2 distinct factors."""
import sympy as sp, itertools, random
from math import gcd
from functools import reduce
x, y = sp.symbols('x y')
def J(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))
def oracleA(S, k):
    cs = sp.symbols('r0:%d' % (k+4))
    rho = sum(cs[i]*x**i*y**(k+3-i) for i in range(k+4))
    eqs = sp.Poly(J(S, rho) - x*S**2, x, y).coeffs()
    M, b = sp.linear_eq_to_matrix(eqs, cs)
    return M.rank() == M.row_join(b).rank()
def oracleB(e, us, ms):
    k = e + sum(ms); N = len(us)
    if e == 0:
        if N == 2:
            return all(3*m not in (k, 2*k) for m in ms)
        if N == 3:
            return all(3*m != k for m in ms) and sum((k-3*m)*u for m, u in zip(ms, us)) == 0
        return False
    if N == 1:   # d=1 branch needs 3m!=k; d=2 branch needs 3e=k (then 3m=2k!=k)
        return 3*ms[0] != k or 3*e == k
    if N == 2:
        return 3*e == k and 3*ms[0] != k
    return False
random.seed(20260923)
cases = []
for k in range(2, 8):
    for e in range(0, k):
        for N in (1, 2, 3, 4):
            for ms in itertools.product(range(1, k+1), repeat=N):
                if e + sum(ms) != k or list(ms) != sorted(ms) or e + N < 2:
                    continue
                if reduce(gcd, [e] + list(ms)) != 1:
                    continue
                us = [sp.Integer(0), sp.Integer(1), sp.Integer(-3), sp.Rational(5, 2)][:N]
                cases.append((k, e, tuple(us), ms))
                if N == 3:   # also put the third root on the hyperplane sum (k-3m_i)u_i=0
                    c3 = k - 3*ms[2]
                    if c3 != 0:
                        u3 = -sp.Rational((k-3*ms[0])*0 + (k-3*ms[1])*1, c3)
                        if u3 not in (0, 1):
                            cases.append((k, e, (sp.Integer(0), sp.Integer(1), u3), ms))
agree = dis = solv = 0
for (k, e, us, ms) in cases:
    S = sp.expand(x**e*sp.prod([(y - u*x)**m for u, m in zip(us, ms)]))
    A = oracleA(S, k); B = oracleB(e, list(us), list(ms))
    solv += A
    if A == B:
        agree += 1
    else:
        dis += 1; print("DISAGREE", k, e, us, ms, A, B)
print(f"cases={len(cases)} agree={agree} disagree={dis} solvable={solv}")
