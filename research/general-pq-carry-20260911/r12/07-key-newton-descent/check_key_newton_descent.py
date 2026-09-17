#!/usr/bin/env python3
"""Exact regression for R12-07; does NOT certify universal A-DESC or JC2.

Run: python3 check_key_newton_descent.py [--json results.json]
Oracle A is SymPy differentiation/substitution. Oracle B uses independent
sparse Laurent convolution over fractions.Fraction and binomial decoding.
The written all-parameter proofs, not this finite run, supply theorem scope.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import json
import platform
import sys

try:
    import sympy as S
except ImportError as exc:
    raise SystemExit("This checker requires SymPy: python3 -m pip install sympy") from exc

x, y, t, z, eps = S.symbols("x y t z eps")
Poly = dict[tuple[int, int], F]
COUNTS: dict[str, int] = defaultdict(int)


def require(group: str, condition: bool, detail: str) -> None:
    if not condition:
        raise AssertionError(f"{group}: {detail}")
    COUNTS[group] += 1


def clean(p: Poly) -> Poly:
    return {a: F(c) for a, c in p.items() if c}


def add(p: Poly, q: Poly) -> Poly:
    r = dict(p)
    for a, c in q.items():
        r[a] = r.get(a, F(0)) + c
    return clean(r)


def scale(p: Poly, c: F | int) -> Poly:
    return clean({a: v * c for a, v in p.items()})


def mul(p: Poly, q: Poly) -> Poly:
    r: Poly = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            u = (i + k, j + l)
            r[u] = r.get(u, F(0)) + a * b
    return clean(r)


def power(p: Poly, n: int) -> Poly:
    if n < 0:
        raise ValueError("Polynomial exponent must be nonnegative")
    r: Poly = {(0, 0): F(1)}
    while n:
        if n & 1:
            r = mul(r, p)
        p = mul(p, p)
        n //= 2
    return r


def derivative(p: Poly, axis: int) -> Poly:
    r: Poly = {}
    for ab, c in p.items():
        n = ab[axis]
        if n:
            v = list(ab)
            v[axis] -= 1
            r[tuple(v)] = c * n
    return clean(r)


def bracket(p: Poly, q: Poly) -> Poly:
    return add(mul(derivative(p, 0), derivative(q, 1)),
               scale(mul(derivative(p, 1), derivative(q, 0)), -1))


def sparse(expr: S.Expr, variables: tuple[S.Symbol, S.Symbol]) -> Poly:
    """Parse an already expanded rational-coefficient Laurent polynomial."""
    out: Poly = {}
    for term in S.Add.make_args(S.expand(expr)):
        if term == 0:
            continue
        powers = term.as_powers_dict()
        i, j = (int(powers.get(v, 0)) for v in variables)
        coeff = S.cancel(term / variables[0] ** i / variables[1] ** j)
        if not coeff.is_Rational:
            raise TypeError(f"Non-rational coefficient: {coeff}")
        a = (i, j)
        out[a] = out.get(a, F(0)) + F(int(S.numer(coeff)), int(S.denom(coeff)))
    return clean(out)


def chart_direct(p: Poly, centre: dict[int, int], R: int, H: int) -> Poly:
    X = {(i, 0): F(c) for i, c in centre.items()}
    X = add(X, {(R, 1): F(1)})
    out: Poly = {}
    for (i, j), c in p.items():
        out = add(out, scale(mul(power(X, i), {(-H*j, 0): F(1)}), c))
    return out


def univariate_power(a: dict[int, int], n: int) -> dict[int, F]:
    """Separate repeated-convolution implementation for formula (7)."""
    result = {0: F(1)}
    for _ in range(n):
        nxt: dict[int, F] = {}
        for r, c in result.items():
            for s, d in a.items():
                nxt[r+s] = nxt.get(r+s, F(0)) + c*d
        result = {r: c for r, c in nxt.items() if c}
    return result


def chart_decode(p: Poly, centre: dict[int, int], R: int, H: int) -> Poly:
    out: Poly = {}
    for (i, j), c in p.items():
        for k in range(i+1):
            for r, a in univariate_power(centre, i-k).items():
                at = (r-H*j+R*k, k)
                out[at] = out.get(at, F(0)) + c*comb(i, k)*a
    return clean(out)


def sym_chart(expr: S.Expr, centre: dict[int, int], R: int, H: int) -> S.Expr:
    A = sum(c*t**i for i, c in centre.items())
    return S.expand(expr.subs({x: A+z*t**R, y: t**(-H)}, simultaneous=True))


def jac(p: S.Expr, q: S.Expr) -> S.Expr:
    return S.expand(S.diff(p, x)*S.diff(q, y)-S.diff(p, y)*S.diff(q, x))


def dxdegree(expr: S.Expr) -> int:
    return -1 if S.expand(expr) == 0 else int(S.degree(expr, x))


def leadx(expr: S.Expr) -> S.Expr:
    return S.Poly(expr, x).LC()


def zero(group: str, expr: S.Expr, detail: str) -> None:
    require(group, S.expand(expr) == 0, detail)


def check_counterexamples() -> None:
    u = x*y-1
    for H in range(2, 9):
        expr = x*u**H+x**3*y*u**(2*H)
        p: Poly = {}
        # Independently specify every coefficient by binomial coefficients.
        for j in range(H+1):
            p = add(p, {(j+1, j): F((-1)**(H-j)*comb(H, j))})
        for j in range(2*H+1):
            p = add(p, {(j+3, j+1): F((-1)**(2*H-j)*comb(2*H, j))})
        require("newton_counterexample", p == sparse(expr, (x, y)), f"source H={H}")
        direct = chart_direct(p, {H: 1}, H-1, H)
        expected = z**H*(1+z/t)+z**(2*H)*(1+z/t)**3
        require("newton_counterexample", direct == sparse(expected, (t, z)), f"oracle H={H}")
        require("newton_counterexample", direct == sparse(sym_chart(expr, {H: 1}, H-1, H), (t, z)), f"SymPy H={H}")
        require("newton_counterexample", direct == chart_decode(p, {H: 1}, H-1, H), f"decoder H={H}")
        require("newton_counterexample", max(i for i, j in direct) == 0, f"valuation H={H}")
        rows = {j: max(i for i, jj in p if jj == j) for j in range(2*H+2)}
        require("newton_counterexample", rows == {0: 1, **{j: j+2 for j in range(1, 2*H+2)}}, f"rows H={H}")
        require("newton_counterexample", all(rows[j] != 1+j for j in rows if j), f"no alleged partner H={H}")
        old_pred = (-1)**H  # only the j=0 row is selected by the old formula
        require("old_checker_falsifier", old_pred != 0 and all(i != H for i,j in direct), f"old P3 predicts a nonzero missing coefficient H={H}")
        M = max(H*i-H*j for i, j in p)
        face = {ij: a for ij, a in p.items() if H*(ij[0]-ij[1]) == M}
        require("newton_face_repair", M == 2*H and face == sparse(x**3*y*u**(2*H), (x, y)), f"face H={H}")
        require("newton_face_repair", sum(face.values()) == 0, f"root H={H}")

    deep = 1+x*u**3+x**3*y*u**6
    deep_pullback = sym_chart(deep, {3:1}, 1, 3)
    expected = 1+t**(-3)*z**3*(1+z/t**2)+t**(-6)*z**6*(1+z/t**2)**3
    zero("deep_newton_control", deep_pullback-expected, "H-R=2 exact pullback")
    require("deep_newton_control", gcd(3,2)==1 and max(i for i,j in sparse(deep_pullback,(t,z)))==0, "primitive deeper valuation")


def check_decoding() -> None:
    expressions = [x**4*y**3+2*x**2*y-3*x+y**5+1,
                   (xy := x*y-1)**3+x*xy+2*y,
                   x**3*(y+1)**2+x*y**4-y+1]
    for H, R, centre in [(2, 1, {3: 2, 2: -1, 0: 3}),
                         (3, 1, {5: -2, 2: 1, -1: 2}),
                         (4, -1, {2: 1, 0: -1, -2: 3})]:
        for expr in expressions:
            p = sparse(expr, (x, y))
            direct = chart_direct(p, centre, R, H)
            require("full_decoder", direct == chart_decode(p, centre, R, H), "all Laurent rows")
            require("full_decoder", direct == sparse(sym_chart(expr, centre, R, H), (t, z)), "SymPy independent substitution")
            r = max(centre)
            M = max(r*i-H*j for i, j in p)
            predicted = sum(a*centre[r]**i for (i, j), a in p.items() if r*i-H*j == M)
            at_M = {j: a for (i, j), a in direct.items() if i == M}
            require("newton_face_repair", at_M == ({0: predicted} if predicted else {}), "actual maximal face")
        P, Q = expressions[0], expressions[1]
        p, q = sparse(P, (x, y)), sparse(Q, (x, y))
        lhs = bracket(chart_direct(p, centre, R, H), chart_direct(q, centre, R, H))
        rhs = mul({(R-H-1, 0): F(H)}, chart_decode(bracket(p, q), centre, R, H))
        require("source_chain_rule", lhs == rhs, "positive sign for (t,z), all rows")
        Fs, Gs = sym_chart(P, centre, R, H), sym_chart(Q, centre, R, H)
        require("source_chain_rule", lhs == sparse(S.diff(Fs, t)*S.diff(Gs, z)-S.diff(Fs, z)*S.diff(Gs, t), (t, z)), "independent differentiated source")
    # Dual-number coefficients: decoder is componentwise exact, not reduced.
    expr0, expr1 = expressions[:2]
    result = S.expand(sym_chart(expr0+eps*expr1, {3: 1, 0: 2}, 1, 2))
    for e, expr in [(0, expr0), (1, expr1)]:
        require("nilpotent_decoder", sparse(result.coeff(eps, e), (t, z)) == chart_decode(sparse(expr, (x, y)), {3: 1, 0: 2}, 1, 2), f"epsilon coefficient {e}")


def check_covariance() -> None:
    fixtures = [(x, y), (x+y**2, y+(x+y**2)**3),
                (y+x**2, x+(y+x**2)**2),
                (2*(y+x**2), 3*x+2*(y+x**2)**2)]
    for P, Q in fixtures:
        P, Q = S.expand(P), S.expand(Q)
        kap = jac(P, Q)
        require("keller_covariance", bool(kap != 0 and not kap.free_symbols), "genuine constant-Jacobian fixture")
        require("keller_covariance", sparse(kap, (x, y)) == bracket(sparse(P, (x, y)), sparse(Q, (x, y))), "independent source bracket")
        m, n, c, a, b = S.Integer(2), S.Integer(3), S.Rational(5, 2), S.Integer(7), S.Integer(-2)
        A = S.expand((m*P*S.diff(Q,x)-n*Q*S.diff(P,x))/kap)
        B = S.expand((m*P*S.diff(Q,y)-n*Q*S.diff(P,y))/kap)
        K = S.expand(A/c-y)
        P1, Q1 = P-a, Q-b
        A1 = S.expand((m*P1*S.diff(Q1,x)-n*Q1*S.diff(P1,x))/kap)
        B1 = S.expand((m*P1*S.diff(Q1,y)-n*Q1*S.diff(P1,y))/kap)
        zero("keller_covariance", jac(P1,Q1)-kap, "all source coefficients unchanged")
        zero("keller_covariance", A1/c-y-(K-a*m*S.diff(Q,x)/(c*kap)+b*n*S.diff(P,x)/(c*kap)), "key covariance")
        zero("keller_covariance", B1-B-(-m*a*S.diff(Q,y)+n*b*S.diff(P,y))/kap, "changed Euler x coefficient")
        zero("keller_covariance", S.diff(B,x)-S.diff(A,y)-m-n, "divergence")
        zero("keller_covariance", B*S.diff(P,x)-A*S.diff(P,y)-m*P, "P eigenidentity")
        zero("keller_covariance", B*S.diff(Q,x)-A*S.diff(Q,y)-n*Q, "Q eigenidentity")
        for v in (x,y):
            zero("marked_form_covariance", n*Q1*S.diff(P1,v)-m*P1*S.diff(Q1,v)
                 -(n*Q*S.diff(P,v)-m*P*S.diff(Q,v))-S.diff(m*a*Q-n*b*P,v), "exact boundary primitive")
        # Direct raw-chart replay retains every row, not just a leading face.
        centre, R, H = {3: 1, 0: 2}, 1, 2
        fp, fq = chart_direct(sparse(P1,(x,y)),centre,R,H), chart_direct(sparse(Q1,(x,y)),centre,R,H)
        require("source_chain_rule", bracket(fp,fq) == {(R-H-1,0): F(int(kap)*H)}, "constant source raw chart")


def pivot(K: S.Expr, U1: S.Expr, U2: S.Expr) -> tuple[S.Expr, str]:
    """Exact scalar-pivot test; never replaces a scalar by a function of y."""
    d = dxdegree(K)
    if d < 1:
        return K, "base"
    for direction, label in [(U1,"s"),(U2,"r")]:
        if d == dxdegree(direction):
            ratio = S.cancel(leadx(K)/leadx(direction))
            if not ratio.free_symbols:
                return S.expand(K-ratio*direction), label
    return K, "stop"


def check_pivots_and_base() -> None:
    # Algebraic pivot controls, NOT asserted to be terminal Keller pairs.
    for Rx in [y**3, y*(y-1)**2, (y+1)**3]:
        U1 = Rx**3*x**5 + (y+1)*x**4 + x
        U2 = Rx**2*x**3 + (y-2)*x**2 + 1
        K = S.expand(2*U1-3*U2+y**2)
        K1, l1 = pivot(K,U1,U2)
        K2, l2 = pivot(K1,U1,U2)
        require("dynamic_pivots", l1 == "s" and dxdegree(K1)==3, "first strict drop")
        require("dynamic_pivots", l2 == "r" and dxdegree(K2)==0, "second strict drop")
        zero("dynamic_pivots", K2-y**2, "two-pivot linear algebra control")
        for d in (1,2,4,6):
            nonres = S.expand(x**d*(y+1)+y)
            _, label = pivot(nonres,U1,U2)
            require("dynamic_pivots", label == "stop", "nonresonant obstruction")
        bad = Rx**3*y*x**5+x**2
        _, label = pivot(bad,U1,U2)
        require("dynamic_pivots", label == "stop", "nonconstant ratio is NOT a legal translation")
        # Non-pure roots and repeated roots obey the same all-edge relation.
        for U in (1,2,3):
            for weight in (2,3):
                kd = 2*Rx**weight
                zero("all_edge_power_identity", kd**U-2**U*Rx**(weight*U), "root multiplicities retained")
    b0 = S.symbols("b0")
    for m,n,c in [(2,3,1),(3,5,2),(5,8,S.Rational(3,2))]:
        k = y**2+3*y**4
        A = c*(y+k)
        B = (m+n+c*(1+S.diff(k,y)))*x+b0+y
        zero("base_obstruction", S.diff(B,x)-S.diff(A,y)-m-n, "base divergence identity")
        for j in range(1,21):
            for weight in (m,n):
                expr = S.expand(((m+n+c)*x+b0)*S.diff(x**j,x)-weight*x**j)
                require("base_obstruction", expr.coeff(x,j)==j*(m+n+c)-weight and j*(m+n+c)-weight>0, "nonzero leading multiplier")
        require("base_obstruction", k.subs(y,0)==0 and S.diff(k,y).subs(y,0)==0, "radial low coefficients")
    m,n,dT,alpha,beta,ell,H,D,R = 2,3,3,2,3,1,15,1,20
    U,V0,d = alpha*dT,beta*dT,alpha*ell-1
    require("open_arithmetic_control", ell not in (m*dT,n*dT) and d>0, "nonresonant positive key degree")
    require("open_arithmetic_control", ell*(beta-alpha)+1 <= (m+n)*dT*(beta-alpha), "successor bound consistent")
    require("open_arithmetic_control", R-H==(m+n)*D and U*R-H*V0<=D and d+1<(m+n)*U, "top radial inequalities consistent")


def check_legality() -> None:
    for d,e in [(1,1),(1,3),(2,1),(3,5)]:
        K=x**d*y**e+y**2
        for a,b,predicted in [(x,y+K,1+S.diff(K,y)), (K,y,S.diff(K,x)), (x,K,S.diff(K,y))]:
            det=jac(a,b)
            zero("illegal_key_maps",det-predicted,"exact Jacobian")
            require("illegal_key_maps",bool(det.free_symbols),"not a constant-Jacobian map")
    for a,b in [(1,2),(2,3),(3,2)]:
        f=x**a*y**b+2*x**a+3*y**b+x+1
        for k in (2,3,4):
            require("shear_degree",S.Poly(S.expand(f.subs(x,x+y**k+1)),x,y).total_degree()==k*a+b,"x shear strict rectangle")
            require("shear_degree",S.Poly(S.expand(f.subs(y,y+x**k+1)),x,y).total_degree()==a+k*b,"y shear strict rectangle")
    for m,n in [(2,3),(3,5),(4,7)]:
        require("shear_degree",gcd(m,n)==1,"coprime fixture")
        P,Q=x**m*y**(2*m)+x, x**n*y**(2*n)+y
        for k in (1,2,3):
            require("shear_degree",S.Poly(S.expand(Q-P**k),x,y).total_degree()==max(3*n,3*k*m),"target no leading cancellation")
    for k in range(2,8):
        require("newton_area_control",jac(x+y**k,y)==1,"genuine Keller shear")
        # Independent shoelace computation on (0,0),(1,0),(0,k).
        vertices=[(0,0),(1,0),(0,k)]
        twice_area=abs(sum(vertices[i][0]*vertices[(i+1)%3][1]-vertices[i][1]*vertices[(i+1)%3][0] for i in range(3)))
        require("newton_area_control",F(twice_area,2)==F(k,2)>0,"area increases from zero")
        zero("newton_area_control",(x+y**k).subs(x,x-y**k)-x,"inverse reverses increase")


def check_low_weight_group() -> None:
    T = S.symbols("T")
    for m,n in [(2,3),(3,8),(2,9),(5,13)]:
        N=n//m
        degrees = [n*2-1]+[(k+1)*m*2-1 for k in range(N+1)]
        require("low_weight_group",len(set(degrees))==N+2 and N*m<n,"distinct complete pivot degrees")
        for a in (-2,0,3):
            # Independent Fraction-based triangular inverse of L_a.
            r={k:F((-1)**k*(k+1)) for k in range(N+1)}
            h:dict[int,F]={}
            for k in range(N,-1,-1):
                h[k]=(r[k]+m*a*(k+1)*h.get(k+1,F(0)))/F(m*k-n)
            hp=sum(S.Rational(v.numerator,v.denominator)*T**k for k,v in h.items())
            rp=sum(S.Rational(v.numerator,v.denominator)*T**k for k,v in r.items())
            zero("low_weight_group",m*(T-a)*S.diff(hp,T)-n*hp-rp,"exact triangular inverse")
            require("low_weight_group",S.degree(hp,T)<=N,"no forbidden high-weight coefficient")
            # A genuine Keller pair, not a terminal counterexample fixture.
            P,Q=x+y**2,y+(x+y**2)**2
            kap=jac(P,Q)
            c=S.Rational(3,2)
            hP=hp.subs(T,P)
            P1,Q1=P-a,Q+hP
            K=S.expand((m*P*S.diff(Q,x)-n*Q*S.diff(P,x))/(c*kap)-y)
            K1=S.expand((m*P1*S.diff(Q1,x)-n*Q1*S.diff(P1,x))/(c*kap)-y)
            predicted=K-m*a*S.diff(Q,x)/(c*kap)+rp.subs(T,P)*S.diff(P,x)/(c*kap)
            zero("low_weight_group",K1-predicted,"complete key orbit covariance")
            zero("low_weight_group",jac(P1,Q1)-kap,"every original source row")
            primitive=m*a*Q+(m+n)*S.integrate(hp,T).subs(T,P)-m*(P-a)*hP
            for v in (x,y):
                zero("low_weight_group",n*Q1*S.diff(P1,v)-m*P1*S.diff(Q1,v)
                     -(n*Q*S.diff(P,v)-m*P*S.diff(Q,v))-S.diff(primitive,v),"complete weighted form transport")
        # Actual degree drop on a polynomial automorphism; terminal order FAILS.
        q0=sum((k+1)*x**k for k in range(1,N+1))
        P,Q=x,y+q0
        K=S.expand(m*P*S.diff(Q,x)-n*Q-y)
        K1=S.expand(m*P*S.diff(Q-q0,x)-n*(Q-q0)-y)
        require("actual_shear_descent_control",dxdegree(K)>dxdegree(K1)==0,"genuine strict drop with changed pair")
        zero("actual_shear_descent_control",jac(P,Q)-1,"genuine Keller input")
        require("actual_shear_descent_control",S.diff(K1,y).subs(y,0)!=0,"impossible-base radial hypothesis deliberately fails")
        # General-edge pivot coefficient; U,m,n match the written interface.
        U=2
        p=m*U
        Rx=y*(y-1)**2
        a0,b0,eta,c,kap=2,3,5,S.Rational(3,2),7
        for k in range(N+1):
            leading_P=a0*Rx**m*x**p
            kd=eta*Rx**((k+1)*m)
            b=S.Rational(c*kap*eta,(n-m*k)*p*a0**(k+1))
            delta=S.expand((m*k-n)*b*leading_P**k*S.diff(leading_P,x)/(c*kap))
            zero("low_weight_pivot",delta+kd*x**((k+1)*p-1),"exact non-pure pivot cancellation")
    # The final numerical record remains outside the enlarged pivot set.
    require("open_arithmetic_control",1 not in {3*3,*[j*2*3 for j in range(1,3)]},"nonresonant after all low-weight shears")


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path,help="write deterministic result record")
    args=parser.parse_args()
    check_counterexamples()
    check_decoding()
    check_covariance()
    check_pivots_and_base()
    check_legality()
    check_low_weight_group()
    result={"status":"PASS","assertions":sum(COUNTS.values()),"groups":dict(sorted(COUNTS.items())),
            "python":platform.python_version(),"sympy":S.__version__,
            "scope":"Exact finite regression for written R12-07 proofs and controls; NOT universal A-DESC, H9, H10 or JC2.",
            "independent_oracle":"Fraction-based sparse Laurent convolution, separate binomial coefficient decoder, and SymPy differentiation/substitution.",
            "repository_gate":"NOT RUN; controller integration/freeze and independent mathematical review pending."}
    text=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if args.json:
        args.json.write_text(text,encoding="utf-8")
    print(text,end="")
    return 0


if __name__=="__main__":
    try:
        raise SystemExit(main())
    except (AssertionError,ValueError,TypeError) as error:
        print(f"FAIL: {error}",file=sys.stderr)
        raise SystemExit(1) from error
