"""Exact identity and hypothesis controls; these do not replace the universal proofs."""
import json, math
import sympy as s
x,y,t,u,v,T = s.symbols('x y t u v T')
lam,c = s.symbols('lam c', nonzero=True)

def zero(expr):
    assert s.cancel(s.expand(expr)) == 0, s.factor(expr)

records = []
# Algebraic countercontrol to disjoint-boundary + Euler-one retention divisibility.
R = x*x+y**3-y*y
Q = y**4-s.Rational(4,3)*y**3+4*x*x*y
zero(s.diff(Q,y)-4*R)
x_t=t*(1-t*t); y_t=1-t*t
zero(R.subs({x:x_t,y:y_t}))
qt=s.expand(Q.subs({x:x_t,y:y_t}))
assert s.degree(x_t,t)==3 and s.degree(qt,t)==8
zero(Q.subs(x,0)-y**3*(y-s.Rational(4,3)))
assert R.subs({x:0,y:s.Rational(4,3)})==s.Rational(16,27)
assert s.diff(Q,y).subs({x:0,y:s.Rational(4,3)})==s.Rational(64,27)
zero(Q.subs({x:0,y:1})+s.Rational(1,3))
zero(R.subs({x:0,y:0}))
# Complete singular-point equations leave only (0,0).
assert s.solve([R,s.diff(R,x),s.diff(R,y)],(x,y))==[(0,0)]
assert s.factor(Q.subs(x,0))==y**3*(3*y-4)/3
# Negative mutation: deleting the node's whole fibre would delete a retained point.
assert R.subs({x:0,y:s.Rational(4,3)}) != 0
records.append({'control':'nodal quartic finite cover','degree':4,'generic_retained':2,'retained_at_origin':1,
                'normalization_degrees':[3,8], 'Q_on_normalization':str(s.factor(qt)),
                'jacobian_at_retained_origin_preimage':'64/27','chi_missing':0,'chi_open':1,
                'not_plane_reason':'R is a nonconstant unit on the etale open',
                'scope':'single irreducible nodal missing prime; not a Keller source or smooth A1 boundary'})
# Exact identities for the unbounded Fermat-Hamiltonian theorem; test parameter instances.
for a,b in [(2,3),(2,4),(3,3),(2,5),(3,4),(4,6),(5,7)]:
    e=a*b-a-b; N=a*b; g=math.gcd(a,b)
    H=y**a-x**b
    Dx=lam*a*x+c*a*y**(a-1)
    Dy=lam*b*y+c*b*x**(b-1)
    D=lambda f:s.diff(f,x)*Dx+s.diff(f,y)*Dy
    zero(D(H)-lam*N*H)
    # In the finite energy cover x=u*t^a, y=v*t^b.
    Dt=lam*t
    Du=c*t**e*a*v**(a-1)
    Dv=c*t**e*b*u**(b-1)
    Dhat=lambda f:s.diff(f,u)*Du+s.diff(f,v)*Dv+s.diff(f,t)*Dt
    zero(Dhat(u*t**a)-Dx.subs({x:u*t**a,y:y if False else v*t**b}))
    zero(Dhat(v*t**b)-Dy.subs({x:u*t**a,y:v*t**b}))
    zero(Dhat(v**a-u**b))
    z=c*t**e/(lam*e)
    zero(Dhat(z)/(c*t**e)-1)
    order=e//g-1
    assert e>0 and e%g==0 and order>=0
    records.append({'a':a,'b':b,'energy_degree':N,'shift':e,
                    'infinity_places':g,'omega_order_each':order,
                    'test':'cover identities and time-slice identity pass; proof handles all exponents'})
# Hypothesis guards: e=0, and either summand absent, genuinely permit rational invariants.
H=y*y-x*x
D0=lambda f:s.diff(f,x)*(2*x+4*y)+s.diff(f,y)*(2*y+4*x)
zero(D0((x+y)*(x-y)**3))
for a,b in [(2,3),(3,4)]:
    H=y**a-x**b
    zero(s.diff(H,x)*a*y**(a-1)+s.diff(H,y)*b*x**(b-1))
    f=x**b/y**a
    zero(s.diff(f,x)*a*x+s.diff(f,y)*b*y)
# A rational curve with an exact differential does have a slice, and an extra constant.
# delta=d/du on C(u), delta+partial_T annihilates T-u.
zero(s.diff(T-u,u)+s.diff(T-u,T))
print(json.dumps({'status':'PASS', 'arithmetic':'exact QQ/symbolic parameters',
                  'scope':'algebraic identities, boundary/mutation controls only', 'checks':records},indent=2))
