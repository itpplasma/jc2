"""R12-16 independent exact regressions, not a proof of H9/H10/JC2.

Predictions fixed for this regression run after exploratory discovery:
- the Keller frame, zero linearization and standalone DZ identities hold;
- the named overextensions have the explicit counterexamples recorded below;
- first-normal-order identities hold, whereas all-coefficient replacements fail.

Uses exact rational arithmetic. Imports no Fable checker. Every failed check
raises AssertionError, including under python -O; the process then exits nonzero.
Run: python3 check_review.py [--json verification.json]
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import sympy as s

x, y, z, u, v, t, a = s.symbols('x y z u v t a')
results: list[str] = []


def eq(lhs, rhs=0) -> bool:
    return s.cancel(s.expand(lhs - rhs)) == 0


def check(name: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(name)
    results.append(name)
    print('PASS ' + name)


def jac(f, g, c1=x, c2=y):
    return s.cancel(s.diff(f, c1)*s.diff(g, c2)
                    - s.diff(f, c2)*s.diff(g, c1))


def compose(f, X, Y):
    return s.expand(s.sympify(f).subs({x: X, y: Y}, simultaneous=True))


def order(expr, var) -> int:
    num, den = s.fraction(s.cancel(expr))
    if num == 0:
        raise ValueError('Order of zero is not a finite integer')
    def low(poly):
        return min(mon[0] for mon, co in s.Poly(poly, var).terms() if co != 0)
    return int(low(num) - low(den))


def laurent_coeff(expr, var, exponent):
    return s.expand(expr).coeff(var, exponent)


def rows(pd: dict, qd: dict) -> dict:
    out = {}
    for i, pi in pd.items():
        for j, qj in qd.items():
            nu = i+j
            out[nu] = out.get(nu, 0) + j*s.diff(pi, z)*qj - i*pi*s.diff(qj, z)
    return {nu: s.expand(val) for nu, val in out.items() if not eq(val)}


def run() -> None:
    # Independent polynomial automorphism fixtures, including nontriangular form.
    fixtures = [(x, y), (x, y+x**2), (x+y**3, y),
                (x+y**2, y+(x+y**2)**2)]
    for i, (P, Q) in enumerate(fixtures):
        kap = jac(P, Q)
        check(f'frame.{i}.unit', eq(kap, 1))
        dP = lambda f: jac(f, Q)/kap
        dQ = lambda f: jac(P, f)/kap
        V = lambda f: 2*P*dP(f) + 3*Q*dQ(f)
        check(f'frame.{i}.dual', all((eq(dP(P), 1), eq(dP(Q)),
                                          eq(dQ(P)), eq(dQ(Q), 1))))
        check(f'frame.{i}.commutes', all(eq(dP(dQ(f)), dQ(dP(f))) for f in (x,y)))
        check(f'frame.{i}.eigen', eq(V(P), 2*P) and eq(V(Q), 3*Q))
        check(f'frame.{i}.divergence', eq(s.diff(V(x),x)+s.diff(V(y),y), 5))
        M = s.Matrix([V(x),V(y)]).jacobian([x,y]).subs({x:0,y:0})
        J0 = s.Matrix([P,Q]).jacobian([x,y]).subs({x:0,y:0})
        check(f'frame.{i}.zero_spectrum',
              M == J0.inv()*s.diag(2,3)*J0 and M.det() == 6)

    V0 = lambda f: 2*x*s.diff(f,x)+3*y*s.diff(f,y)
    check('scope.negative_rational_eigenfunction', eq(V0(1/x), -2/x))
    check('scope.shifted_eigenvalue_sign', eq(V0(x)-2*x))
    Vhyper = lambda f: x*s.diff(f,x)-y*s.diff(f,y)
    check('scope.Gm_zero_weight_has_arbitrary_powers',
          all(eq(Vhyper((x*y)**i)) for i in range(7)))

    m,n = 2,3
    h,k = z**2+1, z**3+s.Rational(3,2)*z
    W = n*s.diff(h,z)*k-m*h*s.diff(k,z)
    C = s.expand(k**m-h**n)
    check('angular.DZ_identity', eq(-k**(m-1)*W, s.diff(C,z)*h-n*C*s.diff(h,z)))
    check('angular.constant_W', eq(W,-3))
    check('angular.extremal_degree', s.degree(C,z)==2)
    check('angular.squarefree_and_coprime',
          all(s.degree(s.gcd(f,s.diff(f,z)),z)==0 for f in (h,k,C))
          and s.degree(s.gcd(h,k),z)==0)
    check('angular.derivative', eq(s.diff(k**m/h**n,z), -W*k**(m-1)/h**(n+1)))
    check('angular.H10_sign_only', eq(W + m*h*s.diff(k,z)-n*s.diff(h,z)*k))
    hh,kk = z**2-1,z**3+3*z
    CC = s.expand(kk**2-hh**3)
    WW = s.expand(3*s.diff(hh,z)*kk-2*hh*s.diff(kk,z))
    rad_degree = sum(s.degree(f,z)-s.degree(s.gcd(f,s.diff(f,z)),z) for f in (hh,kk,CC))
    check('angular.Mason_equality_without_constant_W',
          rad_degree-1==6 and eq(WW,6*(3*z**2+1))
          and all(s.degree(s.gcd(f,s.diff(f,z)),z)==0 for f in (hh,kk))
          and s.degree(s.gcd(hh,kk),z)==0)

    # Genuine birational boundary charts for the IDENTITY Keller map.
    X,Y = 1/u,z*u**2
    check('boundary.identity_chart_is_birational', eq(1/X,u) and eq(X**2*Y,z))
    check('boundary.identity_k_zero_not_escape',
          eq(jac(X,Y,z,u),1) and order(X,u)==-1 and order(Y,u)==2)
    X,Y = z/u**2,z/u**3
    check('boundary.contact_chart_is_birational', eq(X/Y,u) and eq(X**3/Y**2,z))
    check('boundary.automatic_order_not_DZ',
          eq(jac(X,Y,z,u),-z/u**6) and eq(Y**2/X**3,1/z)
          and eq(3*s.diff(z,z)*z-2*z*s.diff(z,z),z))
    X,Y = 1/u**2,z*u**4
    check('boundary.ramified_cover_different', order(jac(X,Y,z,u),u)==1)
    check('boundary.cover_not_normalized', order(X,u)==-2 and order(Y,u)==4)

    pd={-2:z**2+1, 0:z+2, 1:z**3}
    qd={-3:z**3+z, 0:z**2, 2:1+z}
    PP=sum(pi*u**i for i,pi in pd.items())
    QQ=sum(qj*u**j for j,qj in qd.items())
    RR=rows(pd,qd)
    check('rows.literal_sum', eq(jac(PP,QQ,z,u), sum(w*u**(nu-1) for nu,w in RR.items())))
    X,Y=z/u,u**2
    check('rows.wrong_index_nonKeller', eq(jac(X,Y**2/2,z,u),2*u**2)
          and not eq(jac(x,y**2/2),1))
    for e in range(1,7):
        check(f'rows.local_solvable.{e}', eq(jac(z,u**e/s.Integer(e),z,u),u**(e-1)))
    PP=z*(1+u)**3
    QQ=u**2/(2*(1+u)**2)
    check('deep.exact_source_control', eq(jac(PP,QQ,z,u),u))
    q_on_fibre=QQ.subs(z,a/(1+u)**3)
    qser=s.series(q_on_fibre,u,0,5).removeO()
    check('deep.first_order_correct', qser.coeff(u,2)==s.Rational(1,2))
    check('deep.all_coefficients_formula_false', qser.coeff(u,3)==-1)
    check('jet.leading_bracket_not_full_equation',
          eq(jac(z,u**2/2+u**3,z,u),u+3*u**2))

    # Exact generic local transverse ramification, independently from rows().
    for e in range(1,6):
        PP=z+u
        QQ=PP**2+u**e*(1+z)
        fibre=QQ.subs(z,a-u)-(a**2)
        check(f'deep.transverse_order.{e}',
              order(fibre,u)==e and order(jac(PP,QQ,z,u),u)==e-1)

    # A counterexample to note 09's chart/valuation implication; not a Keller pair.
    K=x*y**2-y-1
    f=s.expand(x*K**2+x**3*y**2*K**4)
    X,Y=t**4+t**2+z*t,t**-2
    fp=compose(f,X,Y)
    check('newton.key_pullback', eq(compose(K,X,Y),z/t**3))
    check('newton.nonnegative_valuation', order(fp.subs(t,1/u),u)==2)
    check('newton.actual_target_coefficient_zero', eq(laurent_coeff(fp,t,4)))
    fy=s.Poly(f,y)
    d0=s.degree(f.subs(y,0),x)
    selected=[]
    for (j,), fj in fy.terms():
        dj=s.degree(fj,x)
        if 4*dj-2*j==4*d0:
            selected.append(((j,int(dj)),s.LC(s.Poly(fj,x))))
    check('newton.false_predicted_coefficient_one',
          d0==1 and sum(co for _,co in selected)==1 and len(selected)==1)

    check('line.hyperbola_avoids_x_zero', (x*y-1).subs(x,0)==-1)
    XX,YY,ZZ=s.symbols('XX YY ZZ')
    projective=XX*YY-ZZ**2
    check('line.hyperbola_two_infinity_points',
          projective.subs({XX:1,YY:0,ZZ:0})==0
          and projective.subs({XX:0,YY:1,ZZ:0})==0)
    check('line.hyperbola_total_contact', eq(projective.subs({XX:0,YY:1}),-ZZ**2))
    alpha,beta=s.symbols('alpha beta')
    check('line.parabola_every_nonvertical_line', s.degree(x**2-alpha*x+1-beta,x)==2)
    check('line.parabola_vertical_intersection', eq((y-x**2-1).subs({x:a,y:a**2+1})))
    for degree in range(2,7):
        F=s.prod(x-i for i in range(degree))
        check(f'line.parallel_components_derivative.{degree}', s.degree(s.diff(F,x),x)==degree-1)

    # Auxiliary traps in Euler/submersion arguments.
    f=x+x**2*y**2
    fx,fy=s.diff(f,x),s.diff(f,y)
    check('pencil.submersion_control', eq(fy,2*x**2*y)
          and fx.subs(x,0)==1 and fx.subs(y,0)==1)
    c=s.symbols('c')
    X,Y=c-a**2,a/(c-a**2)
    check('pencil.negative_Euler_parametrization', eq(compose(f,X,Y),c) and eq(X*Y,a))
    # Two intersecting curve strata: mu=3; generic loss=1 on each, point loss=2.
    correct=1*(1-1)+1*(1-1)+2
    incorrect=(1*1+(2-1))+(1*1+(2-1))
    check('Euler.intersection_correction_required', correct==2 and incorrect==4)
    b0,b1,b2,q0=s.symbols('b0 b1 b2 q0')
    uu=b0+b1*y+b2*y**2
    ell=y**3*q0**2/2-2*uu+1
    residual=s.expand(3*(ell**2-1-4*y)-8*uu*(uu-1+y*s.diff(uu,y)))
    marked=residual.subs({b0:1,b1:-3})
    check('B16.two_low_rows_automatic_under_marks',
          eq(s.expand(marked).coeff(y,0)) and eq(s.expand(marked).coeff(y,1)))


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', type=Path)
    args=parser.parse_args()
    run()
    report={'status':'PASS','assertion_groups':len(results),
            'python':platform.python_version(),'sympy':s.__version__,
            'arithmetic':'exact rational/symbolic; no numerical approximations',
            'scope':'Independent regression and counterexample checks, not universal theorem proofs',
            'repository_gate':'NOT RUN: connected-file review, no complete local checkout',
            'checks':results}
    if args.json:
        args.json.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(f'TOTAL PASS {len(results)}; H9/H10/JC2 NOT CLAIMED')


if __name__=='__main__':
    main()
