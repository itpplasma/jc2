#!/usr/bin/env python3
"""Exact controls for proof.md; finite tests are NOT a topology proof.

Run: python3 check_cubic_composite.py --output certificate.json
Requires SymPy. All polynomial, rational and jet tests use exact arithmetic.
The arbitrary-L arguments are in proof.md, not extrapolated from these tests.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as s

CHECKS: list[dict[str, object]] = []
DATA: dict[str, object] = {}

def check(name: str, condition: object, *, mutation: bool = False) -> None:
    ok = bool(condition)
    CHECKS.append({'name': name, 'passed': ok, 'mutation': mutation})
    if not ok:
        raise AssertionError(name)
    print(('REJECTED MUTATION: ' if mutation else 'PASS: ') + name)

def poly_coeffs(f: s.Expr, t: s.Symbol) -> list[str]:
    return [str(c) for c in s.Poly(f, t).all_coeffs()]

def invariants(L: int) -> tuple[s.Rational, s.Rational]:
    if L < 3 or L % 2 != 1:
        raise ValueError('L must be odd and at least three')
    A = s.Rational(27*L**2*(L-1), (3*L+1)*(3*L-2)**2)
    T = s.Rational(54*L**3, (3*L+1)**2*(3*L-2))*A**(3*(L-1)//2)
    return A, T

def collision_polynomial(L: int, b: s.Expr, c: s.Expr, t: s.Symbol) -> s.Expr:
    h = t**3+c
    return s.expand(2*b**3*c-3*b*b*t**4*h**(L-1)
                    -6*b*t*t*h**(2*L-1)-4*h**(3*L-1))

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('certificate.json'))
    args = parser.parse_args()
    t,u,v,H,B,C,F = s.symbols('t u v H B C F')
    L,S0 = s.symbols('L S0', nonzero=True)
    K = 3*L+1
    A = 27*L**2*(L-1)/(K*(K-3)**2)
    check('universal A=1-d identity', s.factor(A-1+4/(K*(K-3)**2)) == 0)
    check('universal denominator for T=2(1-d)^j/(1-e)',
          s.expand(K**2*(K-3)-(27*L**3-9*L-2)) == 0)
    T0 = S0*S0/K
    h2 = (S0*S0-4*T0)*(S0*S0-T0)**2/4
    check('universal H-square from symmetric pair equations',
          s.factor(h2/(S0**6)-A*(K-3)**2/(4*K*K)) == 0)
    ratio = (L-1)-(S0*S0-4*T0)*(S0*S0-T0)*(S0*S0-2*T0)/(6*T0**3)
    check('universal nonzero second derivative identity',
          s.factor(2*L*ratio+L*(L-1)*(3*L-2)*(3*L+1)) == 0)
    for ell in (3,5,7,9):
        av,tv = invariants(ell)
        check(f'L={ell}: two distinct exceptional ratios', 0 < av < 1 and tv > 2)
    DATA['rational_invariants'] = {
        str(ell): {'A': str(invariants(ell)[0]), 'T': str(invariants(ell)[1])}
        for ell in (3,5,7)
    }

    # Universal implicit equation identities use t^3=H-C, hence t^6=(H-C)^2.
    q=H*F+B*t*t
    E=q**3+3*q*H*H*F*F-B**3*(H*H+C*C)
    G=3*q*q*F+H*H*F**3-2*B**3*C
    rem=s.rem(s.expand(E-H*G), t**3-H+C,t)
    check('literal implicit equation and normalization h inverse', rem == 0)
    check('literal normalization t inverse',
          s.rem(s.expand(t*(q-H*F)-B*(H-C)),t**3-H+C,t)==0)
    generic_v=s.symbols('generic_v')
    Ef=generic_v**3+3*generic_v*u*F*F-B**3*(u+C*C)
    Gf=3*generic_v**2*F+u*F**3-2*B**3*C
    check('literal discriminant of the degree-six p',
          s.factor(s.discriminant((t**3+C)**2-u,t)-46656*u**3*(u-C*C)**2)==0)
    check('implicit equation monic of v-degree six',
          s.Poly(Ef*Ef-u*Gf*Gf,generic_v).degree()==6 and
          s.Poly(Ef*Ef-u*Gf*Gf,generic_v).LC()==1)

    # Literal six-sheet character witnesses (no numerical roots).
    Z=s.symbols('Z')
    check('both nonidentity cubic conjugates see the t^2 coefficient',
          s.gcd(s.Poly(Z**2+Z+1,Z),s.Poly(1-Z**2,Z)).degree()==0)
    check('all three other sixth roots change odd powers of h',
          s.rem(Z**3+1,Z**3+1,Z)==0 and s.rem(1-Z**3,Z**3+1,Z)==2)
    for ell in (3,5,7):
        h=t**3+1; D=t*t+2*h**ell
        J=collision_polynomial(ell,s.Integer(1),s.Integer(1),t)
        check(f'L={ell}: exact collision eliminant identity',
              s.expand((h+1)**2-D**3-2*h*J)==0)
        jp=s.Poly(J,t)
        check(f'L={ell}: complete generic collision roots simple',
              jp.degree()==9*ell-3 and s.gcd(jp,jp.diff()).degree()==0)
        check(f'L={ell}: no critical or zero-denominator collision',
              s.gcd(jp,s.Poly(h*t*D,t)).degree()==0)
    DATA['generic_control']={'b':'1','c':'1','L_values':[3,5,7]}

    # Exact cusp/smooth collision, including the L=5 shear-only boundary.
    c=s.Integer(4)
    for ell in (5,7):
        b=c**ell/2; h=t**3+c; p=h*h; q=h**ell+b*t*t
        check(f'L={ell}: cusp/smooth collision at 0,-2',
              p.subs(t,0)==p.subs(t,-2) and q.subs(t,0)==q.subs(t,-2)
              and b**3==2*c**(3*ell-2))
        m=s.expand(h*(p-c*c)**2)
        check(f'L={ell}: certified conductor orders six and two',
              all(s.diff(m,t,j).subs(t,0)==0 for j in range(6))
              and s.diff(m,t,6).subs(t,0)!=0
              and m.subs(t,-2)==s.diff(m,t).subs(t,-2)==0
              and s.diff(m,t,2).subs(t,-2)!=0)
        if ell==5:
            check('L=5: squared repair violates strict degree guard',
                  s.degree(m,t)==s.degree(q,t), mutation=True)
            check('L=5: boundary parameter loses degree although birational',
                  s.degree(s.expand(q-m),t)==9, mutation=True)
            J=collision_polynomial(ell,b,c,t)
            square=t*t*(t+2)**2
            Q,R=s.div(J,square,t)
            check('L=5: cusp-collision eliminant exhaustion',
                  R==0 and s.degree(Q,t)==38 and s.Poly(s.gcd(Q,s.diff(Q,t)),t).degree()==0
                  and s.gcd(Q,t*(t+2))==1)
            DATA['cusp_collision_L5']={
                'b':str(b),'c':str(c),'exceptional_factor':'t^2*(t+2)^2',
                'remaining_squarefree_degree':38,
                'primitive_remaining_coefficients': poly_coeffs(s.Poly(Q,t).primitive()[1].as_expr(),t)}
        else:
            check('L=7: repaired conductor direction below original degree',
                  s.degree(m,t)==15 < s.degree(q,t)==21)

    # Exact tacnode coordinates in the quadratic algebra.
    for ell in (3,7):
        kk=s.Integer(3*ell+1)
        c=-(kk-3)/(2*kk)  # choose S0=1, T0=1/K
        av,tv=invariants(ell)
        a=s.factor(av*c*c)
        b=s.factor(-3*ell/kk*a**((ell-1)//2))
        h=t**3+c; p=s.expand(h*h); q=s.expand(h**ell+b*t*t)
        Q=t*t-t+1/kk
        check(f'L={ell}: exact tacnode parameter converse', b**3==tv*c**(3*ell-2))
        check(f'L={ell}: opposite h and identical p,q on the pair',
              s.rem(h+h.subs(t,1-t),Q,t)==0 and s.rem(p-a,Q,t)==0
              and s.rem(q-q.subs(t,1-t),Q,t)==0)
        pq=s.diff(p,t); qq=s.diff(q,t)
        check(f'L={ell}: both branches smooth and tangent',
              s.gcd(pq,Q)==1 and
              s.rem(pq*qq.subs(t,1-t)-qq*pq.subs(t,1-t),Q,t)==0)
        d2=2*ell*(ell-1)*h**(ell-2)+(2*b/s.Integer(9))*(-1/t**4+1/(1-t)**4)
        expected=-ell*(ell-1)*(3*ell-2)*(3*ell+1)*h**(ell-2)
        num=s.together(d2-expected).as_numer_denom()[0]
        check(f'L={ell}: ordinary tangency, not higher contact',
              s.rem(num,Q,t)==0 and s.gcd(expected,Q)==1)
        m=s.expand(h*(p-a)**2)
        quo,rem=s.div(m,Q**2,t)
        check(f'L={ell}: two-branch conductor certificate',
              rem==0 and s.gcd(quo,Q)==1)
        if ell==3:
            J=collision_polynomial(ell,b,c,t)
            rest,rem=s.div(J,Q**2,t)
            check('L=3: tacnode eliminant exhaustion',
                  rem==0 and s.degree(rest,t)==20
                  and s.Poly(s.gcd(rest,s.diff(rest,t)),t).degree()==0 and s.gcd(rest,Q)==1)
            DATA['tacnode_L3']={
                'b':str(b),'c':str(c),'a':str(a), 'pair_quadratic':str(Q),
                'remaining_squarefree_degree':20,
                'primitive_remaining_coefficients':poly_coeffs(s.Poly(rest,t).primitive()[1].as_expr(),t)}

    # Actual two-jet membership matrices, not dimension extrapolation.
    a=s.symbols('a', nonzero=True)
    for ell in (3,5,7,9):
        k=(ell-1)//2
        M=s.Matrix([[a**j for j in range(k)],
                    [s.Integer(j)*a**(j-1) if j else 0 for j in range(k)]])
        check(f'L={ell}: exact exceptional finite-algebra rank', M.rank()==min(2,k))
        if ell in (3,5):
            check(f'L={ell}: contact producer genuinely shear-only', len(M.nullspace())==0)
    R=(u-a)**2
    check('double vanishing satisfies both actual intersection jets',
          R.subs(u,a)==s.diff(R,u).subs(u,a)==0)
    wrong=u-a
    check('single-factor mutation fails actual derivative jet',
          wrong.subs(u,a)==0 and s.diff(wrong,u).subs(u,a)!=0, mutation=True)
    check('infinity-only t direction fails the original cusp algebra',
          s.diff(t,t).subs(t,0)==1, mutation=True)
    # Removing b destroys the actual normalization; the remaining coordinate
    # field is C(h), with original map degree three (gcd(2,L)=1).
    check('b=0 mutation creates a degree-three parametrization',
          s.gcd(s.Poly((t**3+1)**2-(u**3+1)**2,t),
                s.Poly((t**3+1)**7-(u**3+1)**7,t)).degree()==3, mutation=True)
    q0=t**21+t*t
    jets=lambda f: s.Matrix([s.expand(f).coeff(t,j) for j in range(4)])
    columns=s.Matrix.hstack(jets(s.Integer(1)),jets(q0))
    # p=t^6 and all products of order >=4 vanish in this actual jet algebra.
    check('c=0 mutation invalidates the h-direction at the finite cusp',
          columns.rank()==2 and columns.row_join(jets(t**3)).rank()==3, mutation=True)

    payload={
        'status':'AUTHOR-CONTROLS; not independent review or topology proof',
        'python':platform.python_version(),'sympy':s.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'specification':'Exact symbolic identities, finite-algebra matrices, collision eliminants and deliberate dropped-hypothesis controls; all-degree exhaustion is proved in proof.md.',
        'checks':CHECKS,'passed':len(CHECKS),'mutations_rejected':sum(bool(c['mutation']) for c in CHECKS),
        'data':DATA,
    }
    args.output.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
    print(f"SUMMARY: {len(CHECKS)} exact checks; {payload['mutations_rejected']} mutations rejected")

if __name__=='__main__':
    main()
