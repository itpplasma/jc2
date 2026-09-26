# Exact bad locus from the trace-Hankel D (c1): factors lin, quad, cub have constant
# leading coefficients (1,1,9), so disc/res specialise at every (s,m) with s*m != 0.
R.<s,m,x> = PolynomialRing(QQ)
D = load('D_trace.sobj')
fs = {f.degree(x): f for f, e in D.factor() if f.degree(x) > 0}
lin, quad, cub = [fs[d].polynomial(x) for d in (1, 2, 3)]
print("lc", lin.leading_coefficient(), quad.leading_coefficient(), cub.leading_coefficient())
B = quad.discriminant() * cub.discriminant() * lin.resultant(quad) * lin.resultant(cub) * quad.resultant(cub)
print("bad-locus factors:", sorted(set(str(f) for f, e in R(B).factor())))
# weighted homogeneity (s,m,k,t) -> (l s, l^2 m, l^3 k, l t) scales p by l^4, q by l^6
L.<l> = QQ[]; RR.<S,Mv,tt> = L[]
kk = 6*S*(S^2+Mv)
pp = lambda s_, m_, t_: t_^4 + (2*m_-2*s_^2)*t_^2 + 4*s_*m_*t_
qq = lambda s_, m_, t_: t_^6 + (4*s_*m_-2*s_^3+2*s_*(s_^2+m_))*t_^3 + (3*s_^2*m_-3*m_^2-3*s_^2*(s_^2+m_))*t_^2 + 6*m_*s_*(s_^2+m_)*t_
print("scaling p:", pp(l*S, l^2*Mv, l*tt) == l^4*pp(S, Mv, tt), " q:", qq(l*S, l^2*Mv, l*tt) == l^6*qq(S, Mv, tt))
