"""Necessary exact shared-Magnus sample test; never accepts a plane map."""
import argparse
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import refine
import verify_tuple


def sample_rows(alpha, beta, a, b, coefficients, points):
    """All high tails at each z, with the SAME twelve Magnus columns."""
    f = verify_tuple.make_f(alpha, beta, a, b, list(map(F, coefficients)))
    for point in points:
        z = F(point)
        if not z:
            raise ValueError('sample points must be nonzero')
        values = [sum((v*z**j for j,v in row.items()), F(0)) for row in f]
        n, m = 6*beta, 9*beta
        rows = [[F(0)]*13 for _ in range(n-2)]
        for column, h in enumerate((*verify_tuple.HS, 0)):
            offset = m-beta*h
            series = refine.series(values, F(9-h,6), offset+n-2)
            for l in range(1,n-1):
                if offset+l >= 0:
                    rows[l-1][column] = series[offset+l]
        yield z, rows


def check(alpha, beta, a, b, coefficients, points):
    stacked = []
    used = []
    for z, rows in sample_rows(alpha,beta,a,b,coefficients,points):
        stacked.extend(rows)
        used.append(str(z))
        certificate = refine.contradiction(stacked)
        if certificate:
            if not refine.verify(stacked, certificate):
                raise ArithmeticError('invalid dual certificate')
            return {'status':'EXACT_FIXED_P_TAIL_EXCLUDED', 'points':used,
                    'certificate':certificate,
                    'scope':'necessary high tails, fixed P, all complex Magnus constants'}
    return {'status':'UNRESOLVED_SAMPLE_SURVIVOR','points':used,
            'next':'full Laurent tails including nonzero eta, Q descent, original Jacobian'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    print(json.dumps(check(**data), indent=2))
