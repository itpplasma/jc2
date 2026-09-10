#!/usr/bin/env python3
"""Run exact support-selection controls and selected original-ideal pilots."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sympy as sp
from exact_support_certificate import certify,macaulay_first_tail

def main():
    if not __debug__:raise RuntimeError('Assertions must be enabled.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--degree',type=int,default=4,choices=[2,3,4])
    parser.add_argument('--exponent',type=int,default=1)
    args=parser.parse_args()
    # A rationally solvable system can be inconsistent at BOTH selected primes.
    for p in (101,103):
        assert certify([{0:101*103}],[1],1,p)['status']=='INCONCLUSIVE'
    positive=certify([{0:2,1:3},{0:4,1:6}],[1,2],2)
    assert positive['status']=='EXACT_SOLUTION'
    negative=certify([{0:2,1:3},{0:4,1:6}],[1,3],2)
    assert negative['status']=='EXACT_OBSTRUCTION'
    # A zero coefficient column mod p must not become a false Q-obstruction.
    assert certify([{0:101}],[1],1)['status']=='INCONCLUSIVE'
    # Tampered target pairing must fail the full exact control.
    c=negative['covector']; ids=negative['rows']
    assert sum(c0*[1,3][i] for i,c0 in zip(ids,c)) != 0
    assert sum(c0*[1,2][i] for i,c0 in zip(ids,c)) == 0
    rows,rhs,labels,monomials,variables,equations,target=macaulay_first_tail(args.degree,args.exponent)
    result=certify(rows,rhs,len(labels),101)
    # Independently reconstruct the returned identity without modular state.
    if result['status']=='EXACT_OBSTRUCTION':
        cov=dict(zip(result['rows'],result['covector']))
        assert all(sum(c*rows[i].get(j,0) for i,c in cov.items())==0 for j in range(len(labels)))
        assert sum(c*rhs[i] for i,c in cov.items()) != 0
        result['functional']=[{'monomial':list(monomials[i]),'value':c} for i,c in cov.items()]
        result['conclusion']=f'r^{args.exponent} not in the original Jacobian ideal; radical membership not decided'
    elif result['status']=='EXACT_SOLUTION':
        sol=dict(zip(result['columns'],map(sp.Rational,result['coefficients'])))
        assert all(sum(v*sol.get(j,0) for j,v in row.items())==b for row,b in zip(rows,rhs))
        result['multipliers']=[{'generator_index':labels[j][0],'monomial':list(labels[j][1]),'value':str(c)} for j,c in sol.items()]
        result['conclusion']=f'r^{args.exponent} belongs to the original Jacobian ideal at this degree only'
    result.update({'degree':args.degree,'exponent':args.exponent,'row_count':len(rows),
        'column_count':len(labels),'original_generators':len(equations),'variables':[str(v) for v in variables],
        'jacobian_source_monomials':[list(a) for a,b in equations],
        'target_terms':len(sp.Poly(target,*variables).terms()),'sympy':sp.__version__,
        'support_scope':'complete indicated bidegree, all original generators',
        'script_sha256':hashlib.sha256(Path(__file__).with_name('exact_support_certificate.py').read_bytes()).hexdigest(),
        'runner_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
