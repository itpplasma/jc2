# Reviewer oracle 1 (SymPy, independent of Singular/PARI): exact x-discriminant along each
# parametrisation, compared with the claimed factorisation, and an independent derivation of
# the exceptional t-set from pairwise root collisions / leading coefficient / content.
from sympy import symbols, Rational as Q, discriminant, expand, factor_list, Poly, roots, sqrt, together, cancel, simplify, resultant, factor, gcd
from itertools import combinations
t,x,y = symbols('t x y')
comps = {'mt': (-t**2-Q(4,3), t**3/2), 'n1': (-1-t**2, -t*(1+t**2)/2), 'n2': (-2-2*t**2, -t*(1+t**2))}
for nm,(b,e0) in comps.items():
    c1 = 1+Q(3,2)*b
    F = expand((y**2-x*(x+1)**2)*((y-e0)**2-(x-b)*(x-b+c1)**2))
    # disc via resultant of F and dF/dy (monic quartic: disc = Res(F,F_y) up to sign)
    D = expand(resultant(F, F.diff(y), y))
    fl = factor_list(D, x, t)
    lin = [(p,m) for p,m in fl[1] if Poly(p,x).degree()>0]
    cont = [(p,m) for p,m in fl[1] if Poly(p,x).degree()==0]
    print(nm, "deg_x D =", Poly(D,x).degree(), "x-factors:", [(str(p),m,Poly(p,x).degree()) for p,m in lin], "t-content:", cont)
    # roots r_i(t) of the linear factors
    rs = [(-Poly(p,x).coeff_monomial(1)/Poly(p,x).coeff_monomial(x), Poly(p,x).coeff_monomial(x)) for p,m in lin]
    bad = 1
    for p,m in cont: bad *= p
    for r,l in rs: bad *= l
    for (r1,_),(r2,_) in combinations(rs,2): bad *= together(r1-r2).as_numer_denom()[0]
    bf = factor_list(bad, t)[1]
    print("   exceptional t-factors:", sorted({str(Poly(p,t).monic().as_expr()) for p,m in bf}))
