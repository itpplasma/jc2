import sympy as sp, sys
t,x,y=sp.symbols('t x y')
for line in open('pts.txt'):
    sv,mv,kv=[sp.Rational(v) for v in line.split()]
    P=t**4+(2*mv-2*sv**2)*t**2+4*sv*mv*t
    Q=t**6+(4*sv*mv-2*sv**3+kv/3)*t**3+(3*sv**2*mv-3*mv**2-sv*kv/2)*t**2+mv*kv*t
    F=sp.Poly(sp.resultant(P-x,Q-y,t),y); D=sp.Poly(sp.discriminant(F.as_expr(),y),x)
    nd=sp.Poly(sp.sqf_part(D.as_expr()),x).degree() if D.degree()>0 else 0
    print(line.strip(), "degD",D.degree(),"distinct",nd, "GOOD" if (D.degree()==15 and nd==7) else "BAD")
