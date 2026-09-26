"""Exact hostile oracle for line-ramification/conductor separation; not Keller maps."""
import json
import sympy as z
s,t,U,V=z.symbols('s t U V')
rows=[]
for m in [1,2,3,5]:
    p=t**2
    q=t**(2*m+1)-t
    P=p-s
    Q=q-z.Rational(2*m+1,2)*s*t**(2*m-1)
    J=z.expand(z.diff(P,s)*z.diff(Q,t)-z.diff(P,t)*z.diff(Q,s))
    # Elimination, derivative ideals and collision equations are separate oracles.
    phi=z.factor(z.resultant(U-p,V-q,t))
    grad=[z.expand(z.diff(phi,v).subs({U:p,V:q})) for v in [U,V]]
    conductor=z.Poly(z.gcd(*grad),t).monic().as_expr()
    collision=z.factor((q-q.subs(t,-t))/(2*t))
    H=z.cancel(phi.subs({U:P,V:Q})/s)
    assert z.denom(H)==1
    residual=z.Poly(H.subs(s,0),t).monic().as_expr()
    assert z.gcd(z.diff(p,t),z.diff(q,t))==1
    assert J.subs(s,0)==1 and z.expand(J-1)!=0
    assert z.expand(conductor-residual)==z.expand(conductor-collision)==0
    assert z.gcd(collision,z.diff(collision,t))==1
    assert collision.subs(t,0)!=0
    assert z.gcd(t,conductor)==1
    assert z.degree(z.gcd(conductor,conductor),t)==2*m
    rows.append({'m':m,'line_J':1,'global_J_constant':False,
                 'ramification_length':0,'conductor_length':z.degree(conductor,t),
                 'D_t_overlap':0,'mutated_D_conductor_overlap':2*m})
# Genuine Keller shear, testing the arbitrary-source-divisor statement.
P=s; Q=t+s**2
assert z.diff(P,s)*z.diff(Q,t)-z.diff(P,t)*z.diff(Q,s)==1
assert z.resultant(U-P.subs(s,0),V-Q.subs(s,0),t)==U
rows.append({'control':'Keller shear; arbitrary D=t', 'full_J':1,
             'ramification_length':0,'conductor_length':0,'D_zero_length':1})
# Deliberately nonimmersive multiple parametrization: image is smooth but map ramifies.
p=t**2; q=t**4
assert z.gcd(z.diff(p,t),z.diff(q,t))==2*t
assert z.expand(z.resultant(U-p,V-q,t)-(U**2-V)**2)==0
rows.append({'mutant':'double parametrization of smooth parabola',
             'parametrization_degree':2,'ramification_length':1,
             'image_conductor_length':0})
print(json.dumps({'oracle':'exact immersion/conductor/collision separation',
                  'samples_only':True,'rows':rows},default=int,indent=2))
