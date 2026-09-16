#!/usr/bin/env python3
"""Replay the exported finite certificate with Python's standard library only.

No SymPy, no imported producer code, no evaluation of expressions as Python.
Only rational polynomial constants, x/y, +, -, *, and nonnegative integer
powers are allowed in the AST parser. The envelope and every native column
are checked before the covector is evaluated.
"""
from __future__ import annotations
import argparse
import ast
import copy
from fractions import Fraction
import hashlib
import json
from pathlib import Path

Poly = dict[tuple[int, int], Fraction]

def clean(p: Poly) -> Poly:
    return {e: c for e, c in p.items() if c}

def add(p: Poly, q: Poly, sign: int = 1) -> Poly:
    ans = dict(p)
    for e, c in q.items():
        ans[e] = ans.get(e, Fraction(0)) + sign * c
    return clean(ans)

def mul(p: Poly, q: Poly) -> Poly:
    ans: Poly = {}
    for (i, j), a in p.items():
        for (k, ell), b in q.items():
            e = (i + k, j + ell)
            ans[e] = ans.get(e, Fraction(0)) + a * b
    return clean(ans)

def polynomial(text: str) -> Poly:
    def walk(node: ast.AST) -> Poly:
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return clean({(0, 0): Fraction(node.value)})
        if isinstance(node, ast.Name) and node.id in ('x', 'y'):
            return {(1, 0) if node.id == 'x' else (0, 1): Fraction(1)}
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return {e: -c for e, c in walk(node.operand).items()}
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Add):
                return add(walk(node.left), walk(node.right))
            if isinstance(node.op, ast.Sub):
                return add(walk(node.left), walk(node.right), -1)
            if isinstance(node.op, ast.Mult):
                return mul(walk(node.left), walk(node.right))
            if isinstance(node.op, ast.Pow):
                if not (isinstance(node.right, ast.Constant)
                        and type(node.right.value) is int
                        and 0 <= node.right.value <= 1000):
                    raise ValueError('Invalid or excessive polynomial exponent')
                ans = {(0, 0): Fraction(1)}
                base = walk(node.left)
                for _ in range(node.right.value):
                    ans = mul(ans, base)
                return ans
        raise ValueError('Unsupported syntax in polynomial certificate')
    return walk(ast.parse(text, mode='eval').body)

def diff(p: Poly, variable: int) -> Poly:
    out: Poly = {}
    for exponents, c in p.items():
        order = exponents[variable]
        if order:
            new = list(exponents)
            new[variable] -= 1
            out[tuple(new)] = order * c
    return out

def jac(p: Poly, q: Poly) -> Poly:
    return add(mul(diff(p, 0), diff(q, 1)),
               mul(diff(p, 1), diff(q, 0)), -1)

def verify(data: dict) -> int:
    def require(condition: bool, message: str) -> None:
        if not condition:
            raise ValueError(message)

    require(data['schema'] == 'jc2-r14-p1-native-obstruction-v1', 'Wrong schema')
    require(data['terminal_implications_closed'] == 0, 'Scope was changed')
    require(data['not_a_terminal_record'] is True, 'Terminal-record guard was changed')
    cert = data['finite_certificate']
    p = polynomial(cert['P'])
    # This exported INSTANCE, not the all-degree theorem, is frozen here.
    require(p == {(1, 0): Fraction(1), (2, 2): Fraction(1)}, 'Wrong fixed P')
    support = [tuple(e) for e in cert['Q_support']]
    rows = [tuple(e) for e in cert['complete_target_rows']]
    require(len(support) == len(set(support)), 'Repeated domain column')
    require(set(support) == {(i, j) for i in range(4) for j in range(4)},
            'Incomplete native Q rectangle')
    require(len(rows) == len(set(rows)), 'Repeated target row')
    require(set(rows) == {(i, j) for i in range(5) for j in range(5)},
            'Incomplete target envelope, including zero rows')
    raw = cert['row_weights']
    require(len(raw) == len(rows), 'Missing/duplicate covector entry')
    weights = {tuple(item['row']): Fraction(item['weight']) for item in raw}
    require(set(weights) == set(rows), 'Covector does not name the entire target')
    require(weights[(0, 0)] == Fraction(cert['source_value']) == 1,
            'Source is not separated')
    count = 0
    for column in support:
        image = jac(p, {column: Fraction(1)})
        require(set(image) <= set(rows), 'A native Jacobian coefficient was omitted')
        value = sum(weights[e] * c for e, c in image.items())
        require(value == 0, f'Column {column} is not annihilated: {value}')
        count += 1
    require(count == cert['all_Q_columns_checked'], 'Wrong recorded column count')
    return count

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path,
                        default=Path(__file__).with_name('obstruction.json'))
    args = parser.parse_args()
    content = args.certificate.read_bytes()
    data = json.loads(content)
    columns = verify(data)
    rejected = 0
    for mutation in ('weight', 'target', 'domain', 'polynomial', 'scope'):
        bad = copy.deepcopy(data)
        cert = bad['finite_certificate']
        if mutation == 'weight':
            next(v for v in cert['row_weights'] if v['row'] == [1, 2])['weight'] = '0'
        elif mutation == 'target':
            cert['complete_target_rows'].pop()
        elif mutation == 'domain':
            cert['Q_support'].pop()
        elif mutation == 'polynomial':
            cert['P'] = 'x**2*y**2 + x + y'
        else:
            bad['terminal_implications_closed'] = 1
        try:
            verify(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError(f'Corrupted certificate accepted: {mutation}')
    print(json.dumps({
        'suite': 'independent-standard-library-certificate-replay',
        'native_columns_verified': columns,
        'corruptions_rejected': rejected,
        'certificate_sha256': hashlib.sha256(content).hexdigest(),
        'failures': 0,
        'terminal_implications_closed': 0
    }, sort_keys=True))

if __name__ == '__main__':
    main()
