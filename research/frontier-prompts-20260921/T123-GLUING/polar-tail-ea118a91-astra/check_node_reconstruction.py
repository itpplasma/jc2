#!/usr/bin/env python3
"""Second algebraic derivation for eta=1. Not an independent human/model review.
Solve the diagonal Euler equation in node coordinates instead of using the
binomial lifting operator. Compare the two polynomials only at the end.
"""
from __future__ import annotations
import json
from hashlib import sha256
from math import gcd
from pathlib import Path
import platform
import sympy as sp
x,y,s,t=sp.symbols('x y s t')
rows=[]
for n in range(2,10):
    for ell in range(2,8):
        if ell%n==0: continue
        D=(n-1)*ell
        for d in sorted({D,D+1,D+n-1,D+n,D+3*n}):
            if d%n==0 and d//n<=ell:
                node=(x*y)**(d//n)
                resonance=True
            else:
                terms=[sp.Rational((-1)**(ell-j)*sp.binomial(ell,j),d-n*j)
                       for j in range(ell+1)]
                theta=sum(terms)
                if not theta: raise AssertionError('zero normalization')
                node=sp.expand(sum(terms[j]*x**(d-(n-1)*j)*y**j
                                   for j in range(ell+1))/theta)
                resonance=False
            if sp.expand(node.subs(y,x**(n-1))-x**d)!=0:
                raise AssertionError('critical image not normalized')
            original=sum(n**j*sp.binomial(sp.Rational(d,n),j)*
                         s**j*t**(d-(n-1)*j) for j in range(ell+1))
            transported=sp.expand(node.subs({x:t,y:t**(n-1)+n*s}, simultaneous=True))
            if sp.expand(transported-original)!=0:
                raise AssertionError('two derivations disagree')
            E=sp.expand(x*sp.diff(node,x)-y*sp.diff(node,y))
            if resonance:
                if E!=0: raise AssertionError('resonant diagonal not killed')
            else:
                expected=(y-x**(n-1))**ell*x**(d-D)/theta
                if sp.expand(E-expected)!=0: raise AssertionError('Euler identity')
            if d==D:
                px=sp.Poly(node.subs(y,0),x)
                py=sp.Poly(node.subs(x,0),y)
                if px.is_zero or py.is_zero: raise AssertionError('nonfinite seed')
                vx=min(k[0] for k,c in px.terms())
                vy=min(k[0] for k,c in py.terms())
                if vx!=D or vy!=ell or vx+vy!=n*ell:
                    raise AssertionError('axis intersection degree')
            rows.append({'n':n,'ell':ell,'d':d,'resonant_diagonal':resonance})
report={'status':'PASS_SECOND_ALGEBRAIC_DERIVATION_NOT_INDEPENDENT_REVIEW',
        'python':platform.python_version(),'sympy':sp.__version__,
        'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'polynomial_comparisons':len(rows),'cases':rows}
Path('node-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(f'PASS: {len(rows)} polynomial comparisons from a separate node-coordinate derivation.')
print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
