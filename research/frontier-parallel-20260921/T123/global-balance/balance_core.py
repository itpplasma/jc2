"""Exact signed Seifert balance; accepts marked input, never constructs a Keller source."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, prod
from typing import Sequence

Permutation = tuple[int, ...]


def positive(value: int, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


def checked_perm(values: Sequence[int]) -> Permutation:
    p = tuple(values)
    if not p or any(isinstance(x, bool) or not isinstance(x, int) for x in p):
        raise ValueError("permutation must be a nonempty integer sequence")
    if sorted(p) != list(range(len(p))):
        raise ValueError("permutation must permute range(n)")
    return p


def compose(x: Permutation, y: Permutation) -> Permutation:
    if len(x) != len(y):
        raise ValueError("unequal permutation degrees")
    return tuple(x[y[i]] for i in range(len(x)))


def power(x: Permutation, exponent: int) -> Permutation:
    if exponent < 0:
        return power(inverse(x), -exponent)
    out = tuple(range(len(x)))
    while exponent:
        if exponent & 1:
            out = compose(out, x)
        x = compose(x, x)
        exponent //= 2
    return out


def inverse(x: Permutation) -> Permutation:
    out = [0] * len(x)
    for i, j in enumerate(x):
        out[j] = i
    return tuple(out)


def cycles(x: Permutation) -> tuple[tuple[int, ...], ...]:
    unseen = set(range(len(x)))
    out = []
    while unseen:
        start = min(unseen)
        row = []
        j = start
        while j in unseen:
            unseen.remove(j)
            row.append(j)
            j = x[j]
        if j != start:
            raise ValueError("invalid permutation cycle")
        out.append(tuple(row))
    return tuple(out)


def transitive(*generators: Permutation) -> bool:
    if not generators:
        raise ValueError("generators required")
    n = len(generators[0])
    if any(len(g) != n for g in generators):
        raise ValueError("unequal degrees")
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for g in generators:
            if g[i] not in seen:
                seen.add(g[i]); todo.append(g[i])
    return len(seen) == n


@dataclass(frozen=True)
class Cap:
    normal_degree: int
    order: int
    alpha: int

    def validate(self, L: int) -> None:
        positive(L, "L")
        for val, name in ((self.normal_degree, "normal degree"),
                          (self.order, "cap order"), (self.alpha, "alpha")):
            positive(val, name)
        if self.normal_degree * self.order != L * self.alpha - 1:
            raise ValueError("canonical e*a=L*alpha-1 is not satisfied")
        if gcd(self.order, self.alpha) != 1:
            raise ValueError("nonprimitive cap")


def determinant_bareiss(rows: Sequence[Sequence[int]]) -> int:
    """Fraction-free determinant, with exact row pivoting and division checks."""
    a = [list(row) for row in rows]
    n = len(a)
    if not n or any(len(row) != n for row in a):
        raise ValueError("nonempty square matrix required")
    if any(isinstance(v, bool) or not isinstance(v, int) for row in a for v in row):
        raise ValueError("integer matrix required")
    if n == 1:
        return a[0][0]
    prev, sign = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * p - a[i][k] * a[k][j]
                if num % prev:
                    raise ArithmeticError("nonexact Bareiss division")
                a[i][j] = num // prev
            a[i][k] = 0
        prev = p
    return sign * a[-1][-1]


def filling_matrix(cones: Sequence[tuple[int, int]],
                   slopes: Sequence[tuple[int, int]]) -> list[list[int]]:
    """Presentation includes order-one pairs; dropping them loses integer twists."""
    n = len(cones) + len(slopes) + 1
    matrix = [[0] * n for _ in range(n)]
    for i, (a, b) in enumerate(tuple(cones) + tuple(slopes)):
        positive(a, "positive meridian coefficient")
        if gcd(a, b) != 1:
            raise ValueError("nonprimitive pair")
        matrix[i][i], matrix[i][-1] = a, b
        matrix[-1][i] = 1
    return matrix


def filling_summary(genus: int, cones: Sequence[tuple[int, int]],
                    slopes: Sequence[tuple[int, int]]) -> dict:
    if genus < 0:
        raise ValueError("negative genus")
    matrix = filling_matrix(cones, slopes)
    all_pairs = tuple(cones) + tuple(slopes)
    E = sum((Fraction(b, a) for a, b in all_pairs), Fraction(0))
    product = prod(a for a, _ in all_pairs)
    D = product * E
    if D.denominator != 1:
        raise ArithmeticError("nonintegral presentation determinant")
    det = determinant_bareiss(matrix)
    if abs(det) != abs(D):
        raise AssertionError("presentation and Euler determinant disagree")
    orders = tuple(a for a, _ in all_pairs if a > 1)
    chi = Fraction(2 - 2 * genus - len(orders)) + sum(
        (Fraction(1, a) for a in orders), Fraction(0))
    return {"genus": genus, "cone_orders": orders, "E": E,
            "orbifold_chi": chi, "signed_D": int(D), "matrix_det": det,
            "topological_sphere": genus == 0 and len(orders) <= 2 and abs(D) == 1}


def analyze_cover(p: int, q: int, beta_p: int, beta_q: int,
                  x_values: Sequence[int], y_values: Sequence[int],
                  missing: dict[int, Cap]) -> dict:
    """Keys of missing are minimum sheet labels of meridian cycles.

    An unspecified non-singleton cycle is an error, not an implicit retained cap.
    The input labels/caps are topology data, not certified actual-source data.
    """
    if not (2 <= p < q and gcd(p, q) == 1):
        raise ValueError("require coprime 2<=p<q")
    if q * beta_p + p * beta_q != 1:
        raise ValueError("wrong meridian/fibre sign or Bezout convention")
    x, y = checked_perm(x_values), checked_perm(y_values)
    if len(x) != len(y) or not transitive(x, y):
        raise ValueError("require equal-degree transitive action")
    n = len(x)
    identity = tuple(range(n))
    if power(x, p) != identity or power(y, q) != identity:
        raise ValueError("cone relations fail for fibre monodromy one")
    cx, cy = cycles(x), cycles(y)
    cm = cycles(inverse(compose(x, y)))
    keys = {min(c) for c in cm}
    if not set(missing).issubset(keys):
        raise ValueError("a missing cap is not attached to a meridian cycle")
    twice_g = 2 + n - len(cx) - len(cy) - len(cm)
    if twice_g < 0 or twice_g % 2:
        raise ValueError("invalid orientable covering Euler data")
    cones = [(p // len(c), beta_p) for c in cx]
    cones += [(q // len(c), beta_q) for c in cy]
    E_rel = sum((Fraction(b, a) for a, b in cones), Fraction(0))
    if E_rel != Fraction(n, p * q):
        raise AssertionError("relative Euler pullback failed")
    slopes, retained = [], 0
    for c in cm:
        key = min(c)
        if key in missing:
            cap = missing[key]
            cap.validate(p + q)
            if cap.normal_degree != len(c):
                raise ValueError("wrong cycle/normal degree")
            slopes.append((cap.order, -cap.alpha))
        else:
            if len(c) != 1:
                raise ValueError("unramified retained cap requires a singleton")
            retained += 1
            slopes.append((1, 0))
    result = filling_summary(twice_g // 2, cones, slopes)
    rhs = 2 * sum((Fraction(1, c.order) for c in missing.values()), Fraction(0))
    if result["orbifold_chi"] - (p + q) * result["E"] != rhs:
        raise AssertionError("signed global balance failed")
    result.update({"degree": n, "retained": retained, "x_cycles": cx,
                   "y_cycles": cy, "meridian_cycles": cm, "relative_E": E_rel,
                   "balance_rhs": rhs, "source_realization": "NOT_SUPPLIED",
                   "T1_source": "NOT_PROVED", "T2_source": "NOT_PROVED"})
    return result


def shape_equation(L: int, A: int, B: int, k: int,
                   delta_A: int, delta_B: int, epsilon: int) -> bool:
    if min(L, A, B) < 1 or k < 0 or epsilon not in (-1, 1):
        return False
    if delta_A not in (0, 1) or delta_B not in (0, 1):
        return False
    if (A == 1 and delta_A) or (B == 1 and delta_B):
        return False
    if gcd(A, B) != 1 or k + delta_A + delta_B == 0:
        return False
    return epsilon * L == A + B - 2*k*A*B - 2*delta_A*B - 2*delta_B*A


def classified_shape(L: int, s: int, j: int, A: int, B: int,
                     k: int, epsilon: int) -> bool:
    """Closed-form rows, independent of evaluating shape_equation."""
    if k < 0 or epsilon not in (-1, 1) or gcd(A, B) != 1:
        return False
    if (s, j) == (2, 0):
        return min(A, B) >= 2 and k >= 1 and epsilon == -1 and 2*k*A*B == L+A+B
    if (s, j) == (1, 0):
        return A == 1 and 2 <= B < L and k >= 1 and epsilon == -1 and 2*k*B == L+B+1
    if (s, j) == (1, 1):
        if not (A >= 2 and 2 <= B < L): return False
        if k == 0: return epsilon == 1 and A == L+B
        return epsilon == -1 and (2*k*B-1)*A == L-B
    if (s, j) == (0, 0):
        return A == B == 1 and k >= 1 and epsilon == -1 and 2*k == L+2
    if (s, j) == (0, 1):
        if not (A >= 2 and B == 1): return False
        if k == 0: return epsilon == 1 and A == L+1
        return epsilon == -1 and (2*k-1)*A == L-1
    if (s, j) == (0, 2):
        return A >= 2 and B >= 2 and epsilon == -1 and A+B+2*k*A*B == L
    return False
