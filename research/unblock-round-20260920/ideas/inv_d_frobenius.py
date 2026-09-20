import sympy as sp
x,y = sp.symbols('x y')

def frob_matrix(P,Q,p):
    """B=F_p[x,y] is free of rank p^2 over B^p=F_p[x^p,y^p] with basis x^a y^b.
    Return det of the p^2 x p^2 matrix expressing P^i Q^j (i,j<p) in that basis."""
    basis=[(a,b) for a in range(p) for b in range(p)]
    rows=[]
    for i in range(p):
        for j in range(p):
            e=sp.Poly(sp.expand(P**i*Q**j),x,y,modulus=p)
            coeffs={bb:0 for bb in basis}
            for (dx,dy),c in e.terms():
                key=(dx%p,dy%p)
                coeffs[key]+= int(c)*x**(dx-dx%p)*y**(dy-dy%p)
            rows.append([sp.expand(coeffs[bb]) for bb in basis])
    M=sp.Matrix(rows)
    d=sp.expand(M.det())
    return sp.Poly(d,x,y,modulus=p).as_expr() if d!=0 else 0

tests=[("KELLER shear  P=x+y^2,Q=y", x+y**2, y, 3),
       ("KELLER shear  P=x+y^2,Q=y", x+y**2, y, 5),
       ("KELLER P=x+y^3,Q=y",        x+y**3, y, 5),
       ("NON-KELLER P=x,Q=y^2",      x,      y**2, 3),
       ("NON-KELLER P=x,Q=x*y^2+y",  x,      x*y**2+y, 3),
       ("J=0  P=(x+y)^2,Q=(x+y)^3", (x+y)**2,(x+y)**3, 3)]
for name,P,Q,p in tests:
    d=frob_matrix(P,Q,p)
    print("p=%d  %-28s  J=%s   det=%s" % (p,name, sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)), d))
