"""Exact constant-row compression of the complete finite source ideal.
Inputs must be trusted local output of finite_source_elimination.py.
Every echelon row carries its derivation from the full source equations.
No universal H9 inference follows from a finite rank computation.
"""
from __future__ import annotations
import argparse, json, pickle
from pathlib import Path
from finite_source_elimination import ONE, acc, neg, mul, inv, row_statistics
BASE = Path(__file__).resolve().parent


def order(m):
    return len(m), m


def reduce_row(poly, pivots, derivation=None):
    row = dict(poly)
    proof = None if derivation is None else dict(derivation)
    while row:
        lead = max(row, key=order)
        if lead not in pivots:
            return row, proof
        old, old_proof = pivots[lead]
        scalar = row[lead]
        for m, c in old.items():
            acc(row, m, neg(mul(scalar, c)))
        if proof is not None:
            for index, c in old_proof.items():
                acc(proof, index, neg(mul(scalar, c)))
    return row, proof


def check_proof(row, proof, source):
    reconstructed = {}
    for index, factor in proof.items():
        for m, c in source[index].items():
            acc(reconstructed, m, mul(factor, c))
    if reconstructed != row:
        raise AssertionError('Source-row derivation failed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--batch', type=int, default=200)
    parser.add_argument('--restart', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.batch < 0:
        parser.error('--batch must be nonnegative')
    source = pickle.loads((BASE / 'full-source-rows.pkl').read_bytes())
    state_file = BASE / 'dual-source-state.pkl'
    if args.restart or not state_file.exists():
        queue = sorted(source, key=lambda i: (max(map(len, source[i])), len(source[i]), i))
        state = {'position': 0, 'queue': queue, 'pivots': {}, 'dependent': 0,
                 'derivations_checked': 0, 'input_count': len(source)}
    else:
        state = pickle.loads(state_file.read_bytes())
    for _ in range(args.batch):
        if state['position'] == len(state['queue']):
            break
        index = state['queue'][state['position']]
        row, proof = reduce_row(source[index], state['pivots'], {index: ONE})
        if row:
            lead = max(row, key=order)
            reciprocal = inv(row[lead])
            row = {m: mul(c, reciprocal) for m, c in row.items()}
            proof = {i: mul(c, reciprocal) for i, c in proof.items()}
            check_proof(row, proof, source)
            state['derivations_checked'] += 1
            state['pivots'][lead] = row, proof
        else:
            check_proof({}, proof, source)
            state['dependent'] += 1
            state['derivations_checked'] += 1
        state['position'] += 1
        if state['position'] % 25 == 0:
            state_file.write_bytes(pickle.dumps(state))
    state_file.write_bytes(pickle.dumps(state))
    report = {'processed': state['position'], 'input_count': len(source),
              'row_rank': len(state['pivots']), 'dependent_rows': state['dependent'],
              'source_derivations_verified': state['derivations_checked'],
              'constant_certificate': () in state['pivots'],
              'statistics': row_statistics({m: r for m, (r, p) in state['pivots'].items()})}
    if args.verify:
        if state['position'] != len(source):
            raise AssertionError('Incomplete compression')
        for row in source.values():
            reduced, _ = reduce_row(row, state['pivots'])
            if reduced:
                raise AssertionError('Lost an input source equation')
        report['all_input_rows_reduce_to_zero'] = True
        report['scope'] = 'Exact finite source ideal, not universal H9'
        (BASE / 'dual-source-results.json').write_text(json.dumps(report, indent=2) + '\n')
        echelon = {m: r for m, (r, p) in state['pivots'].items()}
        (BASE / 'dual-echelon-rows.pkl').write_bytes(pickle.dumps(echelon))
    print(json.dumps(report, indent=2))
