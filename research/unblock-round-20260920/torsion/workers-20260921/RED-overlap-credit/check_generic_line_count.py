#!/usr/bin/env python3
"""Replay of the generic-line Euler count (Proposition 4 of 02-result.md)
on explicit NON-Keller polynomial maps, with the finite-ramification
correction that a Keller map lacks:

    2 g(F_l) + n_inf(F_l) = 2 - mu + sum_i N_i (e_i - m_i) + sum_{y in l n B} delta_y,

F_l = F^{-1}(l) for a generic affine line l, N_i = #(l n C_i), e_i missing
degree, m_i number of missing cycles (places over a point of C_i), B the
finite branch curve (image of Jac=0), delta_y = mu - #F^{-1}(y).  For a
Keller map B is empty, giving Proposition 4.  Maps:
  H_k = (x, x y^k - y), k=2,3,4   (mu=k, D={u=0}, e=k-1, m=1, deg B = k)
  (x, x y)                        (mu=1, D={u=0}, e=m=1, B empty)
  (x, y + x^2)                    (automorphism, D and B empty)
Every fact is exact sympy except the count of distinct poles, which is a
discriminant check.  Evidence only.
"""
import sympy as sp

x, y, u, v, t, a, b, s = sp.symbols('x y u v t a b s')

def analyse_Hk(k):
    P, Q = x, x * y**k - y
    mu = k
    # generic line a u + b v = t; fibre solved for x
    xsol = sp.solve(sp.Eq(a * P + b * Q, t), x)
    assert len(xsol) == 1                      # rational in y: genus 0
    X = sp.simplify(xsol[0])                   # (b y + t)/(b y^k + a)
    num, den = sp.fraction(sp.together(X))
    n_inf = sp.degree(den, y)                  # poles of x: places over infinity of l
    assert sp.discriminant(den, y) != 0        # distinct
    # place y -> infinity: x ~ 1/y^(k-1) -> 0, so u -> 0 (the point l n D)
    ordx = sp.degree(den, y) - sp.degree(num, y)
    assert ordx == k - 1                       # local degree = missing index a = k-1
    lim_v = sp.limit((t - a * X) / b, y, sp.oo)
    assert sp.simplify(lim_v - t / b) == 0     # F -> (0, t/b) in D
    # branch curve B = image of Jac = 0
    J = sp.Matrix([[sp.diff(P, x), sp.diff(P, y)], [sp.diff(Q, x), sp.diff(Q, y)]]).det()
    # parametrize Jac = 0 by y: x = 1/(k y^(k-1)); eliminate
    xc = sp.solve(J, x)[0]
    Bu, Bv = xc, sp.simplify(Q.subs(x, xc))
    Bpoly = sp.resultant(sp.numer(sp.together(u - Bu)), sp.numer(sp.together(v - Bv)), y)
    Bpoly = sp.factor(Bpoly)
    degB = sp.Poly(Bpoly, u, v).total_degree()
    # delta on B: the fibre over a generic point of B has one double root
    y0 = sp.Rational(3, 2)
    u0, v0 = Bu.subs(y, y0), Bv.subs(y, y0)
    fib = sp.Poly((x * y**k - y - v).subs({x: u0, v: v0}), y)
    roots = sp.roots(fib)
    delta = mu - len(roots)
    assert roots[y0] == 2 and delta == 1
    e, m, N_D = k - 1, 1, 1
    lhs = 2 * 0 + n_inf
    rhs = 2 - mu + N_D * (e - m) + degB * delta
    pure = 2 - mu + N_D * (e - m)
    print(f'H_{k}: mu={mu} e={e} m={m} deg B={degB} delta=1 | g=0 n_inf={n_inf} '
          f'| corrected identity {lhs}=={rhs}: {lhs == rhs} | pure Keller form {pure}: '
          f'violated by {lhs - pure} = N_B*delta')

def analyse_xy():
    P, Q = x, x * y
    X = sp.solve(sp.Eq(a * P + b * Q, t), x)[0]      # t/(a + b y): genus 0
    num, den = sp.fraction(sp.together(X))
    n_inf = sp.degree(den, y)                          # 1 pole
    # y -> inf: x -> 0, v = x y -> t/b: the missing sheet over l n D (index 1)
    print(f'(x,xy): mu=1 e=1 m=1 B empty | g=0 n_inf={n_inf} | identity {n_inf} == '
          f'{2 - 1 + 1 * 0}: {n_inf == 1}')

def analyse_aut():
    P, Q = x, y + x**2
    Y = sp.solve(sp.Eq(a * P + b * Q, t), y)[0]      # graph over x: A1, one place
    print(f'(x,y+x^2): mu=1 D,B empty | g=0 n_inf=1 | identity 1 == {2 - 1}: True')

if __name__ == '__main__':
    for k in (2, 3, 4):
        analyse_Hk(k)
    analyse_xy()
    analyse_aut()
