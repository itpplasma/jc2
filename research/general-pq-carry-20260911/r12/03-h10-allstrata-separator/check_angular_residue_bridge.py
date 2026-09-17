#!/usr/bin/env python3
"""Exact q=2 contact controls for the angular residue bridge."""
import sympy as sp

z,t=sp.symbols('z t')
PASS=0

def ok(c,msg=''):
    global PASS
    if not c:
        raise AssertionError(msg)
    PASS+=1

# The family h=u^2+A, k=u^3+(3A/2)u has constant weighted Wronskian
# and the exact order-two residue symmetry about any centre shift.
for Aint in [1,2,3,5,-1,-2]:
    for shift in [-3,-1,0,2,4]:
        for D in [1,2,3]:
            for H in [1,2,5]:
                A=sp.Rational(Aint)
                u=z-shift
                h=u**2+A
                k=u**3+sp.Rational(3,2)*A*u
                m,n=2,3
                W=sp.expand(n*sp.diff(h,z)*k-m*h*sp.diff(k,z))
                ok(sp.expand(W+3*A**2)==0,'constant Wronskian')
                c=sp.Rational(H,D)
                kappa=sp.simplify(-D*W/H)
                a,b=-1,1 # 2a+3b=1
                g0=sp.simplify((a*sp.diff(h,z)*k+b*h*sp.diff(k,z))/kappa)
                ok(sp.expand(sp.diff(h,z)*k-kappa*(m*g0-b*c))==0,'P5a')
                ok(sp.expand(h*sp.diff(k,z)-kappa*(n*g0+a*c))==0,'P5b')
                chi=sp.simplify((m*n/c)*(g0+a*c/n))
                ok(sp.expand(chi-m*h*sp.diff(k,z)/(c*kappa))==0,'P6a')
                ok(sp.expand(1-chi+n*k*sp.diff(h,z)/(c*kappa))==0,'P6b')
                # q=2 residue-deck invariance u -> -u.
                ok(sp.expand(g0.subs(z,2*shift-z)-g0)==0,'g0 invariance')
                ok(sp.expand(chi.subs(z,2*shift-z)-chi)==0,'chi invariance')
                # Leading-contact raw source scalar.  Here contact rows alone
                # make the residue equality exact, not merely asymptotic.
                R=H+(m+n)*D
                F=h*t**(m*D); G=k*t**(n*D)
                Fx=sp.diff(F,z)*t**(-R)
                Gx=sp.diff(G,z)*t**(-R)
                y=t**(-H)
                graw=sp.simplify((b*F*Gx+a*G*Fx)/(kappa*y))
                ok(sp.expand(graw-g0)==0,'raw residue bridge')

print(f'PASS {PASS}')
