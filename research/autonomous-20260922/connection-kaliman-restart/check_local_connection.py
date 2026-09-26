#!/usr/bin/env python3
"""Exact author checks for local connection certificates; not a JC2 oracle.

Requires SymPy. All computations use Q(z), with local place z=0.
A finite replay validates identities and mutations, not a universal source bound.
"""
from __future__ import annotations
import json
import sympy as sp

z = sp.Symbol('z')
checks = 0


def equal(a: sp.Matrix, b: sp.Matrix) -> bool:
    return a.shape == b.shape and all(sp.cancel(x) == 0 for x in a-b)


def require(test: bool, label: str) -> None:
    global checks
    if not test:
        raise AssertionError(label)
    checks += 1


def order(expr: sp.Expr) -> int | None:
    """Exact valuation at z=0; None denotes valuation of zero (+infinity)."""
    expr = sp.cancel(expr)
    if expr == 0:
        return None
    p, q = sp.fraction(expr)
    def minimum(poly: sp.Expr) -> int:
        data = sp.Poly(poly, z, domain=sp.QQ)
        return min(mon[0] for mon, coeff in data.terms() if coeff != 0)
    return minimum(p)-minimum(q)


def regular(matrix: sp.Matrix) -> bool:
    return all(order(x) is None or order(x) >= 0 for x in matrix)


def step(C: sp.Matrix, a: sp.Matrix) -> sp.Matrix:
    return (a.diff(z)+C*a).applyfunc(sp.cancel)


def euler_formula(R: sp.Matrix, j: int, w: sp.Matrix, n: int) -> sp.Matrix:
    value = w
    for k in range(n):
        value = ((j-k)*sp.eye(R.rows)+R)*value
    return (z**(j-n)*value).applyfunc(sp.cancel)


def gauge(C: sp.Matrix, G: sp.Matrix) -> sp.Matrix:
    if sp.cancel(G.det()) == 0:
        raise ValueError('singular gauge')
    return (G.inv()*C*G+G.inv()*G.diff(z)).applyfunc(sp.cancel)


# Compare direct differential iteration to the matrix falling-factorial identity.
cases = [
    (sp.Matrix([[sp.Rational(1,2)]]), 0, sp.Matrix([1])),
    (sp.Matrix([[3]]), -2, sp.Matrix([1])),
    (sp.Matrix([[-2]]), 3, sp.Matrix([1])),
    (sp.Matrix([[0,1],[0,0]]), 0, sp.Matrix([0,1])),
    (sp.diag(0,sp.Rational(1,2)), 0, sp.Matrix([1,0])),
    (sp.Matrix([[2,1],[0,2]]), -1, sp.Matrix([0,1])),
]
for R,j,w in cases:
    a=z**j*w
    for n in range(10):
        require(equal(a,euler_formula(R,j,w,n)),f'falling factorial {R},{j},{n}')
        a=step(R/z,a)

# Nonintegral exponent: real quotient coefficients, poles grow at every step.
a=sp.Matrix([1]); C=sp.Matrix([[sp.Rational(1,2)/z]])
for n in range(13):
    require(order(a[0]) == -n,f'fractional exponent order {n}')
    a=step(C,a)

# Integer exponent and trivial local monodromy do not suffice if input has a pole.
a=sp.Matrix([z**-2]); C=sp.Matrix([[1/z]])
for n in range(13):
    require(order(a[0]) == -2-n,f'integer polar input {n}')
    a=step(C,a)

# Nilpotent residue: eigenvalues all zero, but logarithmic extension obstructs.
R=sp.Matrix([[0,1],[0,0]]); a=sp.Matrix([0,1])
for n in range(1,13):
    a=step(R/z,a)
    target=sp.Matrix([(-1)**(n-1)*sp.factorial(n-1)/z**n,0])
    require(equal(a,target),f'Jordan exact formula {n}')

# A singular-looking connection can have a finite orbit after an integral shift.
C=sp.Matrix([[-2/z]]); a=sp.Matrix([z**3]); G=sp.Matrix([[z**2]])
require(equal(gauge(C,G),sp.zeros(1)),'integer shift removes pole')
require(regular(G.inv()*a),'shifted initial vector regular')
require(equal(step(C,a),sp.Matrix([z**2])),'shifted first derivative')
require(equal(step(C,step(C,a)),sp.zeros(1,1)),'shifted orbit terminates')

# Restrict to the generated differential subspace, not irrelevant ambient modes.
C=sp.diag(0,sp.Rational(1,2)/z); a=sp.Matrix([1,0])
require(equal(step(C,a),sp.zeros(2,1)),'unused fractional mode is irrelevant')

# Non-diagonal rational gauge; independent verification by differentiating G*b.
G=sp.Matrix([[z**-2,z**-1],[0,z**3]])
C=(-G.diff(z)*G.inv()).applyfunc(sp.cancel)
require(equal(gauge(C,G),sp.zeros(2)),'non-diagonal exact gauge')
b=sp.Matrix([(1+z)/(1-z),z**2]); a=(G*b).applyfunc(sp.cancel)
for n in range(8):
    require(equal(a,G*b.diff(z,n)),f'gauge direct solution {n}')
    require(regular((G.inv()*a).applyfunc(sp.cancel)),f'gauge local regularity {n}')
    a=step(C,a)
wrong=(G.inv()*C*G-G.inv()*G.diff(z)).applyfunc(sp.cancel)
require(not regular(wrong),'opposite gauge sign rejected')
require(not regular(gauge(C+sp.eye(2)/z,G)),'given mutated certificate rejected')

# Actual polynomial coframe identity and a separate disconnected-fibre control.
x,y=sp.symbols('x y')
def jac(f: sp.Expr,g: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
u=x+y**2; v=y+u**2
require(jac(u,v)==1,'actual automorphism calibration')
a=x*y+y**3; b=x**2-y
rhs=jac(-v,a)-jac(u,b)
alpha_x=a*sp.diff(v,x)+b*sp.diff(u,x)
alpha_y=a*sp.diff(v,y)+b*sp.diff(u,y)
require(sp.expand(sp.diff(alpha_y,x)-sp.diff(alpha_x,y)-rhs)==0,
        'Poincare coframe sign')
u_bad=x+x**2*y
require(jac(u_bad,x*y)==u_bad,'Broughton first torsion certificate')
require(sp.cancel(jac(u_bad,1/x))==1,'Broughton rational, not polynomial, slice')

print(json.dumps({'status':'PASS','exact_assertions':checks,
                  'scope':'local linear algebra and identity calibrations only',
                  'jc2_or_denominator_producer_proved':False},sort_keys=True))
