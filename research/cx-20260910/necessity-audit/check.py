#!/usr/bin/env python3
"""Exact CX control checks. Paper implications are not replaced by these tests."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as s

checks: list[str] = []
def zero(name: str, expr: s.Expr) -> None:
    numerator = s.fraction(s.cancel(expr))[0]
    if s.expand(numerator) != 0:
        raise AssertionError(f'{name}: {s.factor(numerator)}')
    checks.append(name)

x,y,z,a,b,c,t,h,v,eps = s.symbols('x y z a b c t h v eps')
w=1+x*y
F=s.Matrix([w**3*z+y**2*w*(4+3*x*y),
            y+3*x*w**2*z+3*x*y**2*(4+3*x*y),
            2*x-3*x*x*y-x**3*z])
J=F.jacobian([x,y,z])
zero('original determinant -2', J.det()+2)
points=[(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),
        (-1,s.Rational(3,2),s.Rational(13,2))]
for k,pt in enumerate(points):
    for j,target in enumerate([-s.Rational(1,4),0,0]):
        zero(f'collision {k}, coordinate {j}', F[j].subs(dict(zip([x,y,z],pt)))-target)
K=w**2*z+y**2*(4+3*x*y)
zero('divisor factorization', F[0]-w*K)
zero('second coordinate on second component', F[1]-y-3*x*K)
for j,target in enumerate([0,-2*y,-5/y+z/y**3]):
    zero(f'hyperbola restriction coordinate {j}',F[j].subs(x,-1/y)-target)
hyp={x:2/b,y:-b/2,z:5*b*b/4-b**3*c/8}
for j,target in enumerate([0,b,c]):
    zero(f'hyperbola inverse coordinate {j}',F[j].subs(hyp, simultaneous=True)-target)
R=b*(1-b*c)*x**2+2*(1-b*c)*x-c
zK=-b*b*(4+3*x*b)/(1+x*b)**2
zero('second component elimination',
     (F[2].subs({y:b,z:zK},simultaneous=True)-c)*(1+x*b)**2-R)
zero('second component discriminant',s.discriminant(R,x)-4*(1-b*c))
zero('double sheet square equation',(1-b*c)*(1+b*x)**2-1-b*R)
zero('second component b=0',R.subs(b,0)-(2*x-c))
C=27*a*a*c*c-18*a*b*c+16*a+b**3*c-b*b
g=c*t**3-2*t*t+b*t-2*a
gp=s.diff(g,t)
zero('cubic discriminant',s.discriminant(g,t)+4*C)
zero('field equation',g.subs({a:F[0],b:F[1],c:F[2],t:y+1/x},simultaneous=True))
zero('field derivative',gp.subs({a:F[0],b:F[1],c:F[2],t:y+1/x},simultaneous=True)-2/x)
param={a:t*t-c*t**3,b:4*t-3*c*t*t}
zero('boundary image',C.subs(param,simultaneous=True))
zero('double root',g.subs(param,simultaneous=True))
zero('boundary derivative',gp.subs(param,simultaneous=True))
zero('triple locus',s.diff(g,t,2)-(6*c*t-4))
zero('triple transverse cubic',
     g.subs({t:2/(3*c)+v,b:4/(3*c),a:4/(27*c*c)+eps},simultaneous=True)
     -(c*v**3-2*eps))
zero('c=0 nonproper section',C.subs(c,0)-(16*a-b*b))
zero('collision outside nonproper locus',C.subs({a:-s.Rational(1,4),b:0,c:0})+4)
zero('a=0 nonproper section',C.subs(a,0)-b*b*(b*c-1))
# Exact nonzero c slice. It is an affine torus cylinder, NOT an affine plane.
zslice=2/x**2-3*y/x-c/x**3
sliced=[s.cancel(F[i].subs(z,zslice)) for i in [0,1]]
zero('slice equation',F[2].subs(z,zslice)-c)
zero('slice Jacobian',s.Matrix(sliced).jacobian([x,y]).det()-2/x**3)
eta=s.symbols('eta')
ab=s.Matrix([eta*t/2+t*t-t**3,eta+4*t-3*t*t])
zero('normalized c=1 slice Jacobian',ab.jacobian([eta,t]).det()+eta/2)
for j in [0,1]:
    zero(f'normalized slice inverse {j}',
         sliced[j].subs({x:2/eta,y:t-eta/2,c:1},simultaneous=True)-ab[j])
# At c=0 the x=0 affine-plane component has an explicit polynomial inverse.
for j,target in enumerate([z+4*y*y,y,0]):
    zero(f'zero slice plane component {j}',F[j].subs(x,0)-target)
# Stable countercontrol: every affine hyperplane pullback is irreducible (paper proof).
u1,u2,u3=s.symbols('u1 u2 u3')
G=s.Matrix([F[0]+u1*u1,F[1]+u2*u2,F[2]+u3*u3,u1,u2,u3])
zero('six dimensional stabilization determinant',G.jacobian([x,y,z,u1,u2,u3]).det()+2)
for k,pt in enumerate(points):
    for j,target in enumerate([-s.Rational(1,4),0,0,0,0,0]):
        zero(f'stabilized collision {k}, coordinate {j}',
             G[j].subs(dict(zip([x,y,z,u1,u2,u3],pt+(0,0,0))))-target)
a1,a2,a3,b1,b2,b3,d=s.symbols('a1 a2 a3 b1 b2 b3 d')
L=a1*G[0]+a2*G[1]+a3*G[2]+b1*u1+b2*u2+b3*u3+d
for i,ui in enumerate([u1,u2,u3]):
    for j,uj in enumerate([u1,u2,u3]):
        zero(f'affine pullback quadratic matrix {i},{j}',
             s.diff(L,ui,uj)-(2*[a1,a2,a3][i] if i==j else 0))
zero('nonlinear target coordinate recovers split fiber',G[0]-G[3]**2-F[0])
# Named dimension-two obstruction and its exact limit.
zero('hyperbola Liouville residue',s.residue((-1/t)*s.diff(t,t),t,0)+1)
zero('other embedded torus has zero residue',s.residue(t*t*s.diff(1/t,t),t,0))
# Resultant scaling: degree (1,1) scaling cannot remove the orbit.
zeta,lam,A0,A1,B0,B1,B2=s.symbols('zeta lam A0 A1 B0 B1 B2')
ll=A0*zeta+A1; qq=B0*zeta*zeta+B1*zeta+B2
zero('resultant weight degree(1,2)',
     s.resultant(lam*ll,qq/lam,zeta)-lam*s.resultant(ll,qq,zeta))
qq1=B0*zeta+B1
zero('resultant weight degree(1,1)',
     s.resultant(lam*ll,qq1/lam,zeta)-s.resultant(ll,qq1,zeta))
# This is the combinatorial input size, NOT a Groebner or Hilbert calculation.
cases=[]
for alpha,beta,p,q in [(1,2,4,6),(2,3,2,3),(1,3,2,3)]:
    sizes=[]
    for power in [p,q]:
        mon=[(i,j) for i in range(alpha*power+1) for j in range(beta*power+1)
             if j-i <= (beta-alpha)*power]
        sizes.append(len(mon))
    cases.append({'alpha_beta_p_q':[alpha,beta,p,q],
                  'total_degrees':[(alpha+beta)*p,(alpha+beta)*q],
                  'total_degree_gcd':s.igcd((alpha+beta)*p,(alpha+beta)*q).__int__(),
                  'strip_monomial_counts_before_monic_and_centered_constraints':sizes})
result={'status':'PASS','sympy':s.__version__,'assertion_count':len(checks),
        'checks':checks,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'hilbert_experiment':{'groebner_run':False,'hilbert_function_computed_by_cas':False,
            'reason':'The full affine ideals are unit ideals by known degree exclusions; see report. No graded/initial surrogate substituted.',
            'input_counts':cases},
        'scope':'Exact identities and specified controls only. General irreducibility and plane implications are author paper proofs; no independent review or JC2 proof.'}
print(json.dumps(result,indent=2,sort_keys=True))
