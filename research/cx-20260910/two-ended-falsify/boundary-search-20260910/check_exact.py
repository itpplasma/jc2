"""Cross-check the exact-QQ boundary matrix against the modular compiler."""
import json
from fractions import Fraction as Q
from pathlib import Path

import boundary_search as modular
import exact_exhaustive as exact


def reduce_fraction(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def main():
    cases = []
    for beta, s, cd, cl, dpos, lpos, epos in (
        (9, 5, 1, -1, 0, 2, None),
        (9, 5, -1, 1, 4, 1, 8),
        (11, 6, 1, 1, 7, 3, None),
        (11, 6, -1, -1, 2, 5, 10),
    ):
        D = [0] * beta
        D[dpos] = cd
        D.append(1)
        L = [0] * s
        L[lpos] = cl
        L.append(1)
        E = [0] * beta
        if epos is not None:
            E[epos] = 1
        A = exact.add_int(exact.power_int(D, 6),
                          exact.add_int(exact.mul_int(L, D), E))
        matrix = exact.exact_matrix(A, beta)
        prime = 1009
        reduced = [[reduce_fraction(value, prime) for value in row]
                   for row in matrix]
        modular_A = [value % prime for value in A]
        assert reduced == modular.tail_matrix(modular_A, beta, prime)
        ok, rank, defects = exact.exact_consistent(matrix)
        assert not ok and rank == len(modular.UNKNOWN) and defects > 0
        cases.append({'beta': beta, 's': s, 'rank': rank,
                      'inconsistent_rows': defects})
    result = {'status': 'PASS', 'checks': 12, 'cases': cases,
              'scope': 'Independent Fraction QQ recurrence reduced modulo 1009 '
                       'against the modular recurrence; not a JC2 proof.'}
    path = Path(__file__).with_name('check-exact.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
