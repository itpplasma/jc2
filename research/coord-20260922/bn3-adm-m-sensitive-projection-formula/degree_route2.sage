# Route 2 (independent of Groebner): resultant in y over QQ, then count common roots.
R.<x,y>=QQ[]
B=x^3*y^2; W=x^2*y; S=x*(1-B)+W^3*(B-1)^2
P=S^2-y; Q=S^3+S-3/2*x*y
for (p0,q0) in [(17,-5),(2/3,7)]:
    f=P-p0; g=Q-q0
    res=f.resultant(g,y).univariate_polynomial()
    #lc=gcd(f.polynomial(y).leading_coefficient(), g.polynomial(y).leading_coefficient())
    cnt=0; details=[]
    for fac,e in res.factor():
        # count x-roots of fac with a common y-root: gcd of f,g over the number field
        if fac.degree()==0: continue
        if fac.degree()>1:
            K=NumberField(fac,'a'); xa=K.gen()
        else:
            K=QQ; xa=-fac[0]/fac[1]
        Ky=PolynomialRing(K,'Y')
        fy=Ky([c(xa) for c in f.polynomial(y).list()])
        gy=Ky([c(xa) for c in g.polynomial(y).list()])
        h=gcd(fy,gy); cnt+=fac.degree()*h.degree(); details.append((fac.degree(),e,h.degree()))
    print((p0,q0),'deg res',res.degree(),'factors (deg,mult,common y-roots)',details,'solutions',cnt)
