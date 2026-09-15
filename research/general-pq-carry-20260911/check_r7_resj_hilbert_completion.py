#!/usr/bin/env python3
"""Exact R7 completion runner (Python standard library + C++17/GMP).

Predictions: d4 reproduces (1,5,8,4) in both weighted orders; d5 tests
(1,7,30,38,14) and the previously modular overlapping shifts at weight 26.
No finite-field arithmetic is used. The d5 tier requires --extended.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def prepare_source(source: str) -> str:
    """Reorder rank-only column lists; do not alter a matrix or its field.

    Keep the independently replayable direct engine intact in the repository.
    Exact ranks are invariant under these finite column permutations. The
    transformation is explicit, checked for unique matches, and hashed.
    """
    changes = [
        ('vector<M> mons(',
         '// Column order changes no rank. Sparse columns first avoid avoidable field swell.\n'
         'int exact_rank(vector<Row> rows){stable_sort(rows.begin(),rows.end(),[](const Row&a,const Row&b){return a.size()<b.size();});Ech E;for(auto&r:rows)E.insert(move(r));return E.p.size();}\nvector<M> mons('),
        ('auto&C=Q.mul(t,v);Ech e;for(auto&r:C)e.insert(r);rank[v][t]=e.p.size();ann[v][t]=Q.h(t)-e.p.size();',
         'auto&C=Q.mul(t,v);int mr=exact_rank(C);rank[v][t]=mr;ann[v][t]=Q.h(t)-mr;'),
        ('for(auto&r:stack)joint.insert(r);int z=Q.h(t)-joint.p.size();',
         'int z=Q.h(t)-exact_rank(move(stack));'),
        ('   Ech E;for(auto&[mask,info]:blocks[i])',
         '   vector<Row>all;for(auto&[mask,info]:blocks[i])'),
        ('for(auto&r:cols)E.insert(move(r));}rk[i]=E.p.size();',
         'for(auto&r:cols)all.push_back(move(r));}rk[i]=exact_rank(move(all));'),
        ('current[t]=move(out);Ech E;for(auto&col:current[t])E.insert(col);rank+=E.p.size();',
         'current[t]=move(out);rank+=exact_rank(current[t]);'),
    ]
    for old, new in changes:
        require(source.count(old) == 1, 'Source changed: inspect rank-order transformation')
        source = source.replace(old, new)
    return source


def validate(data: dict) -> dict:
    d = data['d']
    weights, h = data['weights'], data['H']
    length = sum(h)
    require(data['characteristic'] == 0, 'Not a characteristic-zero result')
    require(data['colength'] == length, 'Colength mismatch')
    require(data['betti_ranks'] == ([1,5,8,4] if d == 4 else [1,7,30,38,14]),
            'Betti prediction REFUTED: retain the raw exact output')
    require(length == {4:66, 5:338}[d], 'Hilbert prediction REFUTED')
    betti = {int(i):{int(t):v for t,v in b.items()} for i,b in data['graded_betti'].items()}
    numerator = h[:]
    for w in weights:
        out = [0]*(len(numerator)+w)
        for i,v in enumerate(numerator):
            out[i] += v
            out[i+w] -= v
        numerator = out
    for t,coefficient in enumerate(numerator):
        require(coefficient == sum((-1)**i*b.get(t,0) for i,b in betti.items()),
                'Euler numerator mismatch')
    socle = {int(t):v for t,v in data['socle'].items()}
    require(betti[len(weights)] == {t+sum(weights):v for t,v in socle.items()},
            'Top Tor and socle mismatch')
    initial = data['initial_ideal']
    bounds = []
    for i in range(len(weights)):
        powers = [e[i] for e in initial if e[i] and sum(e)==e[i]]
        require(bool(powers), 'Initial ideal lacks a pure power')
        bounds.append(min(powers))
    staircase = [0]*len(h)
    for monomial in itertools.product(*(range(b) for b in bounds)):
        if any(all(a<=b for a,b in zip(e,monomial)) for e in initial):
            continue
        degree = sum(a*w for a,w in zip(monomial,weights))
        require(degree<len(h), 'Initial staircase exceeds the certified top weight')
        staircase[degree] += 1
    require(staircase == h, 'Independent initial-staircase mismatch')
    maximal, power_deficits = [], []
    for index,w in enumerate(weights+[2*d-1]):
        ranks = {int(t):v for t,v in data['multiplication_ranks'][index].items()}
        annihilator = {int(t):v for t,v in data['annihilators'][index].items()}
        maximal.append(all(ranks[t] == min(ht,h[t+w] if t+w<len(h) else 0)
                           for t,ht in enumerate(h)))
        require(all(ranks[t]+annihilator[t] == ht for t,ht in enumerate(h)),
                'Rank-nullity mismatch')
        powers = data['power_ranks'][index]
        blocks = {int(k):v for k,v in data['jordan_blocks'][index].items()}
        require(powers[0]==length and powers[-1]==0, 'Nilpotence trace mismatch')
        require(sum(k*v for k,v in blocks.items())==length, 'Jordan length mismatch')
        for k,rank in enumerate(powers):
            require(rank == sum(max(j-k,0)*v for j,v in blocks.items()),
                    'Jordan reconstruction mismatch')
        power_deficits.append({k:sum(min(ht,h[t+k*w]) for t,ht in enumerate(h)
                                    if t+k*w<len(h))-rank
                               for k,rank in enumerate(powers)})
    return {'single_step_maximal_rank':maximal,
            'power_maximal_rank_deficits':power_deficits,
            'nilpotence_indices':[len(r)-1 for r in data['power_ranks']],
            'socle_type':sum(socle.values()),
            'independent_checks':'PASS: Euler, socle/top Tor, complete initial staircase, rank-nullity, Jordan reconstruction'}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--degree', type=int, choices=(4,5), default=4)
    parser.add_argument('--extended', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require(args.degree == 4 or args.extended, 'Degree five requires the optional --extended tier')
    compiler = shutil.which('g++')
    require(compiler is not None, 'g++ and GMP development headers are required')
    source = Path(__file__).with_name('check_r7_resj_exact_gmp.cpp').read_text()
    compiled_source = prepare_source(source)
    results = []
    with tempfile.TemporaryDirectory(prefix='resj-exact-') as folder:
        cpp, exe = Path(folder)/'engine.cpp', Path(folder)/'engine'
        cpp.write_text(compiled_source)
        subprocess.run([compiler,'-O2','-std=c++17',str(cpp),'-lgmpxx','-lgmp','-o',str(exe)],
                       check=True, timeout=30, capture_output=True, text=True)
        flags = [[],['--full','--direct-koszul','--lex']] if args.degree == 4 else [[]]
        for options in flags:
            run = subprocess.run([str(exe),str(args.degree),*options],check=True,
                                 capture_output=True,text=True,timeout=550 if args.extended else 25)
            data = json.loads(run.stdout)
            data['term_order'] = 'weighted lex' if '--lex' in options else 'weighted reverse lex'
            data['validation'] = validate(data)
            results.append(data)
    result = {'source_sha256':hashlib.sha256(source.encode()).hexdigest(),
              'compiled_source_sha256':hashlib.sha256(compiled_source.encode()).hexdigest(),
              'scope':'Exact fixed-degree computations, both characteristic-zero embeddings; no all-d finite-colength claim',
              'results':results}
    text = json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    else:
        print(text,end='')

if __name__ == '__main__':
    main()
