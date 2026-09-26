A.<z> = QQ[]; mp=z^4 - 3305620/81001*z^3 + 50314300/81001*z^2 - 338142000/81001*z + 846810000/81001
K.<a> = NumberField(mp); P.<x,y,T> = K[]
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*a/10)*(T^10+10*T^7+30*T^4+20*T) + a*(T^6+6*T^3+6) + (70-6*a)*T^2
F = (T^4+4*T-x).resultant(q-y, T); R2.<x,y>=K[]; F=R2(F)
for f,m in F.discriminant(y).factor():
    if f.degree()==1 and m in (3,7):
        x0 = -f.constant_coefficient()/f.monomial_coefficient(x)
        Fy = F.subs(x=x0).univariate_polynomial()
        print("mult",m,"x0 minpoly deg",x0.minpoly().degree()," fibre factor pattern",[(g.degree(),e) for g,e in Fy.factor()])
