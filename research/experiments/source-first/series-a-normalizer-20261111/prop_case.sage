# Proportional case of the cubic/quadratic problem on V_3: deg_r P = DA, deg_r Q = DB arbitrary bounds,
# general supports, membership conditions only.  Is J_{r,v}(P,Q) = kap (r v^4+v^2-1) solvable?
import sys, time
DA=int(sys.argv[1]); DB=int(sys.argv[2])
names=[]
def mk(pref, lo, hi):
    ns=['%s_%d'%(pref,k) for k in range(lo,hi+1)]; names.extend(ns); return (lo,ns)
specs={'A0':mk('a0',1,DA),'A1':mk('a1',0,DA),'A2':mk('a2',1,DA),'A3':mk('a3',1,DA),
       'B0':mk('b0',1,DB),'B1':mk('b1',1,DB),'B2':mk('b2',1,DB)}
names+=['kap','kinv']
S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict()
T.<r,v>=PolynomialRing(S,2)
def poly(key):
    lo,ns=specs[key]; return sum(g[n]*r^(lo+i) for i,n in enumerate(ns))
A0,A1,A2,A3,B0,B1,B2=[poly(k) for k in ['A0','A1','A2','A3','B0','B1','B2']]
P=A3*v^3+A2*v^2+A1*v+A0; Q=B2*v^2+B1*v+B0
J=P.derivative(r)*Q.derivative(v)-P.derivative(v)*Q.derivative(r)-g['kap']*(r*v^4+v^2-1)
eqs=list(J.coefficients())+[g['kap']*g['kinv']-1, g['a3_1']-g['a1_0']]
I=S.ideal(eqs); t0=time.time()
G=I.groebner_basis('libsingular:slimgb')
print('DA=%d DB=%d: %d unknowns, %d equations, unit ideal: %s  (%.1fs)'%(DA,DB,len(names),len(eqs),G==[S(1)],time.time()-t0))
if G!=[S(1)]: print(' dim',I.dimension()); [print('  ',x) for x in G[:20]]
