"""Bounded exact oracle for the fixed-degree-80 family; proof in result.md."""
import json
import sympy as s
s0,w,t,z,a,b,X,Y=s.symbols('s w t z a b X Y')
z0=s0**4*w-s0**2
h=s0*w
P=w**4-h
Q=w**6-s.Rational(3,2)*h*w**2-s.Rational(3,8)*z0
jac=lambda p,q,x,y:s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
J=jac(P,Q,s0,w)
assert s.expand(J-s0**2*(s.Rational(3,4)+6*s0*w**4-s.Rational(9,8)*s0**2*w))==0
rel=(w**4-X)**4+w**9/3-2*X*w**5-X**2*w+s.Rational(8,3)*Y*w**3
assert s.expand(rel.subs({X:P,Y:Q}))==0
assert s.Poly(rel,w).degree()==16 and s.Poly(rel,w).LC()==1
assert rel.subs(w,0)==X**4
wu=t**4*z+t**2
hu=t**3*z+t
Pu=wu**4-hu
Qu=wu**6-s.Rational(3,2)*hu*wu**2-s.Rational(3,8)*z
JU=jac(Pu,Qu,t,z)
assert s.expand(JU-(s.Rational(3,8)+s.Rational(9,8)*t**2*z-6*t**7*(1+t**2*z)**4))==0
assert s.rem(JU.subs(z,0),16*t**7-1,t)==0
# Independent local intersection calculation: P=w(w^3-s), so sum the
# orders of Q on these two smooth branches to obtain local length 8.
ord0=lambda expr,var:min(m[0] for m,c in s.Poly(expr,var).terms() if c)
assert ord0(Q.subs(w,0),s0)+ord0(Q.subs(s0,w**3),w)==8
# Actual compactification transition preserves the affine source volume.
assert jac(1/s0,z0,s0,w)==-s0**2
records=[]
for N in (3,4,7):
    p=s.Rational(3,2)*a**(N-3)-a**3/5
    B=b+b**5/5+(p-a**3)*b**3/3-a**3*p*b
    JB=s.diff(B,b)
    assert s.expand(JB-1-(b**2-a**3)*(b**2+p))==0
    assert s.expand(JB.subs({a:t**2,b:t**3})-1)==0
    eta=s.expand(B.subs({a:t**2,b:t**3}))
    assert eta==t**3-t**(2*N+3)
    A=1-a**N
    assert s.gcd(s.Poly(A,a),s.Poly(s.diff(A,a),a)).degree()==0
    assert s.rem(s.diff(eta,t)+2*N*t**2,1-t**(2*N),t)==0
    assert s.gcd(s.Poly(a**6-1,a),s.Poly(a**N-s.Rational(4,5),a)).degree()==0
    def trunc(expr):
        return s.rem(s.Poly(expr,s0),s.Poly(s0**4,s0)).as_expr()
    QB=trunc(B.subs({a:P,b:Q}))
    H=trunc(QB**2-trunc(P**3)*trunc((1-trunc(P**N))**2))
    assert all(s.expand(H).coeff(s0,j)==0 for j in range(3))
    contact=s.factor(s.expand(H).coeff(s0,3))
    assert s.expand(contact+w**3*(1-w**(4*N))/8)==0
    mutant=b+b**5/5+(p-a**3)*b**3/3
    bad=s.expand(s.diff(mutant,b).subs({a:t**2,b:t**3})-1)
    assert bad!=0 and s.degree(bad,t)>0
    records.append(dict(N=N,field_degree=80,nodes=N,
                        local_length_at_origin=8,normalization_poles=[2,2*N+3],
                        residual_contact_length=int(s.degree(contact,w)),
                        mutation_rejected=True))
# Positive control: a triangular target automorphism introduces no collision.
assert jac(a,b+a**2,a,b)==1
q=t**3+t**4
assert s.expand(q-q.subs(t,-t))==2*t**3
print(json.dumps({'status':'PASS','field':'QQ','variables':'s,w,t,z,a,b,X,Y',
 'cases':records,'source_critical_test':'z=0,16*t^7=1',
 'scope':'Exact checks N=3,4,7; universal proof in result.md; no Keller witness.'},indent=2))
