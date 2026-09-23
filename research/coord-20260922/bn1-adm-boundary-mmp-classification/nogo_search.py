# Search for (P,Q) on the SAME non-admissible E of the section-5 control
# (x=B/t^2, y=t^3/B, B=1+ts, E={t=0}, M: s=tw) with (V) at E and M:
# v_E(J)=0 (hence v_M(J)>=0), keeping P=S^2-y, Q=S^3+S+c, c unknown linear.
# J_xy = -B*J_ts/t (exact: J_ts(x,y)=-t/B). Condition: t-order(J_ts)>=1.
import sympy as sp, itertools, sys
t,s=sp.symbols('t s'); NT=14
Binv=sum((-t*s)**k for k in range(NT))
def Bp(n): return (1+t*s)**n if n>=0 else Binv**(-n)
def mono(i,j): return Bp(i-j)*t**(3*j-2*i)
B=1+t*s; sig=-B*s+B**3*s**2; S=sig/t
X=B/t**2; Y=t**3*Binv
P=sp.expand(S**2-Y)
def Jts(f,g): return sp.expand(sp.diff(f,t)*sp.diff(g,s)-sp.diff(f,s)*sp.diff(g,t))
def low(e,kmax=0,kmin=-12):   # coefficients of t^k, kmin<=k<=kmax, as polys in s
    e=sp.expand(e); return {k:sp.expand(e.coeff(t,k)) for k in range(kmin,kmax+1)}
mons=[(i,j) for i in range(0,7) for j in range(0,7) if 0<=3*j-2*i<=int(sys.argv[1]) and i+j>0]
Q0=sp.expand(S**3+S)
base=low(Jts(P,Q0),1)
cols=[low(Jts(P,sp.expand(mono(i,j))),1) for (i,j) in mons]
g=sp.symbols('g0:%d'%len(mons))
eqs=[]
for k in range(-12,1):
    expr=sp.expand(base[k]+sum(gi*c[k] for gi,c in zip(g,cols)))
    eqs+= [c for c in sp.Poly(expr,s).coeffs()] if expr!=0 else []
sol=sp.solve(eqs,g,dict=True)
print('monomials',mons); print('solutions',sol)
for so in sol:
    J1=sp.factor(sp.expand(base[1]+sum(so.get(gi,gi)*c[1] for gi,c in zip(g,cols))))
    print('J_ts t^1 coeff (=-J|_E up to sign):',J1)
