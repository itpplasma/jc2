"""Exact actual-source complement groups, built by elimination and resultant."""
import sys, time
from sage.schemes.curves import zariski_vankampen as zvk
from sage.libs.gap.libgap import libgap as gap

tag=sys.argv[1]
c=QQ(sys.argv[2])
alphas=[QQ(a) for a in (sys.argv[3:5] if len(sys.argv)>4 else ['0','1/3'])]
K=QQ
Rt.<t> = PolynomialRing(K)
p=t^4+(2*c-2)*t^2+4*c*t
q=t^6+(16-6*c)*t^3+(18*c-3*c^2-27)*t^2+(54*c-30*c^2)*t

# Independent implicitizations of the original polynomial image.
R.<t0,x,y> = PolynomialRing(K,order='lex')
P=t0^4+(2*c-2)*t0^2+4*c*t0
Q=t0^6+(16-6*c)*t0^3+(18*c-3*c^2-27)*t0^2+(54*c-30*c^2)*t0
E=R.ideal([x-P,y-Q]).elimination_ideal([t0]).gens()
assert len(E)==1
S.<X,Y> = PolynomialRing(K)
F=S(str(E[0]).replace('x','X').replace('y','Y'))
Rt2.<T> = PolynomialRing(S)
Pr=sum(S(p[i])*T^i for i in range(5))
Qr=sum(S(q[i])*T^i for i in range(7))
Fres=(Pr-X).resultant(Qr-Y)
quot,rem=Fres.quo_rem(F)
assert rem==0 and quot.total_degree()==0
assert F.is_squarefree() and len(F.factor())==1
print(tag,'source p=',p,flush=True)
print(tag,'source q=',q,flush=True)
print(tag,'implicit degrees=',F.degree(X),F.degree(Y),'Groebner/resultant scalar=',quot,flush=True)

for alpha in alphas:
    Fs=S(F(X=X+alpha*Y,Y=Y))
    t0=time.time()
    Gp=zvk.fundamental_group(Fs)
    G=Gp.gap()
    rels=[str(r) for r in Gp.relations()]
    print(tag,'projection alpha=',alpha,'seconds=',round(time.time()-t0,2),
          'gens=',Gp.ngens(),'rels=',len(rels),'abinv=',list(G.AbelianInvariants()),flush=True)
    print(tag,'presentation',alpha,rels,flush=True)
    # Independent degree-nine subgroup and peripheral-cycle oracle.
    if alpha == 0:
        L=G.LowIndexSubgroupsFpGroup(9)
        prof=[sum(1 for H in L if int(G.Index(H))==n) for n in range(1,10)]
        ix9=[H for H in L if int(G.Index(H))==9]
        print(tag,'GAP low-index classes 1..9=',prof,flush=True)
        allowed=[sorted([1]*5+[2,2]),sorted([1]*6+[3])]
        compatible=[]
        for i,H in enumerate(ix9):
            act=gap.FactorCosetAction(G,H)
            gens=list(gap.GeneratorsOfGroup(G))
            perms=[gap.Image(act,g) for g in gens]
            points=gap.eval('[1..9]')
            cycles=[[int(v) for v in gap.CycleLengths(perm,points)] for perm in perms]
            ct=[str(cyc) for cyc in cycles]
            permstr=[str(perm) for perm in perms]
            img=gap.Image(act)
            if all(sorted(cyc) in allowed for cyc in cycles):
                compatible.append(i)
            print(tag,'index9-class',i,'image-size',int(gap.Size(img)),
                  'nilpotent',bool(gap.IsNilpotent(img)),
                  'generator-cycle-lengths',ct,'permutations',permstr,flush=True)
        print(tag,'actual-source-compatible index9 classes=',compatible,flush=True)
