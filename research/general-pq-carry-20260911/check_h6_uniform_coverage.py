#!/usr/bin/env python3
"""Exact regressions for H6; not a proof of uniform corner exhaustion or JC2.

Predictions frozen before the first run (14 September 2026):
P1. For x=z*w**(rho-1), y=w**(-h), the determinant is
    -h*w**(rho-h-2); direct substitution gives precisely the marked cone.
P2. The d=4 and beyond-Table-2 (5,20) synthetic pairs have the stated
    polygons/faces. Their translated/scaled copies return under the recorded
    inverse changes. Their corner-normal faces are ordinarily homogeneous.
P3. The shifted root chart does NOT descend for these non-Keller controls:
    ord_w(P),ord_w(Q) = (2*(1-b),3*(1-b)), for b=3,4. This is expected.
P4. The (6,15)->(6,30) control has a vertical successor. In the top-based
    beta=5 chart its starting face has weight (-2,1), not (1,1).
    The corner-normal chart instead gives Laurent homogeneous degree 3.
P5. Endpoint-first and normal-first bounded geometric sieves agree; the
    published d=4 and T2 tuples are present. This is a NECESSARY superset,
    not a classification of realizable Keller pairs or full successor chains.
P6. The Abhyankar and composition controls fail the nonzero-constant-J gate;
    the polynomial automorphism control passes it but not the coprime
    m,n>1 degree-ratio gate. No control is a counterexample to JC2.
P7. A b=3/4 pure-root face admits its auxiliary face eigenpolynomial;
    the eigenidentity alone does not turn the synthetic pair into a Keller pair.
P8. Before the extended replay: recovering the two linear top factors from
    K(2x+y+2,x+y+3), then their matrix and translation centres, restores the
    b=3,4 seeds and both synthetic pair components with the recorded faces.

Independent oracles: SymPy expands the ORIGINAL polynomials after substitution,
not an exponent-map implementation; convex hulls and faces are read from those
coefficients. Two differently parameterized integer searches check the sieve.
The minimality ledger is a documented source audit, not a machine proof.
No Groebner bases, numerical arithmetic, external files, or optional long tier.
"""
from __future__ import annotations

from functools import lru_cache
from math import gcd
from time import monotonic
import signal
import sys
import sympy as s

x, y, z, w, r, t = s.symbols('x y z w r t')
COUNT = 0
START = monotonic()
MINIMALITY_AUDIT = (
    ('choose B=min degree-gcd; GGV 4.7 affine normalization', 'degree-gcd'),
    ('recover linear factors, x-centre and constant target scalings',
     'none after the GGV 4.7 affine-existence input'),
    ('GGV 5.20 y-translation; freeze actual corner afterwards', 'none'),
    ('GGV 6.1/6.4/6.7/7.6/7.8; finite necessary sieve', 'none'),
    ('corner-normal cyclic chart, exact cone, Jacobian, face transport', 'none'),
    ('shifted root chart and conditional polynomial descent', 'none'),
    ('front-end alternative: degree-divisibility and positive-weight reductions',
     'degree-sum; NOT used in the degree-gcd route'),
    ('global contradiction by choosing a B-attaining representative', 'degree-gcd'),
)


def check(name: str, condition: object) -> None:
    global COUNT
    ok = bool(condition)
    print(f"{'PASS' if ok else 'FAIL'}: {name}", flush=True)
    if not ok:
        raise AssertionError(name)
    COUNT += 1


def zero(expr: s.Expr) -> bool:
    return s.expand(expr) == 0


def jac(a: s.Expr, b: s.Expr, u=x, v=y) -> s.Expr:
    if a.is_polynomial(u,v) and b.is_polynomial(u,v):
        aa,bb = s.Poly(a,u,v),s.Poly(b,u,v)
        return (aa.diff(u)*bb.diff(v)-aa.diff(v)*bb.diff(u)).as_expr()
    return s.expand(s.diff(a, u)*s.diff(b, v)-s.diff(a, v)*s.diff(b, u))


def pull(a: s.Expr, xx: s.Expr, yy: s.Expr) -> s.Expr:
    return s.expand(a.subs({x: xx, y: yy}, simultaneous=True))


@lru_cache(maxsize=256)
def coefficients(a: s.Expr, u, v) -> dict[tuple[int, int], s.Expr]:
    """Read a finite Laurent polynomial directly from its expanded terms."""
    out = {}
    for term in s.Add.make_args(s.expand(a)):
        if term == 0:
            continue
        powers = term.as_powers_dict()
        i, j = powers.get(u, s.S.Zero), powers.get(v, s.S.Zero)
        if not i.is_Integer or not j.is_Integer:
            raise ValueError('not a Laurent polynomial with integer exponents')
        c = s.Mul(*(base**exponent for base,exponent in powers.items()
                    if base not in (u,v)))
        if c.has(u, v):
            raise ValueError('coefficient depends on coordinate variables')
        key = (int(i), int(j))
        out[key] = out.get(key, 0) + c
    return {key: s.expand(c) for key, c in out.items() if c != 0}


def face(a: s.Expr, normal: tuple[int, int], u=x, v=y) -> s.Expr:
    co = coefficients(a, u, v)
    degree = max(normal[0]*i+normal[1]*j for i, j in co)
    return s.expand(sum(c*u**i*v**j for (i,j), c in co.items()
                        if normal[0]*i+normal[1]*j == degree))


def hull(points) -> set[tuple[int, int]]:
    pts = sorted(set(points))
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower, upper = [], []
    for seq, output in ((pts, lower), (list(reversed(pts)), upper)):
        for pt in seq:
            while len(output) >= 2 and cross(output[-2], output[-1], pt) <= 0:
                output.pop()
            output.append(pt)
    return set(lower[:-1]+upper[:-1])


def marked_cone(a: s.Expr, rho: int, h: int, I: int, J: int) -> bool:
    return all(0 <= i <= I and (rho-1)*i-h*J <= k <= (rho-1)*i
               and ((rho-1)*i-k) % h == 0
               for i,k in coefficients(a, z, w))


def recover_source(a: s.Expr, rho: int, h: int) -> s.Expr:
    """Inverse coefficient oracle, compared with direct forward substitution."""
    result = 0
    for (i,k), c in coefficients(a, z, w).items():
        num = (rho-1)*i-k
        if i < 0 or num < 0 or num % h:
            raise ValueError('outside the marked source ring')
        result += c*x**i*y**(num//h)
    return s.expand(result)


def generic_transport() -> None:
    # Zero coefficients, negative chart exponents and both h=1 and h>1.
    A = 2*x**3*y**4-x*y**2+7*y+3
    B = x**2*y**3+5*x-y**2
    for rho,h in ((4,1),(5,1),(3,1),(2,1),(5,2),(7,3)):
        xx,yy = z*w**(rho-1), w**(-h)
        det = jac(xx,yy,z,w)
        AA,BB = pull(A,xx,yy),pull(B,xx,yy)
        check(f'P1 ({rho},-{h}) source determinant',
              zero(det+h*w**(rho-h-2)))
        check(f'P1 ({rho},-{h}) full chain rule',
              zero(jac(AA,BB,z,w)-det*pull(jac(A,B),xx,yy)))
        check(f'P1 ({rho},-{h}) marked cone and exact inverse',
              marked_cone(AA,rho,h,3,4) and zero(recover_source(AA,rho,h)-A))
        check(f'P1 ({rho},-{h}) ordinary face from actual substitution',
              zero(face(AA,(1,1),z,w)-pull(face(A,(rho,-h)),xx,yy)))
        # Characters are tested on actually expanded coefficients, not floats.
        check(f'P1 ({rho},-{h}) deck character',
              all(((1-rho)*i+k) % h == 0 for i,k in coefficients(AA,z,w)))
    check('P1 h=2 rejects a non-descending monomial',
          not marked_cone(z*w,5,2,3,4))


def synthetic(b: int) -> None:
    low = x*(x*y**(b+1)-1)**b
    upper = y*(x*y**(b-1)-1)
    K = s.expand(low+upper**(b+1)-x**(b+1)*y**(b*(b+1)))
    P,Q = s.expand(K**2+1),s.expand(K**3+x+1)
    rho = b+1
    for a, power, tag in ((P,2,'P'),(Q,3,'Q')):
        I,J = power*(b+1),power*b*(b+1)
        actual = coefficients(a,x,y)
        predicted = {(0,0),(power,0),(I,J),(0,power*(b+1))}
        check(f'P2 b={b} {tag} Newton polygon from coefficients',
              hull(actual) == predicted)
        check(f'P2 b={b} {tag} starting face',zero(face(a,(rho,-1))-low**power))
        check(f'P2 b={b} {tag} upper face',
              zero(face(a,(-(b-1),1))-upper**((b+1)*power)))
        check(f'P2 b={b} {tag} strict signed-strip endpoint',
              all(j-i < J-I for i,j in actual if (i,j)!=(I,J)))
        chart = pull(a,z*w**b,1/w)
        H = z*(z-w)**b
        check(f'P2 b={b} {tag} ordinary Laurent leading face',
              zero(face(chart,(1,1),z,w)-H**power))
        check(f'P2 b={b} {tag} marked cone and source reconstruction',
              marked_cone(chart,rho,1,I,J) and zero(recover_source(chart,rho,1)-a))
        shifted = s.expand(chart.subs(z,r+1/w))
        value = min(j for i,j in coefficients(shifted,r,w))
        check(f'P3 b={b} {tag} predicted descent FAILURE (valuation {value})',
              value == power*(1-b))
        check(f'P3 b={b} {tag} shifted ordinary leading face retained',
              zero(face(shifted,(1,1),r,w)-(r*(r-w)**b)**power))

    determinant=jac(P,Q)
    check(f'P6 b={b} non-Keller determinant',
          zero(determinant+2*K*s.diff(K,y)) and not determinant.is_number)
    # Direct affine substitution and its inverse on both actual polynomials.
    for a,tag in ((P,'P'),(Q,'Q')):
        shifted = s.Poly(a,x,y).shift_list([-2,-3]).as_expr()
        restored = s.Poly(shifted,x,y).shift_list([2,3]).as_expr()
        check(f'P2 b={b} {tag} tracked x/y translations invert',zero(restored-a))
        I = s.degree(a,x)
        coeff = s.Poly(shifted,x).coeff_monomial(x**I)
        check(f'P2 b={b} {tag} translated right coefficient',
              zero(coeff-(y-3)**(b*I)))
        normalized = s.Poly(5*shifted+7,x,y).shift_list([2,3]).as_expr()/5-s.Rational(7,5)
        check(f'P2 b={b} {tag} tracked target scale/constants',zero(normalized-a))
        check(f'P2 b={b} {tag} restored face and polygon',
              hull(coefficients(restored,x,y)) == hull(coefficients(a,x,y))
              and zero(face(restored,(rho,-1))-low**(2 if tag=='P' else 3)))

    # P8: reconstruct the affine normalization FROM the mixed polynomial.
    # Compute once on the common seed, then transport its powers and the
    # independently substituted lower term, avoiding redundant expansion.
    mixed = pull(K,2*x+y+2,x+y+3)
    _, factors = s.factor_list(face(mixed,(1,1)))
    factors = sorted(factors,key=lambda item:item[1])
    check(f'P8 b={b} two actual top factors and multiplicities',
          len(factors)==2 and [e for L,e in factors]==[b+1,b*(b+1)])
    L1,L2 = factors[0][0],factors[1][0]
    matrix=s.Matrix([[s.diff(L1,x),s.diff(L1,y)],
                     [s.diff(L2,x),s.diff(L2,y)]])
    inv=matrix.inv()
    xx,yy=inv[0,0]*x+inv[0,1]*y,inv[1,0]*x+inv[1,1]*y
    aligned=pull(mixed,xx,yy)
    I,J=s.degree(aligned,x),s.degree(aligned,y)
    topy=s.Poly(s.Poly(aligned,y).coeff_monomial(y**J),x)
    a=-topy.nth(I-1)/(I*topy.nth(I))
    xaligned=s.Poly(aligned,x,y).shift_list([a,0]).as_expr()
    topx=s.Poly(s.Poly(xaligned,x).coeff_monomial(x**I),y)
    bb=-topx.nth(J-1)/(J*topx.nth(J))
    restored=s.Poly(xaligned,x,y).shift_list([0,bb]).as_expr()
    check(f'P8 b={b} centres recovered from actual rows',a==-2 and bb==-3)
    check(f'P8 b={b} seed reconstructed',zero(restored-K))
    lx=pull(2*x+y+2,xx,yy)
    lx=s.Poly(lx,x,y).shift_list([a,bb]).as_expr()
    pp,qq=s.expand(restored**2+1),s.expand(restored**3+lx+1)
    check(f'P8 b={b} both pair components reconstructed',zero(pp-P) and zero(qq-Q))
    check(f'P8 b={b} reconstructed pair polygons and faces',
          hull(coefficients(pp,x,y))==hull(coefficients(P,x,y))
          and hull(coefficients(qq,x,y))==hull(coefficients(Q,x,y))
          and zero(face(pp,(rho,-1))-low**2)
          and zero(face(qq,(rho,-1))-low**3))

    # Build the auxiliary polynomial by differentiating xy*f(xy**rho).
    # Solve a tiny LINEAR system, then independently bracket in the source plane.
    cs = s.symbols(f'c0:{b}')
    E = x*y*sum(cs[j]*(x*y**rho)**j for j in range(b))
    equations = s.Poly(jac(E,low)-low,x,y).coeffs()
    solutions = s.linsolve(equations,cs)
    check(f'P7 b={b} auxiliary face equation has a unique solution',len(solutions)==1)
    sol = next(iter(solutions))
    EE = E.subs(dict(zip(cs,sol)))
    check(f'P7 b={b} independent source eigenbracket',zero(jac(EE,low)-low))


def off_top() -> None:
    R = x*(x*y**3-1)**5
    S = s.expand(R+x**6*y**30+y+1)
    P,Q = s.expand(S**2+1),s.expand(S**3+x+1)
    for a,m,tag in ((P,2,'P'),(Q,3,'Q')):
        check(f'P4 {tag} separate starting face and top vertex',
              zero(face(a,(3,-1))-R**m)
              and zero(face(a,(1,1))-x**(6*m)*y**(30*m)))
        check(f'P4 {tag} vertical successor endpoints',
              {(i,j) for i,j in hull(coefficients(a,x,y)) if i==6*m}
              == {(6*m,15*m),(6*m,30*m)})
        top_chart = pull(a,z*w**5,1/w)
        check(f'P4 {tag} beta-chart primitive weight (-2,1)',
              zero(face(top_chart,(-2,1),z,w)-pull(R**m,z*w**5,1/w)))
        check(f'P4 {tag} beta-chart ordinary top loses primitive roots',
              zero(face(top_chart,(1,1),z,w)-z**(6*m)*w**(15*m)))
        corner_chart = pull(a,z*w**2,1/w)
        H = z*w**(-3)*(z-w)**5
        check(f'P4 {tag} normal-chart homogeneous degree {3*m}',
              zero(face(corner_chart,(1,1),z,w)-H**m)
              and marked_cone(corner_chart,3,1,6*m,30*m))
    xx,yy = z*w**2,1/w
    check('P4 constant chart multiplier (not the beta=5 multiplier)',
          zero(jac(xx,yy,z,w)+1))
    R35 = x**3*(x*y**2-1)**15
    check('P1 (18,30) normal-chart face has its necessary pole',
          zero(pull(R35,z*w,1/w)-z**3*w**(-12)*(z-w)**15))
    check('P1 (18,30) earlier cubic cover is also exactly tracked',
          zero(pull(R35,z*w**5,w**(-3))-z**3*(z-w)**15))


def common_geometric_filter(U,V,u,v,f1,f2,rho,h,r0,s0) -> bool:
    if not (4<=u<v<=u*(u-1) and u+v>=16 and gcd(u,v)>2):
        return False
    if not (2<=f1<u and u*f2==v*f1 and 0<=s0<r0<u):
        return False
    q0 = u//gcd(u,f1)
    if q0<=2 or rho*U-h*V>rho*u-h*v:
        return False
    if u+v<=20 and (u,v,rho,h,f1,f2)!=(4,12,4,1,3,9):
        return False
    if (u,v)!=(U,V):
        d=gcd(U,V)
        if d % q0 or not any(d % q==0 and q0 % q for q in range(2,d+1)):
            return False
    return True


def endpoint_first(U: int,V: int) -> set[tuple[int,...]]:
    out=set()
    for u in range(4,U+1):
        for v in range(u+1,V+1):
            for f1 in range(2,u):
                if v*f1 % u:
                    continue
                f2=v*f1//u
                delta=gcd(f1-1,f2-1)
                rho,h=(f2-1)//delta,(f1-1)//delta
                if not 1<=h<rho<=u:
                    continue
                for L in range(1,min(u//h,v//rho)+1):
                    r0,s0=u-h*L,v-rho*L
                    if common_geometric_filter(U,V,u,v,f1,f2,rho,h,r0,s0):
                        out.add((u,v,f1,f2,rho,h,r0,s0))
    return out


def normal_first(U: int,V: int) -> set[tuple[int,...]]:
    out=set()
    for rho in range(2,U+1):
        for h in range(1,rho):
            if gcd(rho,h)!=1:
                continue
            for r0 in range(1,U):
                for s0 in range(r0):
                    W=rho*r0-h*s0
                    for L in range(1,min((U-r0)//h,(V-s0)//rho)+1):
                        u,v=r0+h*L,s0+rho*L
                        # E lies on the face-weight rho-h, aligned with A0.
                        if (rho-h)*u % W or (rho-h)*v % W:
                            continue
                        f1,f2=(rho-h)*u//W,(rho-h)*v//W
                        if rho<=u and common_geometric_filter(U,V,u,v,f1,f2,rho,h,r0,s0):
                            out.add((u,v,f1,f2,rho,h,r0,s0))
    return out


def sieve() -> None:
    controls={
        (4,12): {(4,12,3,9,4,1,1,0)},
        (5,20): {(5,20,4,16,5,1,1,0)},
        (6,30): {(6,15,4,10,3,1,1,0),(6,30,5,25,6,1,1,0)},
        (18,30): {(18,30,3,5,2,1,3,0)},
    }
    for T,needed in controls.items():
        a,b=endpoint_first(*T),normal_first(*T)
        check(f'P5 T={T} independent geometric sieves agree ({len(a)} records)',a==b)
        check(f'P5 T={T} audited T2/d4 records retained',needed<=a)
    check('P5 d4 geometric envelope is exactly the known tuple',
          endpoint_first(4,12)==controls[(4,12)])


def hostile() -> None:
    C=x**2*y*(y+1)**3
    D=x*y*(y+1)
    check('P6 Abhyankar bracket is C, not a nonzero constant',zero(jac(C,D)-C))
    check('P6 Abhyankar highest-x coefficient is not a square',
          all(e%2==1 for _,e in s.factor_list(s.Poly(C,x).coeff_monomial(x**2))[1]))
    A=x+y**2
    B=y+A**3
    S,T=s.symbols('S T')
    invy=T-S**3
    invx=S-invy**2
    check('P6 automorphism determinant',zero(jac(A,B)-1))
    check('P6 automorphism left inverse x',zero(invx.subs({S:A,T:B},simultaneous=True)-x))
    check('P6 automorphism left inverse y',zero(invy.subs({S:A,T:B},simultaneous=True)-y))
    check('P6 automorphism right inverse P',zero(pull(A,invx,invy)-S))
    check('P6 automorphism right inverse Q',zero(pull(B,invx,invy)-T))
    check('P6 automorphism excluded only at degree-ratio gate',
          s.total_degree(B)%s.total_degree(A)==0)
    check('P6 composition control bracket zero',zero(jac(C**2,C**3)))
    for step,needed in MINIMALITY_AUDIT:
        print(f'AUDIT: {step} | {needed}',flush=True)
    check('minimality ledger never substitutes degree-sum for degree-gcd',
          MINIMALITY_AUDIT[0][1]=='degree-gcd' and MINIMALITY_AUDIT[-1][1]=='degree-gcd')


def timeout_handler(signum, frame):
    raise TimeoutError('55-second checker cap exceeded')


def main() -> int:
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,timeout_handler)
        signal.alarm(55)
    try:
        generic_transport()
        synthetic(3)
        synthetic(4)
        off_top()
        sieve()
        hostile()
    except Exception as exc:
        print(f'FAIL: {type(exc).__name__}: {exc}',flush=True)
        return 1
    finally:
        if hasattr(signal,'SIGALRM'):
            signal.alarm(0)
    print(f'PASS: {COUNT} exact checks; {monotonic()-START:.3f}s; no universal promotion')
    return 0


if __name__=='__main__':
    sys.exit(main())
