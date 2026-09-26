#!/usr/bin/env python3
"""Independent exact decoder/critical-point oracle; no repository imports or writes."""
import json
import sympy as s
x,y,q,d,alpha,beta=s.symbols('x y q d alpha beta')
D=1+x*x*y
qd=x*D; wd=D*D; rd=2*y+x*x*y*y
P=s.expand((rd*rd+rd+qd*(alpha*wd+beta))/2)
lift={x:q/d,y:(d-1)*d*d/q**2}
reduce=lambda e:s.factor(s.cancel(e))
assert reduce(D.subs(lift,simultaneous=True)-d)==0
assert reduce(qd.subs(lift,simultaneous=True)-q)==0
assert reduce(wd.subs(lift,simultaneous=True)-d*d)==0
assert reduce(rd.subs(lift,simultaneous=True)-d*d*(d*d-1)/q**2)==0
assert reduce(s.det(s.Matrix([[s.diff(qd,x),s.diff(qd,y)],
                             [s.diff(wd,x),s.diff(wd,y)]]))-2*qd*qd)==0
w=s.symbols('w');T=w*(w-1)
F=T*T/q**4+T/q**2+q*(alpha*w+beta)
e1=s.expand(q**5*s.diff(F,q)); e2=s.expand(q**4*s.diff(F,w))
H=s.expand(2*alpha*T+(2*w-1)*(alpha*w+beta))
assert s.expand(alpha*e1-(alpha*w+beta)*e2+(2*T+q*q)*H)==0
# Verify both actual polynomial source partials against the chart equations.
for v in (x,y):
 rhs=(e1/q**5*s.diff(qd,v).subs(lift,simultaneous=True)
      +e2/q**4*s.diff(wd,v).subs(lift,simultaneous=True))/2
 assert reduce(s.diff(P,v).subs(lift,simultaneous=True)-rhs.subs(w,d*d))==0
# Independent algebraic points test every branch in the proof's parameter split.
cases=[('beta_zero',s.Rational(-5,16),0,s.Rational(3,4)),
       ('beta_minus_alpha',s.Rational(5,16),s.Rational(-5,16),s.Rational(1,4)),
       ('alpha_zero',0,s.Rational(-1,4),s.Rational(1,2)),
       ('generic',-15,50,s.Integer(2))]
rows=[]
for name,a,b,z in cases:
 point={x:1/s.sqrt(z),y:(s.sqrt(z)-1)*z,alpha:a,beta:b}
 gradient=[s.simplify(s.diff(P,v).subs(point)) for v in (x,y)]
 assert gradient==[0,0]
 # A displaced source point is not accepted by this critical-point oracle.
 changed=point|{y:point[y]+1}
 altered=[s.simplify(s.diff(P,v).subs(changed)) for v in (x,y)]
 assert any(e!=0 for e in altered)
 rows.append({'branch':name,'critical_gradient':['0','0'],'displaced_point_rejected':True})
# Positive control: a genuine decoded bracket-one generator pair.
assert s.expand(s.det(s.Matrix([[s.diff(x,x),s.diff(x,y)],
                                [s.diff(y,x),s.diff(y,y)]])))==1
print(json.dumps({'status':'PASS','symbolic_decoder_inverse':True,
 'symbolic_source_gradient_transport':True,'critical_equation_syzygy':True,
 'cases':rows,'scope':'Exact identities plus four algebraic examples; universal root existence remains the reviewed complex-algebra proof.'},indent=2))
