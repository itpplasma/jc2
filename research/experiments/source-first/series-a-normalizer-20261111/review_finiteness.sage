# Independent review, S7 repair 1: spot check of the finiteness lemma.
# Lemma: P = a r v^3 + A2 v^2 + A1 v + A0, Q = b r v^2 + B1 v + B0 with a, b != 0,
# A2(0) = B1(0) = 0, A1(0) = a, supports under the edges (1,3)-(3n+1,0) and (1,2)-(2n+1,0), n >= 1,
# the monomial r^(2n+1) present in Q, and coprime edge forms.  Then the four generators
# r, r v, r v^2, X = r v^3 + v of A are integral over C[P,Q].
# The lemma does not use the Jacobian, so it can be tested on arbitrary such pairs.  For each
# generator g the minimal polynomial over C(P,Q) is the irreducible factor of an iterated
# resultant that vanishes on the graph (tested at two rational points); g is integral iff it
# is monic in T.  Negative controls violate one hypothesis each.
# Run: sage review_finiteness.sage
R.<r,v,T,p0,q0> = PolynomialRing(QQ)
pts = [(QQ(3)/7, QQ(-5)/3), (QQ(-2)/5, QQ(7)/4)]
def minpoly(P, Q, gen):
    if gen == r:
        H = (P - p0).resultant(Q - q0, v).subs({r: T})
    else:
        f1 = (P - p0).resultant(T - gen, v); f2 = (Q - q0).resultant(T - gen, v)
        while f1 % r == 0: f1 = f1 // r
        while f2 % r == 0: f2 = f2 // r
        H = f1.resultant(f2, r)
    assert H != 0
    good = [f for f, m in H.factor() if all(
        f.subs({T: gen.subs({r: a_, v: b_}), p0: P.subs({r: a_, v: b_}), q0: Q.subs({r: a_, v: b_})}) == 0 for a_, b_ in pts)]
    assert len(good) == 1
    g = good[0].polynomial(T)
    return g.degree(), g.leading_coefficient().is_constant()
def check(P, Q, label, expect):
    res = [(name,) + minpoly(P, Q, gen) for name, gen in (('r', r), ('r v', r*v), ('r v^2', r*v^2), ('X', r*v^3 + v))]
    ok = all(m for _, _, m in res)
    print('%s\n   %s\n   all four integral: %s (expected %s)%s' % (
        label, ', '.join('%s: degree %d, monic %s' % x for x in res), ok, expect, '' if ok == expect else '  <-- MISMATCH'), flush=True)
check(r*v^3 + v + r^4, r*v^2 + r^3,
      'n=1: P = r v^3 + v + r^4, Q = r v^2 + r^3 (edge forms th^3 + 1, th^2 + 1)', True)
check(r*v^3 + 2*r^2*v^2 + (1 + r - 3*r^3)*v + r^4 + r, r*v^2 + 5*r^2*v + r^3 - r,
      'n=1 with lower terms: A2 = 2 r^2, A1 = 1 + r - 3 r^3, B1 = 5 r^2 (edge forms th^3 + 2 th^2 - 3 th + 1, th^2 + 5 th + 1)', True)
check(r*v^3 + v + r^7 + r^3*v^2, r*v^2 + r^5 - 2*r^3*v,
      'n=2: P = r v^3 + r^3 v^2 + v + r^7, Q = r v^2 - 2 r^3 v + r^5 (edge forms th^3 + th^2 + 1, (th - 1)^2)', True)
check(r*v^3 + v + r^4, r*v^2 - r^3,
      'negative control: common root th = -1 of the edge forms th^3 + 1, th^2 - 1', False)
check(r*v^3 + v + r^4, r*v^2 + r^2*v,
      'negative control: no monomial r^3 in Q', False)
check(r*v^3 + v, r*v^2,
      'negative control: P = r v^3 + v, Q = r v^2 (the consistent control of S6)', False)
