#!/usr/bin/env python3
"""Symbolic controls for the sharp noncoprime singular-image lemma.

Finite checks are *not* the universal theorem; see result.md.
Requirements: SymPy. No network access or repository mutations.
"""
import sympy as sp

t, z = sp.symbols("t z")
x0, y0 = sp.symbols("x y")


def jac(f, g, x, y):
    return sp.diff(f, x)*sp.diff(g, y)-sp.diff(f, y)*sp.diff(g, x)


def sharp_case(M, a, u, v, i, j, k):
    d = sp.gcd(M, a)
    m, b = M//d, a//d
    assert b*v-m*u == 1 and d>1 and a>M
    X = (1+t)**v * t**(-M)*z**m
    Y = (1+t)**(-u) * t**a*z**(-b)
    W = sp.cancel(X**b*Y**m)
    assert sp.cancel(W-(1+t))==0
    P = sp.cancel(X**i*Y**j*(W-1)**k)
    H = sp.cancel(X*Y*(W-1))
    e = a-M+1
    assert sp.limit(P,t,0)==z
    h_e = sp.limit(H/t**e,t,0)
    assert h_e != 0
    J = sp.cancel(jac(P,H,t,z)/jac(X,Y,t,z))
    residue_J = sp.factor(sp.limit(J,t,0))
    assert residue_J == e*z, (M,a,residue_J)
    assert residue_J.subs(z,0)==0
    return M,a,d,e,residue_J

for row in [(2,4,1,1,1,0,2),
            (4,6,1,1,2,1,2),
            (3,6,1,1,1,0,3)]:
    print("SHARP NONCOPRIME:",sharp_case(*row))

# The known coprime M=1,e=a construction has arbitrarily deep
# unit Jacobian at a missing prime, despite not being a Keller map.
for a in [2,3,4]:
    w=1+x0**a*y0
    P=x0*w
    N=4
    Q=-(y0/sp.Integer(a))*sum(w**j for j in range(N+1))
    J=sp.factor(jac(P,Q,x0,y0))
    assert sp.simplify(J-(1-sp.Rational(N+a+1,a)*w**(N+1)))==0
    print("COPRIME CONTROL:",a,"order",N+1)

# A cusp singular elsewhere, smooth at the distinguished z=0 point.
U=(z-1)**2
V=(z-1)**3
assert sp.expand(V**2-U**3)==0
hU,hV = -3*U**2,2*V
assert hU.subs(z,1)==0 and hV.subs(z,1)==0
assert hU.subs(z,0)!=0 and hV.subs(z,0)!=0
print("PASS: three noncoprime sharp-factor controls, three coprime controls, singular-elsewhere target.")
