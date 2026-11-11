# Independent brute-force check of the Newton-polygon step and of the whole reduction for R=3:
# general supports (all A_i of degree <= DA=(3R-1)/2, all B_j of degree <= DB=R), membership
# conditions imposed, no use of A3=a r, B2=b r.  Expected: the ideal is the unit ideal.
import sys
R = int(sys.argv[1]); DA=(3*R-1)//2; DB=R
names=[]
def mk(pref, lo, hi):
    ns=['%s_%d'%(pref,k) for k in range(lo,hi+1)]; names.extend(ns); return (lo,ns)
specs={'A0':mk('a0',1,DA),'A1':mk('a1',0,DA),'A2':mk('a2',0,DA),'A3':mk('a3',0,DA),
       'B0':mk('b0',1,DB),'B1':mk('b1',0,DB),'B2':mk('b2',0,DB)}
names+=['kap','kinv']
S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict()
T.<r,v>=PolynomialRing(S,2)
def poly(key):
    lo,ns=specs[key]; return sum(g[n]*r^(lo+i) for i,n in enumerate(ns))
A0,A1,A2,A3,B0,B1,B2=[poly(k) for k in ['A0','A1','A2','A3','B0','B1','B2']]
P=A3*v^3+A2*v^2+A1*v+A0; Q=B2*v^2+B1*v+B0
J=P.derivative(r)*Q.derivative(v)-P.derivative(v)*Q.derivative(r)-g['kap']*(r*v^4+v^2-1)
eqs=list(J.coefficients())+[g['kap']*g['kinv']-1, g['a0_%d'%DA]-1, g['b0_%d'%DB]-1, g['a0_%d'%DB],
     g['a3_0'],g['a2_0'],g['b2_0'],g['b1_0'],g['a3_1']-g['a1_0']]
I=S.ideal(eqs)
print('R=%d: %d unknowns, %d equations, unit ideal: %s'%(R,len(names),len(eqs),1 in I))
