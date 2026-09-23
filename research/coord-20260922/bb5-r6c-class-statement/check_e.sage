# (i) samples 1,2,-3 not in E; (ii) nu_1(a)=[t^-1]Q(w) along the family; (iii) E roots listing.
B = load("bad.sobj"); F10=B['F10']; A = F10.base_ring(); a = A.gen()
Epoly = F10.leading_coefficient()*B['dsc']*B['r1']*B['r2']
Erad = prod(f for f,m in Epoly.factor())
print("deg rad E:", Erad.degree(), " factors:", [(f.degree(),m) for f,m in Epoly.factor()])
for v in [1,2,-3]: print("E(",v,") =", Erad(v)!=0 and "nonzero" or "ZERO")
# nu_1: Laurent in u=1/t: w = t^2 (1+4u^3)^(1/2); Q(w)=w^7+a5 w^5+a3 w^3+a1 w
L.<u> = PowerSeriesRing(QQ['a'].fraction_field(), default_prec=40)
sq = (1+4*u^3).sqrt()
def wpow(k):  # coefficient series of w^k / t^(2k) as series in u
    return sq^k
a5 = -3*a/10; a1 = 70-6*a
# t^-1 coefficient of t^(2k)*S_k(u) is coefficient of u^(2k+1) in S_k
nu1 = A(0)+sum(c*wpow(k)[2*k+1] for k,c in [(7,1),(5,a5),(3,a),(1,a1)])
nu1=A(nu1.numerator())/A(nu1.denominator()) if hasattr(nu1,"numerator") else nu1; print("nu_1(a) =", nu1)
print("rational roots:", Erad.roots(QQ)); print("real roots (AA):", [RR(r) for r,_ in Erad.roots(AA)])
