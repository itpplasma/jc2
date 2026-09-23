# Sage oracle (independent code path: random rational specializations, Sage factor/resultant, ZvK if available)
set_random_seed(20260923)
def ok(n,c): print(('PASS ' if c else 'FAIL ')+n)
for trial in range(3):
    eta = QQ.random_element(num_bound=9,den_bound=5)
    while eta == 0: eta = QQ.random_element(num_bound=9,den_bound=5)
    lam = QQ.random_element(num_bound=9,den_bound=5) or 1
    R.<f,u,x,y,t> = QQ[]
    g = y^2 - x*(x+eta)^2
    ok('S1[%d] g(gamma)=0'%trial, g(x=u^2,y=u^3+eta*u)==0)
    h = x*(x+eta)^2 + t
    D = h.resultant(h.derivative(x), x)
    ok('S2[%d] critical values {0,4eta^3/27}'%trial, set(r for r,_ in D.univariate_polynomial().roots(QQ))=={0,4*eta^3/27})
    t1 = 4*eta^3/27
    for tv in (0,t1):
        ok('S3[%d] g-%s irreducible over QQ (absolute: cubic has a simple root)'%(trial,tv), len((g-tv).factor())==1)
    # model (a') on C x C*: work in Laurent ring via fraction field
    K = FractionField(PolynomialRing(QQ,'f,u')); F_,U_ = K.gens()
    P = U_^2; Q = U_^3+eta*U_+lam*F_/U_
    J = P.derivative(F_)*Q.derivative(U_)-P.derivative(U_)*Q.derivative(F_)
    ok('S4[%d] (a\') J=-2lam'%trial, J == -2*lam)
    G = Q^2 - P*(P+eta)^2
    ok('S4b[%d] (a\') H=G/f not polynomial'%trial, (G/F_).denominator() != 1)
    # fold control
    PS = u^2+f; QS = u^3+(eta+3*f/2)*u
    JS = PS.derivative(f)*QS.derivative(u)-PS.derivative(u)*QS.derivative(f)
    ok('S5[%d] fold J = eta+3f/2'%trial, JS == eta+3*f/2)
    GS = g(x=PS,y=QS)
    ok('S5b[%d] f | g o F_S, H_S(0,u)=-eta(u^2+eta)'%trial, GS % f == 0 and (GS//f)(f=0) == -eta*(u^2+eta))
# Zariski-van Kampen for the two rational fibres at a sample eta, if sirocco is present
try:
    from sage.schemes.curves.zariski_vankampen import fundamental_group
    S.<X,Y> = QQ[]
    for tv in (0, 4*8/27):
        G0 = fundamental_group(Y^2 - X*(X+2)^2 - tv, projective=False)
        ab = G0.abelian_invariants(); sim = G0.simplified()
        ok('S6 pi1(C^2 - {g=%s}), eta=2: ngens=%d rels=%s abel=%s'%(tv, sim.ngens(), sim.relations(), ab), sim.ngens()==1 and len(sim.relations())==0)
except Exception as e:
    print('SKIP S6 ZvK unavailable:', type(e).__name__, str(e)[:120])
