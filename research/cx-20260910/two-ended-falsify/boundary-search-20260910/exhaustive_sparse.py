"""Exhaustive one-monomial coefficient search at the first changed boundary."""
import argparse
import itertools
import json
from pathlib import Path

import boundary_search as b


def vectors(length, coefficient):
    for position in range(length):
        value = [0] * length
        value[position] = coefficient
        yield position, value


def run_sector(beta, s, prime):
    records = []
    coefficients = (-1, 1)
    # Include zero E separately. D, L, and every nonzero E each receive one
    # monomial; all signs and positions are enumerated.
    for cd, cl in itertools.product(coefficients, repeat=2):
        for dpos, D in vectors(beta, cd):
            D.append(1)
            for lpos, L in vectors(s, cl):
                L.append(1)
                for epos, ce in [(None, 0),
                                 *((position, coefficient)
                                   for position in range(beta)
                                   for coefficient in coefficients)]:
                    E = [0] * beta
                    if epos is not None:
                        E[epos] = ce
                    A = b.add(b.power(D, 6, prime),
                              b.add(b.mul(L, D, prime), E, prime), prime)
                    ok, rank, defects = b.consistent(
                        b.tail_matrix(A, beta, prime), prime
                    )
                    records.append({
                        'beta': beta, 's': s, 'remainder_degree': beta + s,
                        'prime': prime, 'D_lower_position': dpos,
                        'D_lower_coefficient': cd, 'L_lower_position': lpos,
                        'L_lower_coefficient': cl, 'E_position': epos,
                        'E_coefficient': ce, 'consistent': ok,
                        'rank': rank, 'inconsistent_rows': defects,
                    })
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--prime', type=int, default=1009)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    records = run_sector(9, 5, args.prime) + run_sector(11, 6, args.prime)
    result = {
        'schema': 'jc2-boundary-sparse-exhaustive/1',
        'status': 'SEARCH_COMPLETE', 'prime': args.prime,
        'total_cases': len(records),
        'consistent_cases': sum(record['consistent'] for record in records),
        'scope': ('Exhaustive one-lower-monomial D, L, and E, all signs and '
                  'positions, with E=0 or one nonzero monomial. Modular inconsistency is '
                  'a sample exclusion; consistency is not a survivor.'),
        'records': records,
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in
                      ('status', 'prime', 'total_cases', 'consistent_cases')}))


if __name__ == '__main__':
    main()
