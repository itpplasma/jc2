"""Exact scope checks; deliberately not a general compatibility detector."""
import json
import sympy as s
x,y,t,z,g,h,r,w=s.symbols('x y t z g h r w')
checks=[]
def zero(label,expr):
    assert s.cancel(expr)==0,(label,s.cancel(expr))
    checks.append(label)
def jac(a,b,u=x,v=y):
    return s.diff(a,u)*s.diff(b,v)-s.diff(a,v)*s.diff(b,u)
# Supplied actual-source control, independently recomputed in its boundary chart.
G=x-y**2+(x-y**2)**2*y
H=y-x*y**2+s.Rational(5,2)*y**4
by=t**2*z-t
bx=1/t+by**2
zero('G boundary chart',G.subs({x:bx,y:by})-z)
bh=s.cancel(H.subs({x:bx,y:by}))
bj=s.cancel(jac(G,H).subs({x:bx,y:by}))
zero('H boundary normal derivative',s.diff(bh,t).subs(t,0)+2)
zero('boundary Jacobian',bj.subs(t,0)+2)
zero('source volume',jac(bx,by,t,z)+1)
assert s.limit(t*bx,t,0)==1 and s.limit(by/t,t,0)==-1
checks.append('balanced mixed source orders (-1,+1), not unequal weights')
A=y+s.Rational(3,2)*y**4-h
F=s.expand(A**2+y*A-g*y**3)
zero('degree-eight integral relation',F.subs({g:G,h:H}))
assert s.degree(F,y)==8 and s.Poly(F,y).LC()==s.Rational(9,4)
checks.append('constant leading coefficient in integral relation')
assert s.expand(jac(G,H)).subs({x:0,y:0})!=s.expand(jac(G,H)).subs({x:0,y:1})
checks.append('nonconstant Jacobian')
# Supplied abstract row; no actual-source adapter is silently invented.
Z=x**2*y
hh=x*(Z-1)
T=x*y*(1-Z/2)/(Z-1)
zero('abstract negative-sum row',s.diff(hh,y)*s.diff(T,x)-s.diff(hh,x)*s.diff(T,y)-hh)
assert s.denom(s.cancel(T))==2*(x**2*y-1)
checks.append('uncanceled abstract row denominator')
assert s.cancel(s.diff(hh,y)*s.diff(T+x,x)-s.diff(hh,x)*s.diff(T+x,y)-hh)!=0
checks.append('deliberately mutated row fails')
# Two instances of an arbitrary-degree polynomial automorphism family.
for m,k in [(2,3),(3,4)]:
    P=x+y**m; Q=y+P**k
    iy=w-r**k; ix=r-iy**m
    zero(f'auto {m},{k} Jacobian',jac(P,Q)-1)
    zero(f'auto {m},{k} left x',ix.subs({r:P,w:Q},simultaneous=True)-x)
    zero(f'auto {m},{k} left y',iy.subs({r:P,w:Q},simultaneous=True)-y)
    zero(f'auto {m},{k} right P',P.subs({x:ix,y:iy},simultaneous=True)-r)
    zero(f'auto {m},{k} right Q',Q.subs({x:ix,y:iy},simultaneous=True)-w)
# Elementary equal-order cancellation: positive, negative and mutated data.
# Coefficients lie in Q(z); t is the uniformizer. These are DVR controls,
# NOT substitute plane pairs or full normalizations.
def leading_ratio(X,Y):
    return s.limit(X/Y,t,0)
assert leading_ratio(2/t+z,1/t)==2
assert leading_ratio(2/t+z,1/t+z)==2
zero('shared shear clears leading terms at both elementary places',
     s.limit(t*((2/t+z)-2*(1/t+z)),t,0))
assert leading_ratio(3/t+z,1/t)==3
assert leading_ratio(2/t+z,1/t)!=leading_ratio(3/t+z,1/t)
checks.append('mutated second ratio rejects simultaneous constant shear')
# Opposite signs prevent cancellation by any polynomial in regular Y:
# this follows for all degrees from v(F(Y))>=0; these are only examples.
for d in [1,2,7]:
    assert s.limit(t**3*(t**-3-t**d),t,0)==1
checks.append('mixed shear examples preserve polar leading term')
print(json.dumps({'status':'PASS','scope':'exact identities and applicability checks; no general compatibility claim','field':'Q, Q(z)','sympy':s.__version__,'checks':checks},indent=2))
