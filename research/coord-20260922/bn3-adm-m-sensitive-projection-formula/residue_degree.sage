# deg(F|D) for D=E (image E'_4) and D=D0 (image 3E'_3) on the first-free control (m=2).
# Chart t=xy, B=x^3y^2 (x=B/t^2, y=t^3/B). E: B=1+t*s. D0: B=b generic. Laurent series in t over QQ(s).
K=FractionField(PolynomialRing(QQ,'s')); s=K.gen()
L.<t>=LaurentSeriesRing(K,default_prec=16)
def PQ(B):
    x=B/t^2; y=t^3/B; W=x^2*y; S=x*(1-B)+W^3*(B-1)^2
    return S^2-y, S^3+S-3/2*x*y
def degr(f):
    f=K(f); return max(f.numerator().degree(),f.denominator().degree())
P,Q=PQ(1+t*s); z=P/Q; lam=P^3/Q^2
print('E: val P,Q,z',P.valuation(),Q.valuation(),z.valuation(),' lam0',lam[0])
r=lam-1+2*z^2
print('E: lam-1+2z^2 valuation',r.valuation(),' coeffs t^2..t^4',[r[k] for k in (2,3)])
c4=K(r[4]/z[1]^4); print('E: E4 coordinate',c4.factor(),' deg(F|E)=',degr(c4))
P,Q=PQ(K(s)); z=P/Q; lam=P^3/Q^2   # here s plays the D0 coordinate b
print('D0: val P,Q,z',P.valuation(),Q.valuation(),z.valuation(),' lam0',lam[0])
r=lam-1+2*z^2
print('D0: val(lam-1+2z^2)=',r.valuation(), ' z3=',z[3].factor())
c3=K(r[9]/z[3]^3); print('D0: E3 coordinate',c3.factor(),' deg(F|D0)=',degr(c3))
