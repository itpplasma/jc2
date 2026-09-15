"""Exact arithmetic and COMPLETE source-column enumeration for notes 001--003.

Fixed-contact calibration only; no assertion of universal H9.  Both embeddings
of beta are represented by Q[beta]/(54 beta**2-36 beta+5).  No numeric roots,
coefficient-dependent pivots or network access are used.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    @staticmethod
    def co(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, other):
        other = K.co(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -K.co(other)

    def __rsub__(self, other):
        return K.co(other) + -self

    def __mul__(self, other):
        other = K.co(other)
        return K(self.a*other.a-F(5,54)*self.b*other.b,
                 self.a*other.b+self.b*other.a+F(2,3)*self.b*other.b)

    __rmul__ = __mul__

    def inverse(self):
        norm = self.a**2 + F(2,3)*self.a*self.b + F(5,54)*self.b**2
        if not norm:
            raise ZeroDivisionError('zero element of the exact quadratic field')
        return K((self.a+F(2,3)*self.b)/norm, -self.b/norm)

    def __truediv__(self, other):
        return self * K.co(other).inverse()

    def __rtruediv__(self, other):
        return K.co(other) * self.inverse()

    def __pow__(self, n):
        if not isinstance(n, int):
            raise TypeError('field exponent must be an integer')
        if n < 0:
            return self.inverse() ** (-n)
        result, power = K(1), self
        while n:
            if n & 1:
                result = result * power
            power = power * power
            n //= 2
        return result

    def __bool__(self):
        return bool(self.a or self.b)

    def __repr__(self):
        return str(self.a) if not self.b else f'({self.a}+({self.b})*beta)'


ZERO, ONE, BETA = K(), K(1), K(0,1)


def poly(items):
    return {i: K.co(v) for i, v in dict(items).items() if K.co(v)}


def add(p, q):
    result = p.copy()
    for i, c in q.items():
        result[i] = result.get(i, ZERO) + c
    return poly(result)


def scale(p, c):
    return poly({i: c*v for i, v in p.items()})


def mul(p, q):
    result = {}
    for i, a in p.items():
        for j, b in q.items():
            result[i+j] = result.get(i+j, ZERO) + a*b
    return poly(result)


def diff(p):
    return poly({i-1: i*c for i, c in p.items() if i})


def rref(matrix):
    matrix = [list(row) for row in matrix]
    pivots, row = [], 0
    for col in range(len(matrix[0]) if matrix else 0):
        pivot = next((i for i in range(row, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        unit = matrix[row][col]
        matrix[row] = [x/unit for x in matrix[row]]
        for i in range(len(matrix)):
            if i != row and matrix[i][col]:
                factor = matrix[i][col]
                matrix[i] = [x-factor*y for x, y in zip(matrix[i], matrix[row])]
        pivots.append(col)
        row += 1
        if row == len(matrix):
            break
    return matrix, pivots


def kernel(matrix):
    reduced, pivots = rref(matrix)
    count = len(matrix[0]) if matrix else 0
    result = []
    for free in range(count):
        if free in pivots:
            continue
        vector = [ZERO]*count
        vector[free] = ONE
        for i, pivot in enumerate(pivots):
            vector[pivot] = -reduced[i][free]
        result.append(vector)
    return result


@lru_cache(maxsize=None)
def source_basis(r):
    """Every allowed normal column, including the fixed face/contact columns.

    Start from EVERY native rectangle monomial; its inverse normal triple is
    unique. Check every term in that normal column's native expansion. All
    coefficient restrictions here are the explicit fixed-sector marks in 001.
    """
    result = []
    for i in range(4*r+1):
        for y in range(12*r+1):
            j = min(i, y//4)
            a, b = i-j, y-4*j
            assert not a or b < 4
            native = [(a+ell, b+4*ell) for ell in range(j+1)]
            if any(4*ii-jj > 4*r or jj-2*ii > 4*r
                   or (jj-2*ii == 4*r and (ii,jj) != (4*r,12*r))
                   or (jj == 12*r and ii != 4*r) for ii,jj in native):
                continue
            weight = 16*a-4*b-5*j
            if weight > r:
                continue
            face = 4*a-b == 4*r
            if face and (a,b,j) != (r,0,3*r):
                continue
            result.append((a,b,j,weight,face))
    return tuple(sorted(result))


c = K(F(4,3))
d = K(F(2,9)) + F(4,3)*BETA
e = F(4,9)*BETA - F(4,81)
h = poly({9:1, 5:1, 1:BETA})
k = poly({12:1, 8:c, 4:d, 0:e})
C = 4*BETA*e
assert add(scale(mul(diff(h),k),4), scale(mul(h,diff(k)),-3)) == {0:C}


def L(drop, f, g):
    return add(add(scale(mul(k,diff(f)),4), scale(mul(diff(k),f),drop-3)),
               add(scale(mul(diff(h),g),4-drop), scale(mul(h,diff(g)),-3)))


def columns(drop):
    specs, result = [], []
    for component, degree in [('F',3), ('G',4)]:
        for a,b,j,weight,face in source_basis(degree):
            if weight != degree-drop or face:
                continue
            specs.append((component,a,b,j))
            term = {j:ONE}
            result.append(L(drop,term,{}) if component == 'F' else L(drop,{},term))
    return specs, result


def check_first_row_falsifier():
    assert len(source_basis(3)) == 73 and len(source_basis(4)) == 131
    assert [len(columns(r)[0]) for r in range(1,6)] == [5,5,4,5,5]
    A = K(F(5,3))-5*BETA
    f = poly({2:A})
    g = poly({1:F(4,9)*A, 5:F(4,3)*A})
    assert L(5,f,g) == {1:-C}
    f2 = poly({3:K(F(5,12))-F(3,8)*BETA, 7:F(3,4)})
    g2 = poly({2:K(F(1,6))+BETA/6, 6:K(F(37,36))-BETA/2, 10:1})
    assert not L(2,f2,g2)
    assert min(w for a,b,j,w,face in source_basis(3)) == -44
    assert min(w for a,b,j,w,face in source_basis(4)) == -60


if __name__ == '__main__':
    check_first_row_falsifier()
    print('PASS: exact legal drop-2 mode and drop-5 repair on both contact roots')
