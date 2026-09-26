# Reviewer oracle 1 (parametric, no implicit equation, no Hessian):
# singular parameters = common roots of p',q'; double points = off-diagonal solutions of
# (p(t)-p(s))/(t-s) = (q(t)-q(s))/(t-s) = 0, saturated by (t-s) and s*t; transversality via
# p'(t)q'(s)-q'(t)p'(s); vertical (u) singular-fibre count for the IPWS vertical Lemma L.
import sys
P = int(sys.argv[1]) if len(sys.argv) > 1 else 32003
K = GF(P)
def study(pt, qt, label):
    R.<t,s> = K[]
    p = pt(t); q = qt(t); ps = pt(s); qs = qt(s)
    A = R((p - ps) / (t - s)) if True else None
    B = R((q - qs) / (t - s))
    I = R.ideal([A, B]).saturation(R.ideal([t - s]))[0].saturation(R.ideal([t*s]))[0]
    Ir = I.radical()
    n_ord = Ir.vector_space_dimension()                      # ordered off-diagonal pairs (over K-bar)
    mult_ok = (I.vector_space_dimension() == n_ord)          # reduced scheme
    T = p.derivative(t)*qs.derivative(s) - p.derivative(t).subs({t:s})*0 + 0
    tr = p.derivative(t)*qs.derivative(s) - q.derivative(t)*ps.derivative(s)
    nontr = (Ir + R.ideal([tr])).vector_space_dimension()
    # triple points: t,s,w pairwise distinct with same image -> would give (t,s),(t,w) both solutions
    S1.<x> = K[]
    g = gcd(S1(pt(x)).derivative(), S1(qt(x)).derivative())
    # vertical singular fibres: u-values of nodes, critical values of p, all distinct?
    J = Ir.elimination_ideal([s])                             # t-coordinates of double-point parameters
    Rt.<z> = K[]
    tpoly = Rt(J.gens()[0].subs({t: z, s: 0}))
    upoly_nodes = tpoly.resultant(Rt(pt(x).subs({x: z})) - Rt.gen()*0, ) if False else None
    RU.<U,Z> = K[]
    un = RU(tpoly.subs({z: Z})).resultant(U - RU(pt(x).subs({x: Z})) if False else U - pt(Z), Z)
    uc = RU(S1(pt(x)).derivative().subs({x: Z})).resultant(U - pt(Z), Z)
    KU = PolynomialRing(K,'U'); un1 = KU(un.univariate_polynomial()) if un.degree() > 0 else KU(1); uc1 = KU(uc.univariate_polynomial()) if uc.degree() > 0 else KU(1)
    extra0 = gcd(S1(pt(x)), S1(qt(x))) // x^gcd(S1(pt(x)), S1(qt(x))).valuation(x)   # other parameters mapping to the origin
    nodes_u = un1.radical().degree(); crit_u = uc1.radical().degree()
    allu = (un1 * uc1).radical().degree()
    print(label, '| gcd(p\',q\') =', g.factor(), '| ordered dbl pairs', n_ord, 'reduced', mult_ok,
          '| non-transversal', nontr, '| node u-values', nodes_u, 'crit u-values', crit_u,
          'distinct total', allu, '| extra params at origin', extra0.degree())
for d in range(2, 8):
    for (a, b) in [(2, 1), (7, -3), (K.random_element(), K.random_element())]:
        a = K(a); b = K(b)
        study(lambda x: x^d*(x + a), lambda x: x^(d+1)*(x + b), 'P d=%d a=%s b=%s' % (d, a, b))
    study(lambda x: x^(d+1), lambda x: x^d*(x^2 + 1), 'Q d=%d' % d)
    aa = K((d+1)^2); bb = K(d*(d+2))
    study(lambda x: x^d*(x + aa), lambda x: x^(d+1)*(x + bb), 'P d=%d graph-dual ratio' % d)
    study(lambda x: x^d*(x + 3), lambda x: x^(d+1)*(x + 3), 'P d=%d a=b' % d)
