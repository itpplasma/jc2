# Exact check of Lemma P count: total Milnor number of f off C equals sum(r_p-1),
# and on C equals sum mu_p (so total = 2g = 2 sum delta_p).
R.<x,y> = QQ[]
S.<t> = QQ[]
def curve(p,q):
    T.<tt,X,Y> = QQ[]
    f = (p(tt)-X).resultant(q(tt)-Y, tt)
    return R(f.subs(X=x,Y=y).polynomial(tt) if False else f.subs({X:x,Y:y}).subs(tt=0))
def fpoly(p,q):
    T.<tt,X,Y> = QQ[]
    f = (p.change_ring(T)(tt)-X).resultant(q.change_ring(T)(tt)-Y, tt)
    return R(f.subs({X:x,Y:y}))
cases = {'B4': (t^3-3*t, t^4-2*t^2), 'VT': (t^3-3*t, 3*t^4-17/3*t^3+3*t^2-t)}
for name,(p,q) in cases.items():
    f = fpoly(p,q)
    J = R.ideal([f.derivative(x), f.derivative(y)])
    tot = J.vector_space_dimension()          # total Milnor number (affine, finite)
    Jon = J + R.ideal([f])
    # Milnor number on C: saturate? use localization-free count: dim of J restricted to
    # the primary components meeting f=0
    on = sum(Q.vector_space_dimension() for Q in J.primary_decomposition() if f in Q.radical())
    off = tot - on
    # branches: count singular points and branches via parametrization pairs
    print(name, 'deg f', f.degree(), 'mu_total', tot, 'mu_on_C', on, 'mu_off_C', off)
    print('  off-C crit values:', [Q.radical().elimination_ideal([x]).gens() for Q in J.primary_decomposition() if f not in Q.radical()])
