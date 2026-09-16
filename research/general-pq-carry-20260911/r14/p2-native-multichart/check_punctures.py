#!/usr/bin/env python3
"""Exact finite calibrations of the all-place principal-parts proof.
Prediction fixed before execution: derivative saturation omits precisely
negative integral q-powers at EACH deleted geometric finite-q point.
"""
from fractions import Fraction
import hashlib
import json
import platform
from pathlib import Path
import sympy as sy

checks = 0

def require(value, label):
    global checks
    if not value:
        raise AssertionError(label)
    checks += 1


def derivative(exponent, steps, e):
    coefficient = Fraction(1)
    for _ in range(steps):
        coefficient *= Fraction(exponent, e)
        exponent -= e
    return coefficient, exponent


def trace_monomial(exponent, e):
    """Trace of multiplication on 1,s,...,s^(e-1), q=s^e.
    Return a Laurent-q polynomial as exponent -> rational coefficient.
    This matrix-diagonal oracle does not use a roots-of-unity sum.
    """
    result = {}
    for column in range(e):
        power, row = divmod(column + exponent, e)
        if row == column:
            result[power] = result.get(power, Fraction(0)) + 1
    return result

rows = []
for e in range(1, 10):
    for r in range(9):
        generated = set()
        # All monomials that can acquire negative powers in at most r steps.
        for initial in range(e*r + e):
            for j in range(r+1):
                c, k = derivative(initial, j, e)
                if c and k < 0:
                    generated.add(k)
        expected = {a-e*j for a in range(1,e) for j in range(1,r+1)}
        require(generated == expected, ('lattice exponents', e,r))
        require(len(generated) == r*(e-1), ('different growth',e,r))
        for k in generated:
            require(trace_monomial(k,e) == {}, ('local trace kernel',e,r,k))
        for j in range(1,r+1):
            require(-e*j not in generated, ('integer pole omitted',e,r,j))
            require(trace_monomial(-e*j,e) == {-j:Fraction(e)}, ('integer trace',e,r,j))
        rows.append({'e':e,'r':r,'fractional_principal_parts':len(generated),
                     'integer_principal_parts_omitted_through_order_r':r})
    # The quotient-complex comparison Gamma/N -> Gamma/(Omega_N/dq).
    for a in range(1,e):
        for r in range(1,10):
            c,k=derivative(a-e*r,1,e)
            require(c != 0 and k == a-e*(r+1), ('acyclic quotient complex',e,a,r))

# PP_q has injective derivative and one-dimensional cokernel, represented t^-1.
for r in range(1,30):
    images=[derivative(-j,1,1) for j in range(1,r+1)]
    require(all(c != 0 for c,k in images), ('PP injective',r))
    require({k for c,k in images} == set(range(-r-1,-1)), ('PP residue cokernel',r))

# Two separately retained places over the SAME q value; aggregate trace loses data.
e1,e2=2,3
c1,c2=Fraction(1,e1),-Fraction(1,e2)
require(e1*c1+e2*c2 == 0, 'aggregate trace cancellation')
require(c1 != 0 and c2 != 0, 'both individual principal parts survive')

# Genuine native polynomial automorphism: generic source is exactly K[q].
x,y,p,q=sy.symbols('x y p q')
P=x+y**2
Q=y+P**3
gx=p-(q-p**3)**2
gy=q-p**3
require(sy.expand(sy.det(sy.Matrix([P,Q]).jacobian([x,y]))) == 1,'native Jacobian')
require(sy.expand(gx.subs({p:P,q:Q})) == x,'inverse source x')
require(sy.expand(gy.subs({p:P,q:Q})) == y,'inverse source y')
require(sy.expand(P.subs({x:gx,y:gy}, simultaneous=True)) == p,'inverse target p')
require(sy.expand(Q.subs({x:gx,y:gy}, simultaneous=True)) == q,'inverse target q')

result={'status':'PASS','scope':'finite calibrations; universal principal-parts argument is in the note',
        'python':platform.python_version(),'sympy':sy.__version__,'assertions':checks,
        'e_range':[1,9],'r_range':[0,8],
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'lattice_rows_sha256':hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()}
print(json.dumps(result,indent=2))
