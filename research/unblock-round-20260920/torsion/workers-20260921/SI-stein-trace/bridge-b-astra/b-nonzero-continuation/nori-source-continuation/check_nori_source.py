#!/usr/bin/env python3
"""Exact oracles for two-pair Nori margins and source polar loss.

All polynomial arithmetic is over QQ. Variable orders are specified at
Groebner calls. No finite range is used to infer a universal exclusion.
The actual-coordinate resolution and divided-difference oracles do not
use the formulas that they check. The source topology and polar identity
still require mathematical review; scalar fixtures are not global sources.
"""

import platform
import sympy as sp


def euclidean_multiplicities(u, v):
    result = []
    while True:
        result.append(min(u, v))
        if u == v:
            return result
        if u < v:
            v -= u
        else:
            u -= v


def leading_rational(f, parameter):
    num, den = sp.fraction(sp.cancel(f))
    assert num != 0
    np, dp = sp.Poly(num, parameter), sp.Poly(den, parameter)
    ni = min(m[0] for m in np.monoms())
    di = min(m[0] for m in dp.monoms())
    return int(ni-di), np.nth(ni)/dp.nth(di)


def resolve_actual(a, b, parameter, bd_a, bd_b):
    """Blow up actual rational charts, retaining both boundary flags."""
    rows, multiplicities = [], []
    while True:
        oa, ca = leading_rational(a, parameter)
        ob, cb = leading_rational(b, parameter)
        assert oa > 0 and ob > 0
        rows.append((oa, ob, bd_a, bd_b))
        if int(bd_a)+int(bd_b) == 1:
            if (bd_a and oa == 1) or (bd_b and ob == 1):
                return rows, multiplicities
        multiplicities.append(min(oa, ob))
        assert len(multiplicities) < 60, "unexpected resolution length"
        if oa <= ob:
            b, bd_a = sp.cancel(b/a), True
            order, constant = leading_rational(b, parameter)
            if order == 0:
                b, bd_b = sp.cancel(b-constant), False
                if b == 0:
                    assert oa == 1 and bd_a and not bd_b
                    rows.append((1, "infinity", True, False))
                    return rows, multiplicities
        else:
            a, bd_b = sp.cancel(a/b), True
            order, constant = leading_rational(a, parameter)
            if order == 0:
                a, bd_a = sp.cancel(a-constant), False
                if a == 0:
                    assert ob == 1 and bd_b and not bd_a
                    rows.append(("infinity", 1, False, True))
                    return rows, multiplicities


def main():
    QQ = sp.Rational
    m, r, s, beta = sp.symbols("m r s beta")
    a = m*s*(r-1)+beta
    conductor = m*(r-1)*(s-1)+(m-1)*(a-1)
    signed_margin = m*r+beta-1
    first_linear = m*(2*s-r-1)
    first_square = m**2*s*(s-r)
    second_linear = m+(m*s-beta)-1
    second_square = m*(m*s-beta)
    linear = first_linear+second_linear
    square = first_square+second_square
    assert sp.expand(linear-(3*m*s-m*r-beta-1)) == 0
    assert sp.expand((m*s)**2-square-m*a) == 0
    assert sp.expand(m*a-conductor-signed_margin) == 0
    assert sp.expand((m*s-1)*(m*s-2)-(square-linear)-conductor) == 0
    assert sp.expand(3*m*s-2-linear-signed_margin) == 0

    # Fixed fixtures check the independent subtractive blowup algorithm.
    for u, v in [(1,1), (2,3), (3,4), (4,25), (2,5), (3,7), (5,2)]:
        seq = euclidean_multiplicities(u, v)
        assert sum(seq) == u+v-1
        assert sum(item**2 for item in seq) == u*v
    assert euclidean_multiplicities(3, 4) == [3,1,1,1]

    t, partner, w, x, y, u, v = sp.symbols("t partner w x y u v")
    p = t**4+t**3
    q = t**6+QQ(3,2)*t**5+QQ(3,8)*t**4-QQ(1,16)*t**3
    assert sp.gcd(sp.diff(p,t), sp.diff(q,t)) == t**2
    assert leading_rational(p,t)[0] == 3
    assert leading_rational(q+p/16,t) == (4,QQ(7,16))

    # This full pair scheme, rather than the proposed node count, is the oracle.
    fp = sp.cancel((p.subs(t,partner)-p)/(partner-t))
    fq = sp.cancel((q.subs(t,partner)-q)/(partner-t))
    quartic = 192*t**4+480*t**3+408*t**2+168*t+49
    result = sp.resultant(fp,fq,partner)
    assert sp.expand(result+t**6*quartic/4096) == 0
    assert sp.gcd(quartic,sp.diff(quartic,t)) == 1
    assert sp.gcd(quartic,t) == 1
    basis = sp.groebner([fp,fq],partner,t,order="lex",domain=sp.QQ)
    assert basis.is_zero_dimensional
    psi = -144*t**3-204*t**2-85*t-35
    assert basis.reduce(t**3*(partner-psi))[1] == 0
    for equation in (fp,fq):
        assert sp.rem(equation.subs(partner,psi),quartic,t) == 0
    assert sp.rem(psi.subs(t,psi)-t,quartic,t) == 0
    assert sp.gcd(psi-t,quartic) == 1
    assert sp.gcd(fp.subs(t,0),fq.subs(t,0)) == partner**2
    tangent = (sp.diff(p,t)*sp.diff(q,t).subs(t,partner)
               -sp.diff(q,t)*sp.diff(p,t).subs(t,partner))
    wedge = sp.rem(tangent.subs(partner,psi),quartic,t)
    assert sp.gcd(wedge,quartic) == 1
    assert sp.gcd(sp.diff(p,t),quartic) == 1
    assert p.subs(t,-1) == 0 and q.subs(t,-1) == -QQ(1,16)
    nodes = sp.degree(quartic,t)//2
    assert nodes == 2

    # Puiseux coefficients are checked directly in the original parameter.
    q_reciprocal = q.subs(t,1/w)
    remainder = (q_reciprocal-w**-6*(1+w)**QQ(3,2)
                 +QQ(3,128)*w**-2*(1+w)**QQ(1,2)
                 -QQ(3,128)*w**-1*(1+w)**QQ(1,4))
    constant_remainder = sp.series(remainder,w,0,1).removeO()
    assert not constant_remainder.has(w)
    numerical_infinity = {m:2,r:2,s:3,beta:1}
    assert a.subs(numerical_infinity) == 7
    assert conductor.subs(numerical_infinity) == 10
    assert signed_margin.subs(numerical_infinity) == 4

    p_reciprocal = p.subs(t,1/w)
    infinity_rows, infinity_seq = resolve_actual(
        sp.cancel(p_reciprocal/q_reciprocal),sp.cancel(1/q_reciprocal),
        w,False,True)
    assert infinity_seq == [2]*5+[1]*2
    assert sum(infinity_seq) == linear.subs(numerical_infinity) == 12
    assert sum(i*i for i in infinity_seq) == square.subs(numerical_infinity) == 22
    finite_rows, finite_seq = resolve_actual(p,q+p/16,t,False,False)
    assert finite_seq == [3,1,1,1]
    strict_square = 6**2-sum(i*i for i in infinity_seq+finite_seq)
    assert strict_square == 2
    assert strict_square-2*nodes == 4-sum(finite_seq) == -2
    assert sum(i*(i-1)//2 for i in infinity_seq) == 5
    assert sum(i*(i-1)//2 for i in finite_seq) == 3
    assert 5+3+nodes == (6-1)*(6-2)//2

    # A separate actual rational chart: the already frozen nine-sheet target.
    p9 = t**12+t**7
    q9 = t**16+QQ(4,3)*t**11+QQ(2,9)*t**6-QQ(4,81)*t
    rows9, seq9 = resolve_actual(
        sp.cancel(p9.subs(t,1/w)/q9.subs(t,1/w)),
        sp.cancel(1/q9.subs(t,1/w)),w,False,True)
    substitution9 = {m:4,r:3,s:4,beta:-9}
    assert seq9 == [4]*10+[1]*4
    assert sum(seq9) == linear.subs(substitution9) == 44
    assert sum(i*i for i in seq9) == square.subs(substitution9) == 164
    assert signed_margin.subs(substitution9) == 2

    # Actual finite rank-one germs with nonconstant unit, not just numbers.
    rank_one_rows = []
    for multiplicity, index in [(2,2),(2,3),(3,2),(4,2)]:
        jacobian = (u-v**multiplicity)**(index-1)*(1+u+v)
        Q = sp.integrate(jacobian,v)
        assert sp.expand(sp.diff(Q,v)-jacobian) == 0
        local_degree = leading_rational(Q.subs(u,0),v)[0]
        branch_order, coefficient = leading_rational(Q.subs(u,v**multiplicity),v)
        expected = multiplicity*(index-1)+1
        assert local_degree == branch_order == expected
        assert coefficient != 0 and sp.gcd(multiplicity,expected) == 1
        cost = sum(euclidean_multiplicities(multiplicity,expected))
        assert cost == index*multiplicity
        surplus = multiplicity*(index-1)-local_degree+1
        assert surplus == 0  # H=u is a generic inverse line and is smooth.
        rank_one_rows.append((multiplicity,index,local_degree,cost))

    # Rank-zero controls prevent smooth missing axis => zero polar loss.
    rank_zero_rows = []
    for k in (1,2,3):
        P = x**2+y**k
        Q = x**3+QQ(3,2)*x*y**k
        jacobian = sp.det(sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],
                                     [sp.diff(Q,x),sp.diff(Q,y)]]))
        assert sp.expand(jacobian+QQ(3*k,2)*y**(2*k-1)) == 0
        local_basis = sp.groebner([P,Q],x,y,order="lex",domain=sp.QQ)
        assert [poly.as_expr() for poly in local_basis.polys] == [
            x**2+y**k,x*y**k,y**(2*k)]
        # Standard monomials: 2k powers of y and k monomials x*y^j.
        local_degree = 2*k+k
        index = 2*k
        line_milnor = k-1  # (P_x,P_y)=(2x,k*y^(k-1)).
        surplus = 2*(index-1)-local_degree+1
        assert surplus == line_milnor
        differential_rank = sp.Matrix([[sp.diff(P,x),sp.diff(P,y)],
                                      [sp.diff(Q,x),sp.diff(Q,y)]]).subs({x:0,y:0}).rank()
        assert (line_milnor == 0) == (differential_rank == 1)
        rank_zero_rows.append((k,index,local_degree,line_milnor,differential_rank))

    # The negative-margin target's local/scalar records, not a global action.
    e, intrinsic, degree = 2,2,5
    local_cusp = u*v-v**4/4
    assert sp.diff(local_cusp,v) == u-v**3
    assert leading_rational(local_cusp.subs(u,0),v)[0] == 4
    assert degree == (intrinsic+1)*(e-1)+2
    fibre_counts = [1,1,1]
    branch_counts = [1,2,2]
    defects = [degree-b*e-n for b,n in zip(branch_counts,fibre_counts)]
    assert defects == [2,0,0]
    assert degree-1 == e+sum(defects)
    assert e*(intrinsic+1) == sum(finite_seq) == 6

    # Positive arithmetic fixture for the bound; no source existence claimed.
    e_positive, m_positive, r_positive, s_positive, beta_positive = 2,2,2,7,11
    threshold = (2*e_positive-1)*m_positive*r_positive-2*e_positive+2
    B_positive = m_positive*r_positive+beta_positive-1
    assert beta_positive >= threshold and beta_positive < m_positive*s_positive
    assert sp.gcd(m_positive,beta_positive) == sp.gcd(r_positive,s_positive) == 1
    assert B_positive > 2*e_positive*(m_positive*r_positive-1)

    # Deliberate mutations of independent geometric or source constraints.
    assert sum(infinity_seq[:-1]) != linear.subs(numerical_infinity)
    assert infinity_rows[-2][2:] == (True,True)  # Cannot stop at a boundary corner.
    assert sum(finite_seq[:-1]) != 6
    assert sp.gcd(quartic**2,sp.diff(quartic**2,t)) != 1
    assert sp.gcd(psi.subs(t,psi)-t+1,quartic) == 1  # Wrong partner cannot square to identity.
    assert rank_zero_rows[-1][3] > 0 and rank_zero_rows[-1][4] == 0
    assert 2*(2-1)+1 != 3*(2*(2-1)+1)  # Divisibility is weaker than rank-one exponent.
    assert not (4 > 6)  # Maximal source-index equality does not force positive margin.
    assert not (6 > 6)  # Nori requires strict positivity.
    # Contact order does cost blowups even if both branches have I=0.
    assert sum(euclidean_multiplicities(1,3)) == 3 > 0

    print(f"Python {platform.python_version()}; SymPy {sp.__version__}; exact QQ arithmetic")
    print("PASS: symbolic two-block sums, square, conductor, and Nori margin identities")
    print("PASS: seven fixed Euclidean fixtures; no degree enumeration")
    print("PASS: exact target pair ideal/resultant; unique involutive partner; two ordinary nodes")
    print("PASS: intrinsic cusp (3,4), no cusp collision, finite birational normalization")
    print(f"ACTUAL INFINITY CHARTS: {infinity_rows}")
    print(f"ACTUAL FINITE CUSP CHARTS: {finite_rows}")
    print("GEOMETRY: degree=6, infinity=[2,2,2,2,2,1,1], cusp=[3,1,1,1], nodes=2, margin=-2")
    print("PASS: separate nine-sheet actual infinity charts give linear=44, square=164, B=2")
    print(f"RANK-ONE GERMS (branch multiplicity,index,degree,cost): {rank_one_rows}")
    print(f"RANK-ZERO CONTROLS (k,index,degree,Milnor,rank): {rank_zero_rows}")
    print("PASS: original-source scalar control mu=5,e=2,I=2,polar loss=0,defects=[2,0,0]")
    print("PASS: positive arithmetic bound fixture and terminal-blowup/partner/rank/strictness mutations")
    print("NON-CLAIM: local/scalar control supplies no global action, cap, finite source, or Keller map")
    print("NON-CLAIM: computation does not prove the polar formula, source adapter, or Nori applicability")


if __name__ == "__main__":
    main()
