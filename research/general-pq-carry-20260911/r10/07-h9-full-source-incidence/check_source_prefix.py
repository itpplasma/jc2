"""Exact FULL-SOURCE recurrence for the fixed contact of notes 001--003.

Run with Python 3 and SymPy:
    python check_source_prefix.py --max-drop 12
    python check_source_prefix.py --max-drop 111 --output incidence.json

Every parameter is retained and every compatibility row is output.  A prefix
is NOT a full Keller solution.  This script does not assert a unit ideal.
Predictions were committed in 001, corrected in 002, and extended in 003.
Main pin: 2eee20e8262c66033c8242ba76061f175d71436d.
"""
import argparse
import json
from math import comb
from pathlib import Path
import sympy as sp
from source_row_field import K, ZERO, ONE, C, h, k, source_basis, columns
from source_row_field import check_first_row_falsifier


def monomial_product(a, b):
    result = dict(a)
    for variable, exponent in b:
        result[variable] = result.get(variable, 0)+exponent
    return tuple(sorted(result.items()))


class PP:
    """Sparse polynomial over the exact quadratic field; only scalar division."""
    def __init__(self, data=None):
        self.d = {m:K.co(c) for m,c in (data or {}).items() if K.co(c)}

    @staticmethod
    def co(x):
        return x if isinstance(x, PP) else PP({():K.co(x)})

    @staticmethod
    def var(name):
        return PP({((name,1),):ONE})

    def __bool__(self):
        return bool(self.d)

    def __add__(self, other):
        other = PP.co(other)
        result = self.d.copy()
        for monomial, coefficient in other.d.items():
            result[monomial] = result.get(monomial,ZERO)+coefficient
        return PP(result)

    __radd__ = __add__

    def __neg__(self):
        return PP({m:-c for m,c in self.d.items()})

    def __sub__(self, other):
        return self + -PP.co(other)

    def __rsub__(self, other):
        return PP.co(other) + -self

    def __mul__(self, other):
        other = PP.co(other)
        result = {}
        for m,a in self.d.items():
            for n,b in other.d.items():
                mn = monomial_product(m,n)
                result[mn] = result.get(mn,ZERO)+a*b
        return PP(result)

    __rmul__ = __mul__

    def __truediv__(self, coefficient):
        return self * K.co(coefficient).inverse()

    def variables(self):
        return {name for monomial in self.d for name,power in monomial}

    def to_expr(self):
        beta = sp.Symbol('beta')
        result = sp.S.Zero
        for monomial, coefficient in self.d.items():
            a = sp.Rational(coefficient.a.numerator,coefficient.a.denominator)
            b = sp.Rational(coefficient.b.numerator,coefficient.b.denominator)
            result += (a+b*beta)*sp.prod(sp.Symbol(s)**n for s,n in monomial)
        return sp.expand(result)

    def to_json(self):
        return [{'monomial':list(m),'a':str(c.a),'b':str(c.b)}
                for m,c in sorted(self.d.items())]

    def __repr__(self):
        return str(self.to_expr())


PZERO = PP()


def padd(a, b):
    result = a.copy()
    for i,x in b.items():
        result[i] = result.get(i,PZERO)+x
    return {i:v for i,v in result.items() if v}


def row_bracket(fi, gj, i, j):
    # The actual radial exponents are 3-i and 4-j, including negative values.
    result = {}
    for a,f in fi.items():
        for b,g in gj.items():
            coefficient = a*(4-j)-b*(3-i)
            if coefficient:
                key = a+b-1
                result[key] = result.get(key,PZERO)+coefficient*f*g
    return {i:v for i,v in result.items() if v}


def add_source(rows, degree, spec, coefficient):
    # Insert the WHOLE native basis column, including all forced lower rows.
    a,b,j = spec
    drop = degree-(16*a-4*b-5*j)
    for ell in range(a+1):
        r = drop+5*ell
        rows[r] = padd(rows.get(r,{}), {j+ell:comb(a,ell)*coefficient})


def solve_rows(cols, rhs, drop, gauge=True):
    # Every angular row is kept, including zero rows with nonzero forcing.
    # Native x-degree bounds imply the complete angular Jacobian degree <=27.
    count = len(cols)
    matrix = [[col.get(i,ZERO) for col in cols] for i in range(28)]
    vector = [-rhs.get(i,PZERO) for i in range(28)]
    if any(i < 0 or i >= 28 for i in rhs):
        raise AssertionError('source row outside proved angular support')
    pivots, row = [], 0
    for col in range(count):
        pivot = next((i for i in range(row,28) if matrix[i][col]),None)
        if pivot is None:
            continue
        matrix[row],matrix[pivot] = matrix[pivot],matrix[row]
        vector[row],vector[pivot] = vector[pivot],vector[row]
        unit = matrix[row][col]
        matrix[row] = [x/unit for x in matrix[row]]
        vector[row] = vector[row]/unit
        for i in range(28):
            if i != row and matrix[i][col]:
                factor = matrix[i][col]
                matrix[i] = [x-factor*y for x,y in zip(matrix[i],matrix[row])]
                vector[i] = vector[i]-vector[row]*factor
        pivots.append(col)
        row += 1
    compatibility = [x for x in vector[row:] if x]
    free = [j for j in range(count) if j not in pivots]
    solution = [PZERO for _ in range(count)]
    for j in free:
        # These THREE gauge operations were proved to preserve all marks.
        solution[j] = PZERO if gauge and drop in (1,3,4) else PP.var(f'a{drop}_{j}')
    for i,j in enumerate(pivots):
        solution[j] = vector[i]-sum((solution[f]*matrix[i][f] for f in free),PZERO)
    return solution,compatibility,free


def build(max_drop=12, gauge=True, verbose=True):
    if not 0 <= max_drop <= 111:
        raise ValueError('the exact fixed-sector full row bound is 111')
    frows,grows,porig,qorig = {},{},{},{}
    for degree,top,rows,original in [(3,h,frows,porig),(4,k,grows,qorig)]:
        for a,b,j,weight,face in source_basis(degree):
            if weight == degree:
                coefficient = PP.co(top.get(j,ZERO))
                if coefficient:
                    add_source(rows,degree,(a,b,j),coefficient)
                    original[(a,b,j)] = coefficient
    constraints,by_drop = [],{}
    for drop in range(1,max_drop+1):
        residual = {}
        for i in range(drop+1):
            residual = padd(residual,row_bracket(frows.get(i,{}),grows.get(drop-i,{}),i,drop-i))
        specs,cols = columns(drop)
        solution,compatibility,free = solve_rows(cols,residual,drop,gauge)
        constraints.extend(compatibility)
        by_drop[drop] = compatibility
        if verbose:
            print(f'drop={drop} columns={len(cols)} free={free} '
                  f'compatibilities={len(compatibility)} terms={[len(x.d) for x in compatibility]}',flush=True)
            for equation in compatibility:
                if len(equation.d) < 8:
                    print(' ',sp.factor(equation.to_expr()),flush=True)
        for spec,coefficient in zip(specs,solution):
            if not coefficient:
                continue
            component,a,b,j = spec
            rows = frows if component == 'F' else grows
            original = porig if component == 'F' else qorig
            add_source(rows,3 if component == 'F' else 4,(a,b,j),coefficient)
            original[(a,b,j)] = coefficient
    return frows,grows,porig,qorig,constraints,by_drop


def native_bracket(p, q):
    """Independent exact x,y derivative oracle in the normal source basis.

    It does not use contact row matrices, tangent coordinates, or rref.
    """
    result = {}

    def emit(a,b,j,coefficient):
        if min(a,b,j) < 0:
            raise AssertionError('nonzero derivative term with negative source exponent')
        r = min(a,b//4)
        for ell in range(r+1):
            key = (a-r,b-4*r,j+ell)
            result[key] = result.get(key,PZERO)+coefficient*comb(r,ell)

    for (a,b,j),f in p.items():
        for (c,e,k),g in q.items():
            coefficient = a*e-b*c
            if coefficient:
                emit(a+c-1,b+e-1,j+k,coefficient*f*g)
            coefficient = k*(4*a-b)-j*(4*c-e)
            if coefficient:
                emit(a+c,b+e+3,j+k-1,coefficient*f*g)
    return {i:c for i,c in result.items() if c}


def verify_prefix(result,max_drop):
    p,q,constraints = result[2],result[3],result[4]
    if constraints:
        raise ValueError('unresolved compatibility equations: no unconditional prefix identity')
    residual = native_bracket(p,q)
    residual[(0,0,0)] = residual.get((0,0,0),PZERO)+PP.co(C/4)
    residual = {key:v for key,v in residual.items() if v}
    bad = {key:v for key,v in residual.items() if 16*key[0]-4*key[1]-5*key[2] >= -max_drop}
    if bad:
        raise AssertionError(f'independent native oracle found {len(bad)} bad prefix coefficients')
    if max_drop == 12:
        assert len(p) == 21 and len(q) == 31 and len(residual) == 71
        assert max(16*a-4*b-5*j for a,b,j in residual) == -13
        parameters = set().union(*(v.variables() for v in list(p.values())+list(q.values())))
        assert parameters == {'a2_4','a5_4','a6_4'}
    return residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-drop',type=int,default=12)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--no-gauge',action='store_true')
    args = parser.parse_args()
    check_first_row_falsifier()
    # These are bounds for the WHOLE columns, not merely their first terms.
    assert min(w-5*a for a,b,j,w,face in source_basis(3)) == -44
    assert min(w-5*a for a,b,j,w,face in source_basis(4)) == -60
    result = build(args.max_drop,gauge=not args.no_gauge)
    constraints = result[4]
    if not constraints:
        residual = verify_prefix(result,args.max_drop)
        print(f'PASS independent native-source prefix; {len(residual)} remaining residual basis rows')
    else:
        print(f'{len(constraints)} exact compatibility equations retained; no emptiness claim')
    if args.output:
        payload = {'scope':'fixed (3,4,E=3,D=1) complete source sector, NOT universal H9',
                   'beta_relation':'54 beta^2-36 beta+5=0','max_drop':args.max_drop,
                   'complete_row_bound':111,'gauge':not args.no_gauge,
                   'constraints':[{'drop':drop,'equation':eq.to_json()}
                                  for drop,eqs in result[5].items() for eq in eqs]}
        args.output.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    main()
