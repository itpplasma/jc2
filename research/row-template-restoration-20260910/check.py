#!/usr/bin/env python3
"""Exact self-checks for the row-template stress test (standard library only).

No random search, external implementation, modular-to-complex inference, or
JC2 claim. The uniform statements are proved in README.md; these are bounded
replays using rational series and an alternative binomial expansion.
"""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
from typing import Sequence

HS = (1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 0)
CHECKS = 0


def require(condition: bool, label: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def mul(a: Sequence, b: Sequence, bound: int | None = None) -> list:
    size = len(a) + len(b) - 1
    if bound is not None:
        size = min(size, bound + 1)
    result = [0] * size
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b[:size-i]):
            if y:
                result[i+j] += x*y
    return result


def power(a: Sequence, exponent: int) -> list:
    result = [1]
    for _ in range(exponent):
        result = mul(result, a)
    return result


def series(f: Sequence, exponent: F, bound: int) -> list[F]:
    """Coefficients of f(s)^exponent, from f*v' = exponent*f'*v."""
    if bound < 0:
        return []
    if not f or f[0] != 1:
        raise ValueError('A monic polynomial reversed at infinity is required')
    out = [F(1)] + [F(0)] * bound
    support = [(j, F(c)) for j, c in enumerate(f) if j and c]
    for k in range(1, bound+1):
        out[k] = sum((((exponent+1)*j-k)*c*out[k-j]
                      for j, c in support if j <= k), F(0))/k
    return out


def binomial_series(f: Sequence, exponent: F, bound: int) -> list[F]:
    """Independent polynomial-power/binomial-sum oracle; no derivative recurrence."""
    out = [F(1)] + [F(0)] * bound
    u = list(f[:bound+1]); u[0] = 0
    first = next((j for j, c in enumerate(u) if c), bound+1)
    term = [1]; coefficient = F(1)
    for k in range(1, bound//first+1):
        term = mul(term, u, bound)
        coefficient *= (exponent-k+1)/k
        for j, value in enumerate(term):
            if value:
                out[j] += coefficient*value
    return out


def monic_input(d: Sequence, p: int, remainder: Sequence) -> list:
    """d and remainder use ascending powers of t; return reversed A=D^p+R."""
    if not d or d[-1] != 1:
        raise ValueError('D must be monic')
    a = power(d, p)
    if len(remainder) >= len(a):
        raise ValueError('R must have degree below deg(D^p)')
    for k, value in enumerate(remainder):
        a[k] += value
    return list(reversed(a))


def tail_matrix(f: Sequence, p: int, q: int, beta: int,
                numerators: Sequence[int], rows: Sequence[int],
                alternative: bool = False) -> list[list[F]]:
    if not rows or min(rows) < 1:
        raise ValueError('Tail row indices must be positive')
    out = [[F(0) for _ in numerators] for _ in rows]
    oracle = binomial_series if alternative else series
    for j, r in enumerate(numerators):
        v = oracle(f, F(r, p), beta*r+max(rows))
        for i, row in enumerate(rows):
            k = beta*r+row
            if k >= 0:
                out[i][j] = v[k]
    return out


def choose(exponent: F, index: int) -> F:
    ans = F(1)
    for j in range(index):
        ans *= (exponent-j)/(j+1)
    return ans


def leading_data(p: int, q: int, beta: int, delta: int) -> list[tuple]:
    if not (p >= 2 and q > p and q % p and delta >= 1
            and beta > ((q+p-1)//p)*delta):
        raise ValueError('Outside the proved separated-order hypotheses')
    result = []
    for r in range(1-p, q+1):
        if r % p == 0:
            continue
        j = 0 if r < 0 else (r+p-1)//p
        row = (p*j-r)*beta-j*delta
        result.append((row, r, j, choose(F(r, p), j)))
    return sorted(result)


def original_rows(beta: int) -> list[int]:
    return list(range(1, 8)) + [beta, beta+2] + [k*beta for k in range(2, 6)]


def rank(matrix: Sequence[Sequence[F]]) -> int:
    a = [list(row) for row in matrix]
    count = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(count, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[pivot], a[count] = a[count], a[pivot]
        lead = a[count][j]
        a[count] = [x/lead for x in a[count]]
        for i in range(count+1, len(a)):
            multiplier = a[i][j]
            if multiplier:
                a[i] = [x-multiplier*y for x, y in zip(a[i], a[count])]
        count += 1
        if count == len(a):
            break
    return count


def triangular_check(d: Sequence, p: int, q: int, remainder: Sequence) -> dict:
    beta = len(d)-1
    delta = len(remainder)-1
    rho = F(remainder[-1])
    if not rho:
        raise ValueError('Declared leading coefficient must be nonzero')
    data = leading_data(p, q, beta, delta)
    rr = [t[0] for t in data]; exponents = [t[1] for t in data]
    require(len(set(rr)) == len(rr), 'distinct leading rows')
    require(1 <= min(rr) <= max(rr) <= p*beta-2, 'rows inside high tails')
    f = monic_input(d, p, remainder)
    matrix = tail_matrix(f, p, q, beta, exponents, rr)
    determinant = F(1)
    for i, (_, _, j, c) in enumerate(data):
        require(matrix[i][i] == c*rho**j, 'exact universal diagonal')
        determinant *= matrix[i][i]
        for k in range(i+1, len(data)):
            require(matrix[i][k] == 0, 'exact upper triangle zero')
    require(determinant != 0, 'nonzero exact determinant')
    return {'p':p, 'q':q, 'beta':beta, 'delta':delta,
            'leading_remainder':str(rho), 'rows':rr,
            'ordered_numerators':exponents, 'determinant':str(determinant)}


def quadratic_five_rows(d: Sequence, remainder: Sequence) -> dict:
    beta = len(d)-1; rho = F(remainder[2])
    rr = [beta-2, beta, 2*beta-2, 2*beta, 3*beta-4]
    f = monic_input(d, 6, remainder)
    numerators = [9-h for h in HS]
    m = tail_matrix(f, 6, 9, beta, numerators, rr)
    # The other eight columns are retained and checked to be zero here.
    kept = [5, -1, 4, -2, 9]
    for j, r in enumerate(numerators):
        if r not in kept:
            for i in range(5):
                require(m[i][j] == 0, 'inactive Magnus column zero by degree')
    small = [[row[numerators.index(r)] for r in kept] for row in m]
    diagonal = [F(5,6)*rho, F(1), F(2,3)*rho, F(1), F(3,8)*rho*rho]
    for i in range(5):
        require(small[i][i] == diagonal[i], 'five-row diagonal')
        for j in range(i+1, 5):
            require(small[i][j] == 0, 'five-row triangular structure')
    require(math.prod(diagonal) == F(5,24)*rho**4, 'five-row cofactor multiplier')
    return {'beta':beta,'rows':rr,'determinant':str(math.prod(diagonal))}


def main() -> None:
    witness_records = []; new_records = []; five_records = []; dense_witnesses = []
    for alpha, beta in [(5,9),(7,9),(5,11),(7,11)]:
        d = [0]*(beta+1); d[0]=1; d[beta-alpha]=1; d[beta]=1
        f = monic_input(d, 6, [0,0,1])
        rr = original_rows(beta)
        numerators = [9-h for h in HS]
        m = tail_matrix(f,6,9,beta,numerators,rr)
        oracle = tail_matrix(f,6,9,beta,numerators,rr,True)
        for a,b in zip(m,oracle):
            for x,y in zip(a,b): require(x == y, 'binomial versus recurrence oracle')
        col = numerators.index(7)
        require(all(row[col] == 0 for row in m), 'fixed-template zero 7/6 column')
        require(rank(m) < 13, 'fixed-template exact rank defect')
        witness_records.append({'alpha':alpha,'beta':beta,'rho':1,
                                'old_rows':rr,'old_rank_over_Q':rank(m),
                                'zero_column_exponent':'7/6'})
        new_records.append(triangular_check(d,6,9,[0,0,1]))
        five_records.append(quadratic_five_rows(d,[0,0,1]))
        # Original P=(x^alpha*y^beta+y^(beta-alpha)+1)^6+y^2.
        L = beta-alpha
        root = {(alpha,beta):1,(0,L):1,(0,0):1}
        terms = {(0,0):1}
        for _ in range(6):
            out = {}
            for (i,j),c in terms.items():
                for (k,l),v in root.items():out[i+k,j+l]=out.get((i+k,j+l),0)+c*v
            terms = out
        terms[0,2] = terms.get((0,2),0)+1
        for (i,j),c in terms.items():
            require(0 <= i <= 6*alpha and 0 <= j <= 6*beta, 'original rectangle')
            require(j-i <= 6*L, 'original signed strip')
            r = 6*L+i-j
            require(0 <= r and j <= 6*beta-r, 'scaled degree bound')
            require(j >= max(6*L-r,0), 'original descent divisibility')
        require(terms[6*alpha,6*beta] == 1, 'unique top corner coefficient')
        require(all(i != 6*alpha or j == 6*beta for i,j in terms), 'pure x row')
        require(all(j != 6*beta or i == 6*alpha for i,j in terms), 'pure y row')
        require(6*L-2 > 0, 'quadratic term invisible at x zero endpoint')
        require(F(6*L-2,6*beta-2) < F(L,beta), 'below infinity Newton face')
    # A non-high-zero witness: all six old high slots are nonzero.
    for beta in [9, 11]:
        d = [0]*(beta+1)
        for j,c in [(0,1),(2,1),(3,1),(4,3),(5,1),(beta,1)]:
            d[beta-j] += c
        f = monic_input(d,6,[0,0,1])
        rr = original_rows(beta)
        m = tail_matrix(f,6,9,beta,[9-h for h in HS],rr)
        require(all(f[j] != 0 for j in range(2,8)), 'all six high slots nonzero')
        require(all(row[1] == 0 for row in m), 'nongap 7/6 column cancellation')
        require(rank(m) == 6, 'exact nongap witness rank')
        dense_witnesses.append({'beta':beta,'D_reversed':list(reversed(d)),
                               'high_slots_2_to_7':f[2:8],
                               'old_rank_over_Q':rank(m),
                               'condition':'d4=3*d2^2; rho=1,sigma=tau=0'})
        new_records.append(triangular_check(d,6,9,[0,0,1]))
        five_records.append(quadratic_five_rows(d,[0,0,1]))
        L = beta-5
        root = {(5,beta):1,(3,beta-2):1,(2,beta-3):1,
                (1,beta-4):3,(0,L):1,(0,0):1}
        terms = {(0,0):1}
        for _ in range(6):
            out = {}
            for (i,j),c in terms.items():
                for (k,l),v in root.items():out[i+k,j+l]=out.get((i+k,j+l),0)+c*v
            terms = out
        terms[0,2] = terms.get((0,2),0)+1
        for i,j in terms:
            require(0 <= i <= 30 and 0 <= j <= 6*beta, 'nongap original rectangle')
            require(j-i <= 6*L, 'nongap signed strip')
            r = 6*L+i-j
            require(0 <= r and j <= 6*beta-r and j >= max(6*L-r,0),
                    'nongap original descent')
        require(all(i != 30 or j == 6*beta for i,j in terms), 'nongap pure x row')
        require(all(j != 6*beta or i == 30 for i,j in terms), 'nongap pure y row')
    # Closed expression for the fixed template's only potentially nonzero
    # 7/6-column entry; include nonzero linear and constant remainder terms.
    for d2,d3,d4,rho,sigma,tau in [(1,1,3,1,0,0),
                                  (1,1,F(-9,5),1,1,1),
                                  (2,-3,7,2,3,-1)]:
        beta=9; d=[0]*10; d[9]=1; d[7]=d2; d[6]=d3; d[5]=d4; d[0]=1
        m=tail_matrix(monic_input(d,6,[tau,sigma,rho]),6,9,beta,[7],original_rows(beta))
        B=rho*rho*(15*d2*d2-5*d4)-10*rho*sigma*d3-5*(sigma*sigma+2*rho*tau)*d2+tau*tau
        for row in m[:-1]:require(row[0] == 0, 'only last old row can see 7/6')
        require(m[-1][0] == F(7,72)*B, 'exact fixed-template factor')
        five_records.append(quadratic_five_rows(d,[tau,sigma,rho]))
    # Dense D, nonzero lower remainder coefficients, and degrees beyond quadratic.
    for p,q,beta,delta in [(6,9,5,2),(6,9,9,3),(6,9,11,5),
                           (2,3,5,2),(3,5,7,3),(3,7,7,2),(4,11,10,3)]:
        d = [(-1)**i*(i+1) for i in range(beta)]+[1]
        rem = [F((-1)**i*(i+1),i+2) for i in range(delta)]+[F(3,2)]
        new_records.append(triangular_check(d,p,q,rem))
        if (p,q,delta)==(6,9,2): five_records.append(quadratic_five_rows(d,rem))
    # A pure sixth power must NOT be excluded.
    d = [1,0,0,0,1,0,0,0,0,1]
    pure = tail_matrix(monic_input(d,6,[]),6,9,9,[9-h for h in HS],list(range(1,53)))
    require(rank(pure) == 5, 'pure-power rank is five, no false exclusion')
    # Boundary control: beta=2,delta=1 lies outside beta>2*delta.
    # At v=1: D=t^2-1, A=D^2+t, S=A^(3/2)-(3/8)A^(-1/2).
    f = monic_input([-1,0,1],2,[0,1])
    columns = tail_matrix(f,2,3,2,[3,-1],[1,2,3])
    tails = [[row[0]-F(3,8)*row[1]] for row in columns]
    require(tails[0][0] == 0 and tails[1][0] == 0, 'boundary control high tails')
    require(tails[2][0] == F(-1,16), 'boundary control nonzero scalar tail')
    try:
        leading_data(2,3,2,1)
    except ValueError:
        require(True,'reject boundary outside strict separation')
    else:
        raise AssertionError('bad boundary accepted')
    report={'schema':'jc2-row-template-stress/1',
            'base_commit':'086938e7b340d604db4fec182720806976794373',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'checks':CHECKS,'arithmetic':'exact fractions over Q; no modular discovery counted',
            'old_template_witnesses':witness_records,
            'non_high_zero_witnesses':dense_witnesses,
            'new_triangular_certificates':new_records,
            'five_row_certificates':five_records,
            'review':'author proof plus self-replay; not independent review',
            'scope':'low-remainder family; no full residual exclusion or JC2 solution'}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
