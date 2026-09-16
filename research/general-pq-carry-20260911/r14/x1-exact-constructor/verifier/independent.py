"""Second arithmetic evaluator: Python standard library only, no compiler import.

Polynomials are sparse dictionaries over Q[T]/(f). A nonzero monic f defines
a nonzero Q-algebra. Identities verified here hold at every complex root of f;
the supplied u*dx+v*dy=1 prevents collision points from becoming equal at any
embedding. The primary evaluator additionally checks irreducibility to label
this algebra a number field. This is independent CODE, not another author.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import prod
import json
import sys

class Arithmetic:
    def __init__(self, minimum):
        self.f = tuple(F(a) for a in minimum)
        if len(self.f) < 2 or self.f[-1] != 1:
            raise ValueError('Positive-degree monic defining polynomial required')
        self.d = len(self.f)-1
        self.zero = (F(0),)*self.d
        self.one = self.value([1])

    def value(self, a):
        if isinstance(a, (int, str, F)):
            a = [a]
        coefficients = list(map(F, a))
        coefficients += [F(0)]*max(0, self.d-len(coefficients))
        for k in range(len(coefficients)-1, self.d-1, -1):
            top = coefficients[k]
            for j in range(self.d):
                coefficients[k-self.d+j] -= top*self.f[j]
        return tuple(coefficients[:self.d])

    def add(self, a, b):
        return tuple(u+v for u, v in zip(a, b))

    def neg(self, a):
        return tuple(-v for v in a)

    def mul(self, a, b):
        c = [F(0)]*(2*self.d-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                c[i+j] += u*v
        return self.value(c)

    def power(self, a, exponent):
        if exponent < 0:
            raise ValueError('Negative exponent in polynomial verifier')
        result = self.one
        while exponent:
            if exponent & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            exponent //= 2
        return result

    def table(self, rows):
        result = {}
        for i, j, c in rows:
            if type(i) is not int or type(j) is not int or min(i, j) < 0:
                raise ValueError('Native coefficient table is not polynomial')
            result[(i, j)] = self.add(result.get((i, j), self.zero), self.value(c))
        return {k: v for k, v in result.items() if v != self.zero}

    def padd(self, P, Q):
        out = dict(P)
        for k, v in Q.items():
            out[k] = self.add(out.get(k, self.zero), v)
        return {k: v for k, v in out.items() if v != self.zero}

    def pmul(self, P, Q):
        out = {}
        for (i,j), a in P.items():
            for (k,l), b in Q.items():
                key = (i+k, j+l)
                out[key] = self.add(out.get(key, self.zero), self.mul(a,b))
        return {k: v for k, v in out.items() if v != self.zero}

    def ppow(self, P, n):
        out = {(0,0): self.one}
        for _ in range(n):
            out = self.pmul(out,P)
        return out

    def derivative(self, P, axis):
        out = {}
        for ij, a in P.items():
            if ij[axis]:
                key = list(ij)
                key[axis] -= 1
                out[tuple(key)] = tuple(ij[axis]*v for v in a)
        return out

    def evaluate(self, P, point):
        out = self.zero
        for (i,j), a in P.items():
            out = self.add(out, self.mul(a, self.mul(self.power(point[0],i), self.power(point[1],j))))
        return out

    def compose(self, P, Q, R):
        out = {}
        for (i,j), a in P.items():
            term = self.pmul(self.ppow(Q,i),self.ppow(R,j))
            out = self.padd(out,{k:self.mul(a,v) for k,v in term.items()})
        return out


def verify(record):
    A = Arithmetic(record['field']['minimal_polynomial_ascending'])
    P,Q = A.table(record['P']), A.table(record['Q'])
    first = A.pmul(A.derivative(P,0), A.derivative(Q,1))
    second = A.pmul(A.derivative(P,1), A.derivative(Q,0))
    jac = A.padd(first,{k:A.neg(v) for k,v in second.items()})
    result = {'jacobian_one': jac == {(0,0): A.one}}
    if 'inverse' in record:
        g,h = map(A.table,record['inverse'])
        X,Y = {(1,0):A.one},{(0,1):A.one}
        result['four_inverse_identities'] = [A.compose(g,P,Q)==X,A.compose(h,P,Q)==Y,
                                              A.compose(P,g,h)==X,A.compose(Q,g,h)==Y]
    if 'collision' in record:
        C = record['collision']
        a,b = [tuple(A.value(c) for c in C[name]) for name in ('a','b')]
        dx,dy = A.add(a[0],A.neg(b[0])),A.add(a[1],A.neg(b[1]))
        sep = A.add(A.mul(A.value(C['u']),dx),A.mul(A.value(C['v']),dy))
        result['collision_values'] = [A.evaluate(P,a)==A.evaluate(P,b),A.evaluate(Q,a)==A.evaluate(Q,b)]
        result['non_diagonal_unit'] = sep == A.one
    result['counterexample_verified'] = (result['jacobian_one'] and
        all(result.get('collision_values',[False])) and result.get('non_diagonal_unit',False))
    return result

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf8') as handle:
        print(json.dumps(verify(json.load(handle)),indent=2))
