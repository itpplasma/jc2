#!/usr/bin/env python3
"""Universal symbolic operator identities with independent Keller controls."""
import sympy as s
x,v,t=s.symbols('x v t')
k,ell=s.symbols('k ell',positive=True,integer=True)
lam,rho,kap,b,eps=s.symbols('lambda rho kappa b epsilon',nonzero=True)
n=3*ell; B=k*(n-2)+1
A=k*(t-1)**2*(t+2)
def zero(f):
    assert s.simplify(f)==0, f
# Exact formal coordinate identity before series-order arguments.
u,uy=s.symbols('u uy',nonzero=True)
alpha=-2*u*uy+lam
old_Ex=alpha*x-alpha*u+eps
zero(old_Ex-(-2*u*uy*(x-u)+lam*(x-u)+eps))
new_Ex=old_Ex.subs({u:v**k,uy:k*v**(k-1)*b})/b
zero(new_Ex-(-2*k*v**(2*k-1)*(x-v**k)+lam*(x-v**k)/b+eps/b))
# Kernel solution reconstructed by the exact logarithmic derivative.
g=(t-1)**2*(t+2)
zero(A*s.diff(g,t)+3*k*(1-t*t)*g)
zero(s.diff(g,t)/g-3*(t+1)/((t-1)*(t+2)))
G=(x-v**k)**2*(x+2*v**k)
D0G=-2*k*v**(2*k-1)*(x-v**k)*s.diff(G,x)-(x*x-v**(2*k))*s.diff(G,v)
zero(D0G)
zero((x-v**k)*s.diff(G,x)-3*G*(x+v**k)/(x+2*v**k))
# Unknown R factor forced by the two independent root orders.
log_R=(2*ell-1)/(t-1)+(ell-1)/(t+2)
zero(A*log_R+B*(1-t*t)-(t-1)*(k-1-t))
# Exact leading factors used to rule out smaller root orders.
zero(3*k*(2*ell-2)-2*B-(-2*k-2))
zero(9*k*(ell-2)-3*B-(-12*k-3))
# The one-step coefficient comparison is the uniform contradiction.
forcing=n*((kap-lam)*t+(2*kap-lam))
C=n*(lam-kap)
zero(C*(k-1-t)-forcing-n*(k*lam-(k+1)*kap))
# Actual monic Keller pair reaching W-degree three under n,m>=3.
y=s.symbols('y'); p=x**3+y; q=p*p+x
J=s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)
W=s.expand(3*p*s.diff(q,x)-6*s.diff(p,x)*q)
zero(J+1); zero(W-(3*y-15*x**3))
assert s.degree(W,x)==3
# Quadratic actual boundary violates precisely the n,m>=3 threshold.
p=x*x+y; q=p*p+x
zero(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)+1)
W=s.expand(2*p*s.diff(q,x)-4*s.diff(p,x)*q)
assert s.degree(W,x)==2
print('PASS: exact formal-normal-form and leading-kernel identities.')
print('PASS: symbolic all-k/all-ell root-order and cofactor forcing identities.')
print('PASS: sharp actual cubic Keller pair and quadratic premise mutation.')
print('Series-order justification and universal theorem still require proof audit.')
