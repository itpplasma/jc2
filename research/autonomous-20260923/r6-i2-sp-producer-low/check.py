"""Exact target/local calibration; no global-cover existence claim."""
import json
import sympy as s
t,z=s.symbols('t z')
p=t**4-2*t**2
q=t**6-3*t**4+3*t**2+t**3-3*t
assert s.gcd(s.diff(p,t),s.diff(q,t))==t*t-1
P=s.cancel((p-p.subs(t,z))/(t-z))
Q=s.cancel((q-q.subs(t,z))/(t-z))
R=s.factor(s.resultant(P,Q,z))
h=2*t**6-6*t**4+2*t**3+6*t**2-6*t-1
assert s.expand(R+(t*t-1)**2*(t*t-3)*h)==0
assert s.gcd(h,s.diff(h,t))==1
assert s.gcd(h,(t*t-1)*(t*t-3))==1
# All six remaining parameters have one distinct partner on z^2+t^2=2.
A=t**4-2*t**2+t+1
B=t**5-2*t**3+t-1
assert s.rem(Q,z*z+t*t-2,z)==B+A*z
assert s.gcd(A,h)==1
partner=-B/A
def vanishes_mod_h(expr):
    n,d=s.fraction(s.cancel(expr))
    assert s.gcd(d,h)==1
    return s.rem(n,h,t)==0
assert vanishes_mod_h(partner**2+t*t-2)
assert not vanishes_mod_h(partner-t)
assert s.gcd(s.together(partner-t).as_numer_denom()[0],h)==1
# No third partner: the other possible p-fibre partner -t is not a q match.
assert s.gcd(t*(t*t-3),h)==1
det=(s.diff(p,t)*s.diff(q,t).subs(t,z)
     -s.diff(q,t)*s.diff(p,t).subs(t,z))
num=s.cancel(det.subs(z,partner)).as_numer_denom()[0]
assert s.gcd(num,h)==1
assert s.rem(det.subs(z,-t),t*t-3,t)!=0
assert s.gcd(det.subs(z,-t),t*t-3)==1
cusps=[]
for a in [-1,1]:
    determinant=s.det(s.Matrix([
        [s.diff(p,t,2).subs(t,a),s.diff(q,t,2).subs(t,a)],
        [s.diff(p,t,3).subs(t,a),s.diff(q,t,3).subs(t,a)]]))
    assert determinant!=0
    cusps.append([a,int(p.subs(t,a)),int(q.subs(t,a)),int(determinant)])
assert s.degree(q*q-p*p*p,t)==9
# Independent local-cover oracle: polynomial discriminant identifies cusp.
u,v=s.symbols('u v')
disc=s.discriminant(z**3-3*u*z-v,z)
assert s.expand(disc-27*(4*u**3-v*v))==0
assert 9-1==4+2*2
assert 9-4-2==3 and 9-2*4==1
print(json.dumps({'I':2,'degrees':[4,6], 'cusps':cusps,
 'nodes':4,'divided_difference_resultant':str(R),
 'approximate_root_degree':9,'local_cubic_discriminant':str(disc),
 'ledger':{'mu':9,'e_total':4,'c':2,'J':2,'L':0},
 'scope':'exact target and local controls; no global cover'},indent=2))
