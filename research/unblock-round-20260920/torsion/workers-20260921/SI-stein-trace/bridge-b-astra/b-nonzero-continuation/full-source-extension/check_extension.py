#!/usr/bin/env python3
"""Exact finite census, infinity chart maps, and fixed-word obstruction.

SymPy supplies polynomial Euclidean algorithms/resultants over QQ. The
topological application of Nori and the based end inclusion are proved
in proof.md, not certified by this arithmetic executable.
"""

import platform
import sympy as sp


def permutation(cycles, degree=9):
    out = list(range(degree))
    for cycle in cycles:
        for i, item in enumerate(cycle):
            out[item] = cycle[(i + 1) % len(cycle)]
    return tuple(out)


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def power(a, n):
    if n < 0:
        return power(inverse(a), -n)
    out = tuple(range(len(a)))
    for _ in range(n):
        out = compose(a, out)
    return out


def cycles(a):
    seen, result = set(), []
    for i in range(len(a)):
        if i in seen:
            continue
        cycle, j = [], i
        while j not in seen:
            seen.add(j)
            cycle.append(j)
            j = a[j]
        result.append(tuple(cycle))
    return result


def main():
    T, z, u, v = sp.symbols("T z u v")
    QQ = sp.Rational
    p = T**12 + T**7
    q = T**16 + QQ(4, 3)*T**11 + QQ(2, 9)*T**6 - QQ(4, 81)*T
    auxiliary = sp.Poly(q**3 - p**4 + QQ(5, 81)*p*q, T)
    assert auxiliary.degree() == 23
    assert sp.gcd(sp.diff(p, T), sp.diff(q, T)) == 1
    assert sp.rem(sp.diff(q, T), 12*T**5+7, T) == QQ(80, 81)
    assert sp.rem(q, T**5+1, T) == QQ(5, 81)*T

    numerator, denominator = z**7-1, 1-z**12
    raw = sp.expand(81*(1-z**16)*numerator**3
                    +108*(1-z**11)*numerator**2*denominator
                    +18*(1-z**6)*numerator*denominator**2
                    -4*(1-z)*denominator**3)
    F = (5*z**18-z**17-4*z**16+25*z**14-5*z**13-2*z**12
         +27*z**11+30*z**10-15*z**9+30*z**8+27*z**7-2*z**6
         -5*z**5+25*z**4-4*z**2-z+5)
    assert raw == sp.expand((z-1)**4*(z+1)**5*(z**2+1)**5*F)
    assert sp.gcd(F, sp.diff(F, z)) == 1
    assert sp.gcd(F, z*(z-1)*denominator*numerator) == 1
    R = sp.Poly(sp.resultant(F, u*denominator-numerator, z), u)
    content, primitive = R.primitive()
    assert content == 135 and primitive.degree() == 18
    expected_coefficients = [
        1853020188851841, 15373204529733792, 55626191787151836,
        114197558780727540, 144309568339139580, 112810892518725048,
        50415207996676896, 8930963815653168, -1546424180154720,
        -602087280287040, 74603330451648, 20889763785216,
        -1215073265472, -436919909760, 40776410880,
        7245282816, -750117888, -74594304, 12800000,
    ]
    assert primitive.all_coeffs() == expected_coefficients
    assert sp.gcd(primitive, primitive.diff()).degree() == 0

    # Independent tangent-vector oracle from the original p',q'.
    u_of_z = numerator/denominator
    def q_derivative(w):
        return 16*w**3 + QQ(44, 3)*w**2 + QQ(4, 3)*w - QQ(4, 81)
    wedge = sp.cancel((12*u_of_z+7)*q_derivative(z**5*u_of_z)
                      -z**6*(12*z**5*u_of_z+7)*q_derivative(u_of_z))
    wedge_num, wedge_den = sp.fraction(wedge)
    assert sp.gcd(F, wedge_num) == sp.gcd(F, wedge_den) == 1
    assert sp.degree(wedge_num, z) == 38
    pair_count = sp.degree(F, z)*5
    assert pair_count == 90

    # Actual rational chart maps at infinity, including boundary flags.
    A = 1+QQ(4, 3)*v**5+QQ(2, 9)*v**10-QQ(4, 81)*v**15
    a, b = sp.cancel(v**4*(1+v**5)/A), sp.cancel(v**16/A)
    bd_a, bd_b = False, True
    def leading(f):
        num, den = sp.fraction(sp.cancel(f))
        np, dp = sp.Poly(num, v), sp.Poly(den, v)
        ni = min(m[0] for m in np.monoms())
        di = min(m[0] for m in dp.monoms())
        return ni-di, np.nth(ni)/dp.nth(di)
    rows, multiplicities = [], []
    while True:
        oa, ca = leading(a)
        ob, cb = leading(b)
        assert oa > 0 and ob > 0
        rows.append((int(oa), int(ob), bd_a, bd_b))
        if min(oa, ob) == 1 and int(bd_a)+int(bd_b) == 1:
            if (bd_a and oa == 1) or (bd_b and ob == 1):
                break
        multiplicities.append(min(oa, ob))
        assert len(multiplicities) <= 20, "unexpected chart sequence"
        if oa <= ob:
            b, bd_a = sp.cancel(b/a), True
            order, constant = leading(b)
            if order == 0:
                b, bd_b = sp.cancel(b-constant), False
        else:
            a, bd_b = sp.cancel(a/b), True
            order, constant = leading(a)
            if order == 0:
                a, bd_a = sp.cancel(a-constant), False
    expected_rows = [
        (4,16,False,True), (4,12,True,True), (4,8,True,True),
        (4,4,True,True), (4,20,True,False), (4,16,True,False),
        (4,12,True,False), (4,8,True,False), (4,4,True,False),
        (4,5,True,False), (4,1,True,False), (3,1,True,True),
        (2,1,True,True), (1,1,True,True), (1,5,True,False),
    ]
    assert rows == expected_rows
    assert multiplicities == [4]*10+[1]*4
    square_sum = sum(m*m for m in multiplicities)
    delta = sum(m*(m-1)//2 for m in multiplicities)
    strict_square = 16**2-square_sum
    assert sum(multiplicities) == 44 and square_sum == 164
    assert delta == 60 and strict_square == 92
    nodes = pair_count//2
    assert 15*14//2-delta == nodes == 45
    assert strict_square-2*nodes == 3*16-2-sum(multiplicities) == 2

    # The frozen end group, its actual abelianization, and the killed word.
    identity = tuple(range(9))
    x = permutation([(0,1,2),(3,4,5),(6,7,8)])
    y = permutation([(1,2,3,4),(5,6,7,8)])
    t = permutation([(0,1)])
    qc = permutation([(1,3,6,5)])
    h0, h = power(x,3), power(qc,4)
    assert h0 == power(y,4) == h == identity
    m0, bperm = compose(x,inverse(y)), compose(qc,t)
    assert compose(power(bperm,4),inverse(h)) == m0
    assert compose(power(bperm,-23),power(h,6)) == compose(h0,power(m0,-12))
    word = compose(m0,power(t,-4))
    assert cycles(word) == [(0,1,5,6,3),(2,),(4,),(7,),(8,)]
    assert word != identity
    exponents = dict(t=1,m0=4,x=16,y=12,h0=48,qc=23,h=92,b=24)
    assert 3*exponents['x'] == 4*exponents['y'] == exponents['h0']
    assert exponents['x']-exponents['y'] == exponents['m0']
    assert 4*exponents['qc'] == exponents['h']
    assert exponents['qc']+exponents['t'] == exponents['b']
    assert 4*exponents['b']-exponents['h'] == exponents['m0']
    assert -23*exponents['b']+6*exponents['h'] == 0
    assert exponents['h0']-12*exponents['m0'] == 0
    assert exponents['h']-92*exponents['t'] == 0
    assert exponents['m0']-4*exponents['t'] == 0

    # Positive factoring control: any chosen permutation of m gives the
    # cyclic end action. A transposition gives a nontransitive nine-sheet
    # action, correctly not excluded as a bare factoring representation.
    cyclic = {name: power(t, exponent) for name, exponent in exponents.items()}
    assert compose(cyclic['m0'],power(cyclic['t'],-4)) == identity
    assert power(cyclic['x'],3) == power(cyclic['y'],4) == cyclic['h0']
    assert compose(power(cyclic['b'],4),inverse(cyclic['h'])) == cyclic['m0']
    assert power(cyclic['qc'],4) == cyclic['h']

    # Mutations isolate the hypotheses rather than merely compare files.
    assert sp.gcd(F**2, sp.diff(F**2,z)) != 1   # Repeated pair scheme.
    assert sp.gcd(primitive**2,(primitive**2).diff()).degree() > 0
    assert rows[-2][2:] == (True,True)          # Omitting terminal blowup.
    assert 16**2-sum(m*m for m in multiplicities[:-1])-2*nodes != 2
    assert strict_square-2*(nodes+1) == 0      # Non-strict margin not enough.
    assert compose(m0,power(t,-3)) != word     # Wrong cable winding.
    assert compose(x,inverse(y)) != power(t,4) # Frozen action not cyclic.

    print(f"Python {platform.python_version()}; SymPy {sp.__version__}; exact QQ arithmetic")
    print("PASS: finite birational immersion; no zero-parameter off-diagonal pair")
    print("PASS: degree-18 squarefree ratio polynomial; all excluded factors are units")
    print("PASS: degree-18 squarefree t^5 resultant; 90 ordered pairs; no triple images")
    print("PASS: independent original-tangent wedge gcd; exactly 45 ordinary nodes")
    print(f"INFINITY MULTIPLICITIES: {multiplicities}")
    print("PASS: 14 actual blowups, full boundary flags, terminal smooth transverse chart")
    print("GEOMETRY: degree=16, delta_infty=60, Ctilde^2=92, nodes=45, Nori margin=2")
    print(f"FIXED KERNEL WORD: m0*t^(-4); frozen image cycles={cycles(word)}")
    print("PASS: all generator linking exponents and positive cyclic-action control")
    print("PASS: repeated-root, triple-value, terminal-blowup, strictness, and winding mutations rejected")
    print("NON-CLAIM: computation does not certify Nori's theorem or a node-by-node van Kampen derivation")


if __name__ == '__main__':
    main()
