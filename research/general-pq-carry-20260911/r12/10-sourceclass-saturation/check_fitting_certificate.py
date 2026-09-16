#!/usr/bin/env python3
"""Exact additional P11-P13 checks for 004; no generic-minor inversion."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import platform
import time
import sympy as sp

HERE=Path(__file__).resolve().parent
START=time.perf_counter()
checks=[]
p,eps,kappa,u,v,a,b=sp.symbols('p epsilon kappa u v a b')


def eq(label,lhs,rhs=0):
    passed=sp.expand(lhs-rhs)==0
    checks.append({'label':label,'pass':passed})
    print(('PASS ' if passed else 'FAIL ')+label)
    if not passed: raise AssertionError(label)


def power_remainder(expr,ea,eb):
    return sp.expand(sp.rem(sp.rem(sp.expand(expr),a**ea,a),b**eb,b))


T=sp.Matrix([[p,1-p],[0,eps]])
bsource=sp.Matrix([0,kappa])
D=T.det()
z1=sp.Matrix.hstack(T[:,0],bsource).det()
z2=sp.Matrix.hstack(T[:,1],bsource).det()
eq('full T determinant',D,p*eps)
eq('first source minor',z1,p*kappa)
eq('second source minor',z2,(1-p)*kappa)
eq('aggregate source minors cover kappa',z1+z2,kappa)
eq('nilpotent determinant witness',D**2,p*p*eps*eps)
w=bsource-T*sp.Matrix([u,v])
A=D*(v-u)
eq('all-residual linear identity',w[1]-eps*w[0],kappa-A)
eq('full nilpotent Fitting saturation certificate',(kappa+A)*(w[1]-eps*w[0])+p*p*eps*eps*(v-u)**2,kappa*kappa)

# P12: generic SYMBOLS, not a specialization or a generic-minor localization.
X=sp.Matrix(3,3,sp.symbols('x0:9'))
y=sp.Matrix(sp.symbols('y0:3'))
coeff=sp.Matrix(sp.symbols('c0:3'))
res=y-X*coeff
source_det=sp.Matrix.hstack(X[:,0],X[:,1],y).det()
original_sum=sum(coeff[j]*sp.Matrix.hstack(X[:,0],X[:,1],X[:,j]).det() for j in range(3))
residual_det=sp.Matrix.hstack(X[:,0],X[:,1],res).det()
eq('symbolic three-row determinant transport',source_det,original_sum+residual_det)
cofactor_matrix=sp.Matrix.hstack(X[:,0],X[:,1],y)
cofactors=[cofactor_matrix.cofactor(i,2) for i in range(3)]
eq('symbolic determinant retains every residual',residual_det,sum(cofactors[i]*res[i] for i in range(3)))
rows=[0,2]
source_minor=sp.Matrix.hstack(X.extract(rows,[0]),y.extract(rows,[0])).det()
minor_sum=sum(coeff[j]*sp.Matrix.hstack(X.extract(rows,[0]),X.extract(rows,[j])).det() for j in range(3))
minor_residual=sp.Matrix.hstack(X.extract(rows,[0]),res.extract(rows,[0])).det()
eq('rectangular selected-row determinant transport',source_minor,minor_sum+minor_residual)

for ea,eb in ((2,3),(3,4),(1,5)):
    exponent=ea+eb-1
    A=a*u+b*v
    eq(f'power ideal exact nilpotence {ea},{eb}',power_remainder(A**exponent,ea,eb))
    expected=sp.binomial(exponent-1,ea-1)*a**(ea-1)*b**(eb-1)*u**(ea-1)*v**(eb-1)
    eq(f'smaller exponent survives exactly {ea},{eb}',power_remainder(A**(exponent-1),ea,eb),expected)
    qa,qb=sp.Integer(0),sp.Integer(0)
    for (pa,pb),coefficient in sp.Poly(sp.expand(A**exponent),a,b).terms():
        if pa>=ea: qa+=coefficient*a**(pa-ea)*b**pb
        elif pb>=eb: qb+=coefficient*a**pa*b**(pb-eb)
        else: raise AssertionError('Nilpotent exponent failed')
    eq(f'literal power ideal witnesses {ea},{eb}',qa*a**ea+qb*b**eb,A**exponent)
    Se=sum((2*kappa**2)**(exponent-1-j)*A**j for j in range(exponent))
    eq(f'aggregate certificate with q=2 and c=2 {ea},{eb}',((2*kappa**2-A)*Se+qa*a**ea+qb*b**eb)/2**exponent,kappa**(2*exponent))

summary={'status':'PASS','new_assertions':len(checks),'failures':0,
         'python':platform.python_version(),'sympy':sp.__version__,
         'seconds':round(time.perf_counter()-START,3),
         'scope':'Exact regressions for conditional Fitting certificate theorem; no universal H9/H10 producer or independent review.',
         'file_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'checks':checks}
(HERE/'fitting-results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(f"TOTAL {len(checks)} ADDITIONAL PASS, 0 FAIL; {summary['seconds']} seconds")
