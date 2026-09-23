# Reviewer oracle 1b: number of distinct image points of the off-diagonal double-point pairs of Q_d
# (d image points with 2d ordered pairs and all pairs transversal => d ordinary nodes, no triple point).
K = GF(32003)
for d in range(2, 8):
    R.<t,s,U,V> = PolynomialRing(K, order='lex')
    p = lambda x: x^(d+1); q = lambda x: x^d*(x^2 + 1)
    A = R((p(t) - p(s)) / (t - s)); B = R((q(t) - q(s)) / (t - s))
    I = R.ideal([A, B, U - p(t), V - q(t)]).saturation(R.ideal([t - s]))[0].saturation(R.ideal([t*s]))[0]
    J = I.elimination_ideal([t, s]).radical()
    S2.<UU,VV> = K[]
    Jp = S2.ideal([S2(g.subs({t: 0, s: 0}).subs({U: UU, V: VV}) if False else g(0, 0, UU, VV)) for g in J.gens()])
    print('Q d=%d distinct node images' % d, Jp.vector_space_dimension())
