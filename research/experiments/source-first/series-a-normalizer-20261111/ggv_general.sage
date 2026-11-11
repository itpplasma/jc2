# Replication of the low-degree computations reported in GGV 2013, section 3.5, in the general normal form:
#   P = x^3 y + x^2 p2 + x p1 + p0,  Q = x^2 y + x q1 + q0,   p_i, q_i in QQ[y],
#   [P,Q] = x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0,  all mu_i unknown.
# y-degrees: q1, p2 <= n+1; p1, q0 <= 2n+1; p0 <= 3n+1.  Question: is there a solution with mu0 != 0?
import sys, time
n=int(sys.argv[1])
names=[]
def mk(pref,lo,hi):
    ns=['%s_%d'%(pref,k) for k in range(lo,hi+1)]; names.extend(ns); return (lo,ns)
specs={'p2':mk('p2',0,n+1),'p1':mk('p1',0,2*n+1),'p0':mk('p0',1,3*n+1),'q1':mk('q1',0,n+1),'q0':mk('q0',1,2*n+1)}
names+=['mu0','mu1','mu2','mu3','inv']
S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict()
T.<x,y>=PolynomialRing(S,2)
def poly(k):
    lo,ns=specs[k]; return sum(g[m]*y^(lo+i) for i,m in enumerate(ns))
p2,p1,p0,q1,q0=[poly(k) for k in ['p2','p1','p0','q1','q0']]
P=x^3*y+x^2*p2+x*p1+p0; Q=x^2*y+x*q1+q0
J=P.derivative(x)*Q.derivative(y)-P.derivative(y)*Q.derivative(x)-(x^4*y+g['mu3']*x^3+g['mu2']*x^2+g['mu1']*x+g['mu0'])
eqs=list(J.coefficients())
t0=time.time()
I0=S.ideal(eqs+[g['mu0']*g['inv']-1])
G=I0.groebner_basis('libsingular:slimgb')
print('n=%d: %d unknowns; solutions with mu0 != 0 exist: %s  (%.1fs)'%(n,len(names),G!=[S(1)],time.time()-t0)); sys.stdout.flush()
# what the dictionary predicts for any solution: mu0*mu3 + mu1*mu2 = 0 need not hold when mu0 = 0; record the mu-ideal
if len(sys.argv)<3: sys.exit(0)
I1=S.ideal(eqs+[g['inv']])
E=I1.elimination_ideal([g[m] for m in names if not m.startswith('mu')])
print('   conditions on (mu0..mu3) for all solutions:',[str(h) for h in E.gens()][:6])
