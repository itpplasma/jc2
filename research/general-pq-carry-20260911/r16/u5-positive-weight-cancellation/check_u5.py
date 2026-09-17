#!/usr/bin/env python3
"""Exact U5 regressions, not a universal proof. Preregistered in 00 and 08.
Run: python check_u5.py [--output verification.json]
Requires Python 3 and SymPy; no floating-point arithmetic or network calls.
"""
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as S

x, y, U, V, q, T, w = S.symbols('x y U V q T w')
COUNTS = {}


def check(label, condition):
    if not bool(condition):
        raise AssertionError(label)
    COUNTS[label.split(':', 1)[0]] = COUNTS.get(label.split(':', 1)[0], 0) + 1


def zero(expr):
    return S.cancel(S.expand(expr)) == 0


def jac(a, b):
    return S.expand(S.diff(a, x)*S.diff(b, y)-S.diff(a, y)*S.diff(b, x))


def degree(a):
    return int(S.Poly(a, x, y).total_degree())


def top(a, weights=(1, 1)):
    poly = S.Poly(a, x, y)
    val = max(i*weights[0]+j*weights[1] for (i, j), c in poly.terms())
    return S.Add(*(c*x**i*y**j for (i, j), c in poly.terms()
                   if i*weights[0]+j*weights[1] == val)), val


def full_positive_fan(a, b):
    """One exact representative of EVERY positive wall and open chamber.
    Pairwise support ties over-refine, rather than omit, the normal fan.
    Weights (1,t), t>0; unbounded chambers represented exactly.
    """
    walls = {S.Rational(1)}
    for f in (a, b):
        mons = S.Poly(f, x, y).monoms()
        for h, (i, j) in enumerate(mons):
            for k, ell in mons[h+1:]:
                if j != ell:
                    t = S.Rational(k-i, j-ell)
                    if t > 0:
                        walls.add(t)
    walls = sorted(walls)
    reps = set(walls)
    reps.update([(a+b)/2 for a, b in zip(walls, walls[1:])])
    reps.update([walls[0]/2, walls[-1]+1])
    return [(int(t.q), int(t.p)) for t in sorted(reps)]


def relation(a, b, weights):
    A, da = top(a, weights)
    B, db = top(b, weights)
    if db % da:
        return None
    m = int(db // da)
    if m < 1:
        return None
    power = S.Poly(A**m, x, y)
    c = S.Poly(B, x, y).LC()/power.LC()
    if zero(B-c*power.as_expr()):
        return m, c
    return None


def inverse_by_total_cancellation(p, r):
    a, b = S.expand(p), S.expand(r)
    t1, t2 = U, V
    moves = 0
    while degree(a)+degree(b) > 2:
        old = degree(a)+degree(b)
        rel = relation(a, b, (1, 1))
        if rel is not None:
            m, c = rel
            b, t2 = S.expand(b-c*a**m), S.expand(t2-c*t1**m)
        else:
            rel = relation(b, a, (1, 1))
            check('inverse:available total cancellation', rel is not None)
            m, c = rel
            a, t1 = S.expand(a-c*b**m), S.expand(t1-c*t2**m)
        check('inverse:strict descent', degree(a)+degree(b) < old)
        moves += 1
    m11, m12, m21, m22 = S.diff(a,x),S.diff(a,y),S.diff(b,x),S.diff(b,y)
    c1,c2 = a.subs({x:0,y:0}),b.subs({x:0,y:0})
    det = m11*m22-m12*m21
    check('inverse:affine determinant', det != 0 and not det.free_symbols)
    A = S.expand((m22*(t1-c1)-m12*(t2-c2))/det)
    B = S.expand((-m21*(t1-c1)+m11*(t2-c2))/det)
    check('four_identities:A(P,Q)', zero(A.subs({U:p,V:r}, simultaneous=True)-x))
    check('four_identities:B(P,Q)', zero(B.subs({U:p,V:r}, simultaneous=True)-y))
    check('four_identities:P(A,B)', zero(p.subs({x:A,y:B}, simultaneous=True)-U))
    check('four_identities:Q(A,B)', zero(r.subs({x:A,y:B}, simultaneous=True)-V))
    return moves


def fan_and_inverse_suite():
    h = x+y**2
    k = y+x**2
    ell = (x+y)+(x-y)**2
    pairs = [
        (x+y**2, y), (x, y+x**3),
        (h, y+h**2), (h, y+h**3),
        (x+k**2, k), (h+1, 2*h+3*y+4),
        (ell, (x-y)+ell**2),
        (x+y**3, y+(x+y**3)**2),
        (2*h+3*y+1, 5*h+7*y-2),
        (y+x**2, x+(y+x**2)**2),
    ]
    reports=[]
    for p,b in pairs:
        p,b=S.expand(p),S.expand(b)
        kap=jac(p,b)
        check('fan:Keller control', kap != 0 and not kap.free_symbols)
        weights=full_positive_fan(p,b)
        successes=0
        for weight in weights:
            for a,c in [(p,b),(b,p)]:
                rel=relation(a,c,weight)
                if rel is None:
                    continue
                m,scalar=rel
                after=S.expand(c-scalar*a**m)
                check('fan:ordinary decrease', degree(after)<degree(c))
                check('fan:same relation at total', relation(a,c,(1,1))==rel)
                check('fan:Jacobian preserved', zero(jac(a,after)-jac(a,c)))
                successes+=1
        check('fan:existence on control', successes>0)
        reports.append({'degrees':[degree(p),degree(b)],'jacobian':str(kap),
                        'fan_representatives':len(weights),'cancellations':successes,
                        'target_moves_to_affine':inverse_by_total_cancellation(p,b)})
    return reports


def polynomial_controls():
    H=x**2*y**3
    p=H**2+x
    b=H**3+S.Rational(3,2)*H*x
    check('controls:nonKeller exact defect', zero(jac(p,b)-S.Rational(9,2)*x**3*y**2))
    for weight in full_positive_fan(p,b):
        check('controls:positive tops P', zero(top(p,weight)[0]-H**2))
        check('controls:positive tops Q', zero(top(b,weight)[0]-H**3))
        check('controls:no cancellation either way', relation(p,b,weight) is None and relation(b,p,weight) is None)
    for r,s in [(2,3),(2,5),(3,4),(3,5)]:
        H=x*y+y**2+1
        a=x**2+y+1
        b=x+y**2-2
        beta=S.Rational(2,3)
        lhs=jac(H**r+a,beta*H**s+b)
        rhs=H**(r-1)*jac(H,r*b-beta*s*H**(s-r)*a)+jac(a,b)
        check('defect:bilinear identity', zero(lhs-rhs))
        # Independently collect the full ordinary homogeneous Jacobian rows.
        H=x*y
        p=H**r+x+y**2+1
        qq=H**s+x**2+y+3
        d,e=2*r,2*s
        def row(f,n):
            return S.Add(*(c*x**i*y**j for (i,j),c in S.Poly(f,x,y).terms() if i+j==n))
        for k in range(d+e+1):
            pk,qk=row(p,d-k),row(qq,e-k)
            mixed=sum((jac(row(p,d-i),row(qq,e-(k-i))) for i in range(1,k)),S.S(0))
            rhs=H**(r-1)*jac(H,r*qk-s*H**(s-r)*pk)+mixed
            if k==0:
                rhs=S.S(0)
            check('rows:full homogeneous identity', zero(row(jac(p,qq),d+e-k-2)-rhs))
    C=x*(1+x*y)
    Z=y/(1+x*y)
    check('rational:exact bracket', zero(jac(C,Z)-1))
    check('rational:finite pole', S.denom(S.cancel(Z)) == x*y+1)
    for r,s in [(2,3),(3,5)]:
        P=C**r
        Q=C**s+Z/(r*C**(r-1))
        check('rational:full nondivisible completion', zero(jac(P,Q)-1))
        check('rational:nonpolynomial mate retained', bool(S.denom(S.cancel(Q)).free_symbols))


def leading_certificate_suite():
    cases=0
    for u in range(1,6):
        for v in range(1,6):
            if u==v:
                continue
            g=u+v
            h=w**u*(w-1)**v
            A=S.Rational(g,u-v)*w*(w-1)
            check('certificate:unequal roots', zero(g*h*S.diff(A,w)-2*S.diff(h,w)*A-g*h))
            cases+=1
    a0,a1,a2=S.symbols('a0 a1 a2')
    A=a0+a1*w+a2*w**2
    for h in [w*(w-1), w**2*(w-1)**2, w*(w-1)*(w-2),w**5*(w-1)*(w-2)]:
        d=S.degree(h,w)
        eq=S.Poly(d*h*S.diff(A,w)-2*S.diff(h,w)*A-d*h,w)
        sol=S.linsolve(eq.all_coeffs(),(a0,a1,a2))
        check('certificate:forbidden roots', sol==S.EmptySet)
    return cases


def trunc(f,n):
    return S.series(f,T,0,n+1).removeO().expand()


def radial_coefficient_suite():
    cases=[]
    K=6
    for d in [2,3,4]:
        f=1+2*q+3*q**2+(q**3 if d>=3 else 0)
        # Hensel inversion q=T*h, h^d=f(T*h); independent of residue formula.
        h=S.S(1)
        for n in range(1,K+1):
            defect=trunc(h**d-f.subs(q,T*h),n).coeff(T,n)
            h=S.expand(h-defect*T**n/d)
            check('radial:Hensel equation', trunc(h**d-f.subs(q,T*h),n)==0)
        lhs=trunc(h**(-3)*(h+T*S.diff(h,T)),K)
        for k in range(K+1):
            lam=S.Rational(k-2,d)
            rhs=S.series(f**lam,q,0,k+1).removeO().expand().coeff(q,k)
            check('radial:independent coefficient formula', zero(lhs.coeff(T,k)-rhs))
        check('radial:k2 zero', lhs.coeff(T,2)==0)
        cases.append({'d':d,'checked_k':list(range(K+1))})
    return cases


def sparse_resonance_suite():
    cases=[]
    for u,v,M in [(1,2,2),(1,2,3),(2,3,2),(1,4,2)]:
        N=u+v;d=M*N;R=w**u*(w-1)**v
        j0=N-2;ell0=M*j0-1;k0=j0*(d-1)
        for ell in range(1,ell0):
            k=2+ell*N
            if k%(d-1):
                coeff=S.S(0)
            else:
                j=k//(d-1)
                coeff=S.binomial(S.Rational(ell,M),j)*R**(ell-M*j)
            check('resonance:earlier coefficients vanish', coeff==0)
        lam=S.Rational(ell0,M)
        # Sparse binomial coefficient derived directly, not from the residue target.
        coeff=R**ell0*S.binomial(lam,j0)/R**(M*j0)
        prediction=S.binomial(j0-S.Rational(1,M),j0)/R
        check('resonance:first coefficient', zero(coeff-prediction))
        # Direct formal expansion is a second oracle on two bounded small cases.
        if N==3:
            f=R**M+q**(d-1)
            direct=R**ell0*S.series((1+q**(d-1)/R**M)**lam,q,0,k0+1).removeO().expand().coeff(q,k0)
            check('resonance:direct expansion', zero(direct-coeff))
        residue=S.residue(coeff,w,0)
        check('resonance:nonzero residue', residue!=0)
        cases.append({'u':u,'v':v,'M':M,'first_ell':ell0,'first_k':k0,'residue':str(residue)})
    # Integer-exponent resonances vanish by actual q-degree, checked literally.
    for d,M in [(6,2),(9,3)]:
        N=d//M
        f=sum((w**(d-i)*q**i for i in range(d+1)),S.S(0))
        for t in [1,2,3]:
            ell=M*t;k=2+ell*N
            check('resonance:integer exponent zero', S.Poly(f**t,q).degree()<k)
    return cases


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output', default='verification.json')
    args=parser.parse_args()
    report={'status':'PASS','terminal_verdict':'OPEN','arithmetic':'exact characteristic zero',
            'python':platform.python_version(),'sympy':S.__version__,
            'scope':'Finite regressions and algebraic identities; not a universal cancellation proof.'}
    report['fan_controls']=fan_and_inverse_suite()
    polynomial_controls()
    report['unequal_root_certificates']=leading_certificate_suite()
    report['radial_coefficients']=radial_coefficient_suite()
    report['delayed_resonances']=sparse_resonance_suite()
    report['assertions_by_category']=COUNTS
    report['assertions_total']=sum(COUNTS.values())
    report['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(args.output).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
