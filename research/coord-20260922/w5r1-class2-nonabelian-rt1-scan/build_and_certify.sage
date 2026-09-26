# Curve: p(t)=t^4+t^2, q(t)=t^5-2t^3+t^2+t.  Tacnode at t=1,-1 (both map to (2,1)),
# tangent slope 1/3 there; plus a Galois orbit of 4 conjugate ordinary nodes
# (irreducible quartic in X, colength-1 each -> delta=1 each), total delta=6
# = (deg-1)(deg-2)/2 for the degree-5 implicit curve, confirming rationality
# and that these are ALL the singularities (no missing component).
S.<t> = QQ[]
p = t^4 + t^2
q = t^5 - 2*t^3 + t^2 + t
print("p=",p," q=",q)
print("tacnode check: p(1)=",p(1),"p(-1)=",p(-1),"q(1)=",q(1),"q(-1)=",q(-1))
dp=p.derivative(); dq=q.derivative()
print("tangent slopes: q'(1)/p'(1)=",dq(1)/dp(1)," q'(-1)/p'(-1)=",dq(-1)/dp(-1))
Rxy.<X,Y> = PolynomialRing(QQ,2)
Rt.<t> = PolynomialRing(Rxy)
F = (t^4+t^2-X).resultant(t^5-2*t^3+t^2+t-Y)
print("implicit F, degree", F.degree(), ":", F)
I = Rxy.ideal([F, F.derivative(X), F.derivative(Y)])
PD = I.primary_decomposition()
print("num primary singular components:", len(PD))
for c in PD:
    print(" colength", c.vector_space_dimension(), c)
