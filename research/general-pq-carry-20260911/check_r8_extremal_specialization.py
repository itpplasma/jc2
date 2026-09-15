#!/usr/bin/env python3
"""AUTHOR PROOF regression for the extremal-specialization theorem.
Frozen: actual d4 Froberg window 0..14, stopping 15..18, both residues;
all prefix kernels vanish through 14, but the stated artificial
Froberg-matching control fails stepwise MR at target weight 15.
The p*x control must refute bare modular nonmembership transfer.
Requires the earlier sibling check_r8_resj_maximal_rank.py constructor.
No Groebner bases, network, floating point ranks or all-d extrapolation.
"""
from functools import lru_cache
from time import perf_counter
import signal
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.polys.rings import ring
from check_r8_resj_maximal_rank import build

COUNT = 0
START = perf_counter()


def require(name, condition):
    global COUNT
    if not condition:
        raise AssertionError('FAIL: '+name)
    COUNT += 1
    print('PASS: '+name, flush=True)


def alarm(_s, _f):
    raise TimeoutError('58-second deadline exceeded')


@lru_cache(None)
def monomials(ws, t):
    if t < 0:
        return ()
    if not ws:
        return ((),) if t == 0 else ()
    return tuple((a,)+b for a in range(t//ws[0]+1)
                 for b in monomials(ws[1:], t-a*ws[0]))


def raw_series(ws, es, N):
    h = [1]+[0]*N
    for w in ws:
        for t in range(w, N+1):
            h[t] += h[t-w]
    for e in es:
        for t in range(N, e-1, -1):
            h[t] -= h[t-e]
    return h


def matrix(ws, forms, t, K):
    mm = monomials(ws, t)
    index = {a: i for i, a in enumerate(mm)}
    out = []
    for e, f in forms:
        for a in monomials(ws, t-e):
            out.append({index[tuple(x+y for x, y in zip(a, b))]: k
                        for b, k in f.items() if k})
    return DomainMatrix({i: row for i, row in enumerate(out)},
                        (len(out), len(mm)), K)


def hilbert(ws, forms, N, K):
    return [len(monomials(ws, t))-len(matrix(ws, forms, t, K).rref()[1])
            for t in range(N+1)]


def mod_coeff(a, w, p):
    value = 0
    for z in a.to_list():
        den = int(z.denominator) % p
        if not den:
            raise ArithmeticError('Undefined coefficient reduction')
        value = (value*w+int(z.numerator)*pow(den, -1, p)) % p
    return value


def check_actual():
    R, variables, polynomials, b = build(4)
    ws, p, D, N = (1, 2, 4), 30071, 14, 18
    forms = list(sorted(polynomials.items()))
    expected = raw_series(ws, [e for e, _ in forms], N)
    require('formal d4 cutoff is 14',
            all(v > 0 for v in expected[:15]) and expected[15] <= 0)
    exact = hilbert(ws, forms, N, R.domain)
    require('independent exact d4 full Hilbert match',
            exact[:15] == expected[:15] and exact[15:] == [0]*4)
    for w in s.sqrt_mod(12, p, all_roots=True):
        F = s.GF(p)
        reduced = [(e, {a: F(mod_coeff(z, int(w), p)) for a, z in f.items()})
                   for e, f in forms]
        hs = hilbert(ws, reduced, N, F)
        require(f'actual d4 residue {w}: whole initial Euler window',
                hs[:15] == expected[:15])
        require(f'actual d4 residue {w}: COMPLETE stopping window', hs[15:] == [0]*4)
        require(f'actual d4 residue {w}: extremal rank sandwich', hs == exact)
        old = [len(monomials(ws, t)) for t in range(N+1)]
        for i, (e, _) in enumerate(reduced, 1):
            new = hilbert(ws, reduced[:i], D, F)
            kernel = [new[t]-old[t]+(old[t-e] if t >= e else 0)
                      for t in range(D+1)]
            require(f'actual d4 residue {w}: prefix {i} kernel vanishes through D',
                    kernel == [0]*(D+1))
            old = new
        # A monomial and the designated b^2 are outside at top weight.
        M = matrix(ws, reduced, D, F)
        rank = len(M.rref()[1]); mm = monomials(ws, D)
        vec = [{mm.index((0, 7, 0)): F.one}]
        target = DomainMatrix({0: vec[0]}, (1, len(mm)), F)
        require(f'actual d4 residue {w}: q2^7 nonmembership witness',
                len(M.vstack(target).rref()[1]) == rank+1)
    M = matrix(ws, forms, D, R.domain)
    target = DomainMatrix({0: {monomials(ws, D).index((0, 7, 0)): R.domain.one}},
                         (1, len(monomials(ws, D))), R.domain)
    require('q2^7 nonmembership verified separately in characteristic zero',
            len(M.vstack(target).rref()[1]) == len(M.rref()[1])+1)


def divides(a, b):
    return all(x <= y for x, y in zip(a, b))


def first_defect(ws, generators, N):
    es = [sum(x*y for x, y in zip(a, ws)) for a in generators]
    hs = []; zeros = []
    old_generators = []
    for a, e in zip(generators, es):
        z = []
        for t in range(N+1):
            z.append(sum(not any(divides(g, m) for g in old_generators)
                         and any(divides(g, tuple(x+y for x, y in zip(a, m)))
                                 for g in old_generators)
                         for m in monomials(ws, t-e)))
        zeros.append(z)
        old_generators.append(a)
    final = [sum(not any(divides(g, a) for g in generators)
                 for a in monomials(ws, t)) for t in range(N+1)]
    expected = raw_series(ws, es, N)
    correction = [0]*(N+1)
    for i, z in enumerate(zeros):
        term = z[:]
        for e in es[i+1:]:
            for t in range(N, e-1, -1):
                term[t] -= term[t-e]
        correction = [x+y for x, y in zip(correction, term)]
    require(f'first-defect identity for {generators}',
            correction == [x-y for x, y in zip(final, expected)])
    delta = next(t for t in range(N+1) if any(z[t] for z in zeros))
    require(f'first discrepancy positive at {delta}',
            final[:delta] == expected[:delta] and
            final[delta]-expected[delta] == sum(z[delta] for z in zeros) > 0)


def check_above_cutoff():
    R, u, v, c = ring('u,v,c', s.QQ)
    fs = [(8, c*c), (9, u**9), (10, v**5),
          (11, c*u*(u*u+v)**3), (12, u**4*v**4+c*u**8)]
    hs = [hilbert((1, 2, 4), fs[:i], 24, s.QQ) for i in (3, 4, 5)]
    raw = raw_series((1, 2, 4), (8, 9, 10, 11, 12), 24)
    require('hostile control: lengths 90,72,66', [sum(h) for h in hs] == [90, 72, 66])
    require('hostile control: final Froberg initial window and stopping',
            hs[2][:15] == raw[:15] and hs[2][15:] == [0]*10)
    require('hostile control: rank 3 instead of 4 at target 15',
            hs[0][15]-hs[1][15] == 3 and hs[0][4] == hs[0][15] == 4)


def main():
    if hasattr(signal, 'SIGALRM'):
        signal.signal(signal.SIGALRM, alarm); signal.alarm(58)
    first_defect((1, 2), [(2, 0), (1, 1), (0, 2)], 30)
    first_defect((1, 2), [(3, 0), (0, 3), (2, 1)], 30)
    p = 5
    require('p*x: modular nonmembership need not lift without extremality',
            s.Matrix([[p]]).rank() == 1 and
            DomainMatrix([[s.GF(p)(p)]], (1, 1), s.GF(p)).rank() == 0)
    require('p*x: residue initial Euler match FAILS in degree one',
            raw_series((1,), (1,), 2)[1] == 0 and len(monomials((1,), 1)) == 1)
    check_actual()
    check_above_cutoff()
    elapsed = perf_counter()-START
    require('runtime below 60 seconds', elapsed < 60)
    if hasattr(signal, 'SIGALRM'):
        signal.alarm(0)
    print(f'SUCCESS: {COUNT} checks; {elapsed:.3f} seconds; uniform MR not asserted.')


if __name__ == '__main__':
    main()
