"""Standard-library verifier for parameter-polynomial linear-mate certificates.

No imports from compiler or SymPy. Check the proposed functional against EVERY
native Q monomial, then its affine source. Parametric polynomial arithmetic
uses Fraction and exponent dictionaries, not sample points or modular tests.
"""
from fractions import Fraction
import json
import sys


def read(rows):
    out={}
    for i,j,c in rows:
        if type(i) is not int or type(j) is not int or min(i,j)<0:
            raise ValueError('Parameter exponents must be nonnegative integers')
        out[i,j]=out.get((i,j),Fraction(0))+Fraction(c)
    return {ij:c for ij,c in out.items() if c}


def add(A,B):
    C=dict(A)
    for ij,c in B.items():
        C[ij]=C.get(ij,Fraction(0))+c
    return {ij:c for ij,c in C.items() if c}


def scale(A,factor):
    return {ij:c*factor for ij,c in A.items() if c*factor}


def multiply(A,B):
    C={}
    for (i,j),a in A.items():
        for (k,l),b in B.items():
            key=i+k,j+l
            C[key]=C.get(key,Fraction(0))+a*b
    return {ij:c for ij,c in C.items() if c}


def verify(record):
    nx,ny=record['Q_rectangle']
    P=[(i,j,read(c)) for i,j,c in record['P']]
    all_rows=set()
    for k in range(nx+1):
        for l in range(ny+1):
            for i,j,c in P:
                if (i*l-j*k) and c:
                    all_rows.add((i+k-1,j+l-1))
    all_rows.add((0,0))
    answers=[]
    for certificate in record['certificates']:
        weights={(i,j):read(c) for i,j,c in certificate['row_weights']}
        if any(row not in all_rows for row in weights):
            raise ValueError('Certificate names a row absent from the full Jacobian')
        answers.append(verify_one(nx,ny,P,weights,certificate))
    return {'full_jacobian_rows':len(all_rows),'certificates':answers,'result':'PASS'}


def verify_one(nx,ny,P,weights,certificate):
    checked=0
    for k in range(nx+1):
        for l in range(ny+1):
            value={}
            for i,j,c in P:
                factor=i*l-j*k
                if factor:
                    weight=weights.get((i+k-1,j+l-1),{})
                    value=add(value,scale(multiply(c,weight),factor))
            if value:
                raise AssertionError(f'Nonzero dual column {(k,l)}: {value}')
            checked+=1
    source=scale(weights.get((0,0),{}),-1)
    if source!=read(certificate['target_scalar']):
        raise AssertionError('Incorrect affine source value')
    return {'id':certificate['id'],'all_columns_checked':checked,
            'cofactor_rows':len(weights),'result':'PASS'}


if __name__=='__main__':
    with open(sys.argv[1],encoding='utf8') as handle:
        print(json.dumps(verify(json.load(handle)),indent=2))
