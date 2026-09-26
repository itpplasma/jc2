# Jacobian-free identification of F_*v_D0 on the first-free carrier (control 1). Chart x=B/t^2, y=t^3/B,
# D0={t=0}, B=b fixed (several exact rationals). P,Q become exact Laurent polynomials in t; z=P/Q and
# lam=P^3/Q^2 as truncated power series. Greedy constant phi(z): coefficient must not depend on b.
from fractions import Fraction as Fr
import sympy as sp
x,y,t=sp.symbols('x y t')
Bx=x**3*y**2; W=x**2*y; S=sp.expand(x*(1-Bx)+W**3*(Bx-1)**2)
P=sp.expand(S**2-y); Q=sp.expand(S**3+S-sp.Rational(3,2)*x*y)
NT=30
def laurent(g,b):
    d={}
    for (i,j),c in sp.Poly(g,x,y).terms():
        e=-2*i+3*j; d[e]=d.get(e,Fr(0))+Fr(int(c.p),int(c.q))*Fr(b)**(i-j)
    d={e:c for e,c in d.items() if c!=0}; lo=min(d); return lo,[d.get(lo+k,Fr(0)) for k in range(NT)]
def mul(a,b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(NT)]
def inv(a):
    r=[Fr(0)]*NT; r[0]=1/a[0]
    for k in range(1,NT): r[k]=-sum(a[i]*r[k-i] for i in range(1,k+1))/a[0]
    return r
for b in [Fr(2),Fr(3),Fr(-5,7)]:
    lp,ps=laurent(P,b); lq,qs=laurent(Q,b)
    z=mul(ps,inv(qs)); oz=lp-lq            # z = t^oz * z
    lam=mul(mul(mul(ps,ps),ps),inv(mul(qs,qs))); ol=3*lp-2*lq
    print('b=',b,'ord P,Q',lp,lq,'ord z',oz,'ord lam',ol,'lam0',lam[0],'z lead',z[0])
    rem=lam[:]; rem[0]=Fr(0); out=[]
    for step in range(5):
        o=next((i for i in range(NT) if rem[i]!=0),None)
        if o is None or o%oz: out.append(('stop',o, rem[o] if o is not None else None)); break
        j=o//oz; zp=[Fr(1)]+[Fr(0)]*(NT-1)
        for _ in range(j): zp=mul(zp,z)
        c=rem[o]/zp[0]; out.append((o,'c%d'%j,c)); rem=[rem[i]-c*(zp[i-o] if i>=o else 0) for i in range(NT)]
    print('   greedy:',out)
