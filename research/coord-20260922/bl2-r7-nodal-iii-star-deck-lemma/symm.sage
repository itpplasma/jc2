# Affine symmetries of nodal III* (al=1 after scaling). C1=(t^2,t^3+t), C2=(t^2+b,t^3+c1 t+e0), c1=1+3b/2.
# A fixes the unique common end [0:1:0], so A=(a x+p, d x+g y+q), a*g!=0. Primary decomposition of the conditions.
R.<z,a,g,p,d,q,b,e0,t,x,y>=PolynomialRing(QQ,order='degrevlex')
c1=1+3*b/2
f1=y^2-x*(x+1)^2; f2=(y-e0)^2-(x-b)*(x-b+c1)^2
print("C2 param check:", f2.subs(x=t^2+b,y=t^3+c1*t+e0))
P1=(t^2,t^3+t); P2=(t^2+b,t^3+c1*t+e0)
def cond(F,P):
    h=F.subs(x=a*P[0]+p,y=d*P[0]+g*P[1]+q)
    return [c for c in h.polynomial(t).coefficients()]
S=PolynomialRing(QQ,'z,a,g,p,d,q,b,e0')
for name,C in [("swap",cond(f2,P1)+cond(f1,P2)),("preserve",cond(f1,P1)+cond(f2,P2))]:
    I=S.ideal([S(c) for c in C]+[S(z*a*g-1)])
    print(name,":")
    for P in I.primary_decomposition():
        print("   ",P.radical().gens())
