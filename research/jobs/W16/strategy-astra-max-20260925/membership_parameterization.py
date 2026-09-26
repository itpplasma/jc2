#!/usr/bin/env python3
"""Exact full membership parameterization of the one fixed p=4,q=6 profile."""
from pathlib import Path
import json
import sympy as sp

OUT=Path(__file__).resolve().parent
s,t,u,c=sp.symbols('s t u c')
R=s**3*(s-1)
records=[]
for degree,power,prefix in [(4,2,'a'),(6,3,'b')]:
    arrays=[]; variables=[]
    for i in range(degree):
        vs=sp.symbols(f'{prefix}{i}_0:{degree+2*i+1}')
        variables.extend(vs)
        arrays.append(sum(v*s**j for j,v in enumerate(vs)))
    arrays.append(sp.expand(R**power))
    constraints=[]
    for j in range(degree+1):
        H=sp.expand(sum((-1)**(i-j)*sp.binomial(i,j)*u**(2*i+j)*arrays[i].subs(s,1/u)
                        for i in range(j,degree+1)))
        for ell in range(1,degree+1):
            z=H.coeff(u,-ell)
            if z!=0:constraints.append(z)
    M,b=sp.linear_eq_to_matrix(constraints,variables)
    sol=next(iter(sp.linsolve((M,b),variables)))
    subs=dict(zip(variables,sol))
    coefficients=[sp.expand(f.subs(subs,simultaneous=True)) for f in arrays]
    # Independent oracle: substitute into the original source polynomial,
    # without using the H-row extraction that built the linear system.
    F=sum(f*t**i for i,f in enumerate(coefficients))
    sp.Poly(sp.expand(F.subs({s:1/u,t:u**3*c-u**2})),u,c)
    free=sorted(set().union(*(f.free_symbols for f in coefficients))-{s},key=str)
    records.append(dict(t_degree=degree,leading_power=power,leading_polynomial=str(sp.expand(R**power)),
                        unknowns_before=len(variables),membership_equations=len(constraints),
                        rank=int(M.rank()),augmented_rank=int(M.row_join(b).rank()),
                        free_parameters=len(free),free_symbols=list(map(str,free)),
                        source_coefficients=list(map(str,coefficients)),
                        degree_bound='deg_s(f_i)<=m+2i; supplied by reviewed strict-tail packet',
                        oracle='Direct original-source substitution (s,t)=(1/u,u^3*c-u^2) is polynomial in u,c'))
    print(f't degree {degree}: {len(variables)} unknowns, membership rank {M.rank()}, {len(free)} free parameters')
(OUT/'data/fixed-profile-membership.json').write_text(json.dumps(records,indent=2)+'\n')
print('Complete fixed leading-profile membership leaves',sum(r['free_parameters'] for r in records),'parameters; no nonlinear elimination attempted.')
