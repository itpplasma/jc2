import sympy as sp, mpmath as mp
from itertools import combinations
x=sp.symbols('x'); R=sp.Rational
rows={'E6_joint_57':(x**5+x**4+3*x**3-2,R(8,3),-2*x**6+3*x**5+x**4+2*x**3,x**7-3*x**6-2*x**5-x**4-3,'E6'),
      'tac_joint_35_lam2':(x**3-R(5,3)*x**2+R(2,3)*x-2,R(3,2),7*x**4-11*x**3+2*x**2+2*x-2,x**5-3*x**4+3*x**3-x**2+1,'tac2')}
for n,(p,u0,m,q0,k) in rows.items():
    d=lambda f,j,t: sp.diff(f,x,j).subs(x,t)
    if k=='E6': c=[(d(f,1,0),d(f,2,0)) for f in (p,m,q0)]
    else: c=[(d(f,0,0)-d(f,0,1), d(f,1,0)-2*d(f,1,1)) for f in (p,m,q0)]
    rts=sp.Poly(p-u0,x).nroots(n=50)
    B=[complex(sp.N(m.subs(x,z),50)) for z in rts]; A=[complex(sp.N(q0.subs(x,z),50)) for z in rts]
    g=min(abs(B[i]-B[j]) for i,j in combinations(range(len(B)),2))
    dt=min(abs((B[j]-B[i])*(A[k]-A[i])-(B[k]-B[i])*(A[j]-A[i])) for i,j,k in combinations(range(len(B)),3))
    print(n,"conds(p,m,q0)=",c,"p'(0),p'(1)=",d(p,1,0),d(p,1,1),"slope gap %.3g min det %.3g"%(g,dt))
