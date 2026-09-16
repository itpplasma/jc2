#!/usr/bin/env python3
"""Exact symbolic checks for R12-13 quadratic-form Euclidean drop.

This checks identities only.  It is not a finite-degree emptiness proof.
"""
import sympy as S

y = S.symbols('y')
U,t,B,r,n,theta,Uy = S.symbols('U t B r n theta Uy')
checks=[]

def zero(name, expr):
    v=S.expand(expr)
    if S.factor(v) != 0:
        raise AssertionError(f'{name}: {S.factor(v)}')
    checks.append(name)

# Leading branch relations.
r0=1+2*theta
n0=6*theta**2-1
zero('leading_quadratic_identity', -1+6*r0-3*r0**2+2*n0)

# Same-degree norm and first Euclidean transform.
W=t-r*U
Q=B-2*r*t+r**2*U-r
norm0=U*B-(t**2+t-y)
zero('norm_preserving_first_step',
     U*Q-(W**2+W-y)-norm0)

# Differential transport.
Bdiff=(2*y*Uy-U+1+6*t)/3
Qdiff=S.expand(Q.subs(B,Bdiff).subs(t,S.symbols('W')+r*U))
Ws=S.symbols('W')
target=S.Rational(2,3)*(y*Uy-n*U-6*theta*Ws-(1+3*theta))
zero('differential_dropped_factor',
     (Qdiff-target).subs({r:r0,n:n0}))

# Generic norm-preserving Euclidean step.
A,C,M,q,R=S.symbols('A C M q R')
Anew=A-q**2*C-2*q*R-q
relation=A*C-(M**2+M-y)
zero('generic_euclidean_norm_step',
     (C*Anew-(R**2+R-y)).subs(M,q*C+R)-relation.subs(M,q*C+R))

# Discriminant form.  If norm0=0 then the displayed expression vanishes.
zero('quadratic_form_discriminant',
     (2*t+1)**2-4*U*B-(1+4*y)+4*norm0)

print({'status':'PASS','checks':len(checks),'names':checks,
       'scope':'uniform identities only; B16 emptiness not claimed'})
