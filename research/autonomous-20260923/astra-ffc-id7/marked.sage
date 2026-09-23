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

from sage.schemes.curves.zariski_vankampen import braid_monodromy, conjugate_positive_form
bm, _, _, n = braid_monodromy(F)
FG=FreeGroup(n)
rels=[]; events=[]
for j,b in enumerate(bm):
    for a in FG.gens():
        r=(a*b)*a^-1
        if r!=FG.one(): rels.append(r)
    for alpha,gl in conjugate_positive_form(b):
        gamma=prod(gl) if gl else b.parent().one()
        word=list(alpha.Tietze())
        strands=sorted(set([abs(a)-1 for a in word]+[abs(a) for a in word]))
        gs=[FG.gen(i)*gamma^-1 for i in strands]
        events.append((j,word,gs))
print('BRAIDS', [list(b.Tietze()) for b in bm],flush=True)
print('EVENTS',events,flush=True)
def gw(w):
    return '*'.join('g[%d]'%a if a>0 else 'g[%d]^-1'%(-a) for a in w.Tietze()) or 'One(F)'
with open('q1-marked.g','w') as f:
    f.write('F:=FreeGroup(%d);;g:=GeneratorsOfGroup(F);;\n'%n)
    f.write('G:=F/[%s];;\n'%','.join(gw(r) for r in rels))
    f.write('EVTS:=[%s];;\n'%','.join('[%d,%s,[%s]]'%(j,str(w),','.join(gw(a) for a in gs)) for j,w,gs in events))
print('DONE',flush=True)
