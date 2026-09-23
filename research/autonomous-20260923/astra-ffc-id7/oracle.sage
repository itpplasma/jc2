"""Exact algebraic-parameter representative, one irreducible quadratic stratum."""
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
from sage.libs.gap.libgap import libgap as gap

tag=sys.argv[1]
R0.<z> = PolynomialRing(QQ)
if tag=='q1':
    polynomial=81*z^2-296*z+272
elif tag=='q2':
    polynomial=z^2-6*z+24
else:
    raise ValueError('tag must be q1 or q2')
roots=[a for a,mult in polynomial.roots(QQbar)]
c=next(a for a in roots if a.imag()>0)
K=QQbar
Rt.<t> = PolynomialRing(K)
p=t^4+(2*c-2)*t^2+4*c*t
q=t^6+(16-6*c)*t^3+(18*c-3*c^2-27)*t^2+(54*c-30*c^2)*t

# Source-first Groebner elimination, checked against the independent resultant.
R.<t0,x,y> = PolynomialRing(K,order='lex')
P=t0^4+(2*c-2)*t0^2+4*c*t0
Q=t0^6+(16-6*c)*t0^3+(18*c-3*c^2-27)*t0^2+(54*c-30*c^2)*t0
E=R.ideal([x-P,y-Q]).elimination_ideal([t0]).gens()
assert len(E)==1
S.<X,Y> = PolynomialRing(K)
phi=R.hom([R(0),S.gen(0),S.gen(1)],S)
F=S(phi(E[0]))
Rt2.<T> = PolynomialRing(S)
Pr=sum(S(p[i])*T^i for i in range(5))
Qr=sum(S(q[i])*T^i for i in range(7))
Fres=(Pr-X).resultant(Qr-Y)
quot,rem=Fres.quo_rem(F)
assert rem==0 and quot.total_degree()==0
print(tag,'exact c=',c,'minpoly=',c.minpoly(),flush=True)
print(tag,'implicit degrees=',F.degree(X),F.degree(Y),'scalar=',quot,flush=True)

Fs=S(F(X=X-K(2)/7*Y,Y=Y))
Gp=zvk.fundamental_group(Fs)
print('SECOND_PROJECTION',Gp,flush=True)
G=Gp.gap(); iso=gap.IsomorphismSimplifiedFpGroup(G)
print('SIMPLIFIED',gap.Image(iso),gap.RelatorsOfFpGroup(gap.Image(iso)),flush=True)
save(Gp, 'oracle-group')
L=gap.LowIndexSubgroupsFpGroup(G,5)
print('COUNTS5',[sum(int(G.Index(H))==n for H in L) for n in range(1,6)],flush=True)
