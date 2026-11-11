# Control: the pipeline must FIND a solution when one exists.
# In the ring A the pair  P = r v^3 + v,  Q = r v^2 - r  has Jacobian -(r v^4 + (1 - 3 r) v^2 - 1).
# So the reduced system with (II) replaced by  (II_c): 2 r U' - U + 3 r V + 6 r beta^2 + 1 = 3 c r
# (target r v^4 + (1 - c r... ) v^2 - 1, c = 1 the control, c = 0 the Keller case) has the solution
# U = V = 1, beta = 0 at c = 1.  Same code path as system.sage, parameter c.
import sys
def run(n, c):
    names=['be%d'%i for i in range(1,n+1)]+['u%d'%i for i in range(0,2*n+2)]+['v%d'%i for i in range(0,2*n+1)]
    S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict(); T.<r>=PolynomialRing(S)
    be=sum(g['be%d'%i]*r^i for i in range(1,n+1)); U=sum(g['u%d'%i]*r^i for i in range(0,2*n+2)); V=sum(g['v%d'%i]*r^i for i in range(0,2*n+1))
    e1=U*V-(1-be^2-r*be^4); e2=2*r*U.derivative()-U+3*r*V+6*r*be^2+1-3*c*r
    I=S.ideal(e1.coefficients()+e2.coefficients())
    unit = 1 in I
    print('n=%d c=%s: unit ideal=%s'%(n,c,unit), '' if unit else ' dim=%s, solutions contain U=V=1,beta=0: %s'%(I.dimension(), all(f.subs({g[k]:(1 if k in ('u0','v0') else 0) for k in names})==0 for f in I.gens())))
for n in (1,2):
    run(n,0); run(n,1)
# direct check of the control pair in two variables
R.<r,v>=QQ[]
P=r*v^3+v; Q=r*v^2-r
print('J(control) =', P.derivative(r)*Q.derivative(v)-P.derivative(v)*Q.derivative(r))
