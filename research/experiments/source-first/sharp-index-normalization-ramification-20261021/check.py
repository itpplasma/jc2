#!/usr/bin/env python3
"""Exact sanity checks; proof is the symbolic coefficient argument in result.md.

No numerical extrapolation or universal proof status is inferred from these checks.
Run with the repository's SymPy environment.
"""
import sympy as sp

t,u,x,y,A,B,C,D,E,Z=sp.symbols("t u x y A B C D E Z")

def jac(f,g,a,b):
    return sp.diff(f,a)*sp.diff(g,b)-sp.diff(f,b)*sp.diff(g,a)

def coeff_pole(expr, t_power, u_power):
    """Specified double-Laurent coefficient in the exact rational examples."""
    z=sp.expand(expr)
    return sp.expand(z).coeff(t,t_power).coeff(u,u_power)

for d in (2,3,4,5):
    # Smooth immersed branch p0=u, q0=u^2. Enforce W0=...=W_(d-1)=0
    # to the relevant pole order, with the largest permitted source poles
    # at t^d and t^(d+1). (The full theorem covers arbitrary p_i,q_i.)
    P=u+A*t+t**d*(B/u+C)+t**(d+1)*D/u
    Q=(u+A*t)**2+2*t**d*(B+C*u)+t**(d+1)*E/u
    J=sp.expand(jac(P,Q,t,u))
    assert coeff_pole(J,d,-2)==0
    assert coeff_pole(J,d-1,-1)==0
    print(f"PASS d={d}: no u^-2 at sharp order t^{d}")

    # A single source-polynomial nodal image at the same sharp index,
    # with the Jacobian residue nonconstant and zero at the marked u=0.
    w=x**2*y
    T=w-1
    z=x*T**d
    p0=Z*(Z-1)
    q0=Z*(Z-1)*(Z-2)
    p=p0.subs(Z,z)
    q=q0.subs(Z,z)
    left=sp.factor(jac(p,q+T**(d+1),x,y))
    right=(d+1)*z**2*sp.diff(p0,Z).subs(Z,z)
    assert sp.simplify(left-right)==0
    assert p0.subs(Z,0)==p0.subs(Z,1)==0
    assert q0.subs(Z,0)==q0.subs(Z,1)==0
    assert sp.diff(p0,Z).subs(Z,0)==-1
    assert sp.diff(q0,Z).subs(Z,0)==2
    assert sp.diff(p0,Z).subs(Z,1)==1
    assert sp.diff(q0,Z).subs(Z,1)==-1
    print(f"PASS d={d}: ordinary-node control J=(d+1)*z^2*(2z-1)")

print("All sharp-stratum algebraic controls passed. Independent proof review pending.")
