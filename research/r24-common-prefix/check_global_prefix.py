#!/usr/bin/env python3
"""R24 finite exact regressions; universal arguments are in the adjacent notes.

Run: python3 research/r24-common-prefix/check_global_prefix.py
Requires SymPy. No network, no floating-point arithmetic, no JC2 certificate.
The rational-number root oracle does not call the symbolic extractor.
"""
from __future__ import annotations
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any
import sympy as S

x, y, t, z, W = S.symbols('x y t z W')
checks: list[dict[str, Any]] = []

def check(name: str, ok: Any) -> None:
    checks.append({'name': name, 'pass': bool(ok)})

def eq(name: str, lhs: S.Expr, rhs: S.Expr = S.S.Zero) -> None:
    check(name, S.cancel(lhs-rhs) == 0)

def jac(f: S.Expr, g: S.Expr, a=x, b=y) -> S.Expr:
    return S.cancel(S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a))

def interval(f: S.Expr) -> tuple[int, int] | None:
    f = S.expand(f)
    if f == 0:
        return None
    powers = [int(term.as_powers_dict().get(z, 0)) for term in S.Add.make_args(f)]
    return min(powers), max(powers)

def root_symbolic(F: S.Expr, C: S.Expr, r: int, cap: int) -> list[S.Expr]:
    out = [C]
    for j in range(1, cap):
        old = sum(out[k]*t**k for k in range(j))
        Ej = S.expand(F-old**r).coeff(t,j)
        out.append(S.cancel(Ej/(r*C**(r-1))))
    return out

def convolution(a: list[Fraction], b: list[Fraction], cap: int) -> list[Fraction]:
    out = [Fraction(0) for _ in range(cap)]
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i+j < cap:
                out[i+j] += ai*bj
    return out

def root_oracle(coeff: list[Fraction], constant: Fraction, r: int) -> list[Fraction]:
    # Generalized-binomial convolution, not coefficientwise root division.
    cap = len(coeff)
    e = [a/constant**r for a in coeff]
    e[0] -= 1
    term = [Fraction(1)] + [Fraction(0)]*(cap-1)
    out = [Fraction(0)]*cap
    choose = Fraction(1)
    for k in range(cap):
        if k:
            term = convolution(term, e, cap)
            choose *= (Fraction(1,r)-k+1)/k
        for j in range(cap):
            out[j] += constant*choose*term[j]
    return out

def geometry() -> None:
    xt, yt = t*z, t**-2/z
    eq('toric_determinant',jac(xt,yt,t,z),t**-2/z)
    alpha,a,b=S.symbols('alpha a b', nonzero=True)
    zz=alpha+a*t+b*t**2
    form=S.diff(t**-2/zz,t)*t*zz
    eq('individual_residue',S.residue(form,t,0),-a/alpha)
    # Unit times a product whose roots move at order >=2.
    for r in range(2,7):
        F=(1+t+z*t**2)*S.prod(z-(i+1)*t**2-(i+2)*t**3 for i in range(r))
        for j in range(1,2*r):
            row=S.Poly(S.expand(F).coeff(t,j),z)
            order=min((mon[0] for mon,c in row.terms() if c),default=1000)
            check(f'weierstrass_r{r}_j{j}',order>=max(0,r-j//2))

def rows() -> None:
    C,h,cp,hp,delta,r,s,beta=S.symbols('C h cp hp delta r s beta', nonzero=True)
    p2=C**(r-1)*h
    p2p=(r-1)*C**(r-2)*cp*h+C**(r-1)*hp
    forcing=s*beta*(s-r)/r*C**(s-r-1)*p2*((r*delta-2)*cp*p2-delta*C*p2p)
    D=beta*s*(s-r)/(2*r)*C**(s-2)*h**2
    Dp=beta*s*(s-r)/(2*r)*((s-2)*C**(s-3)*cp*h**2+2*C**(s-2)*h*hp)
    value=C**(r-1)*(delta*C*Dp-(s*delta-4)*cp*D)+forcing
    check('row4_symbolic_common_root',S.simplify(S.powsimp(S.expand(value),force=True))==0)
    for delta0 in range(3,16):
        check(f'rows12_no_integral_resonance_delta{delta0}',all(k%delta0 for k in [1,2]))

def native_bounds() -> None:
    for u in [2,4,6,8]:
        d=u//2
        for v in [u+1,u+3]:
            delta=2*v-u
            for r in [2,3,4]:
                # Enumeration of all native monomials, independent of interval formulas.
                byrow: dict[int,list[int]]={}
                for i in range(r*u+1):
                    for k in range(r*v+1):
                        j=r*delta+i-2*k
                        if 0<=j<2*delta:
                            byrow.setdefault(j,[]).append(i-k)
                for j in range(2*delta):
                    predicted=(r*(d-v)+(j+1)//2,r*(u-v)+j//2)
                    check(f'row_interval_{u}_{v}_{r}_{j}',
                          (min(byrow[j]),max(byrow[j]))==predicted)
            for j in range(delta+2):
                lo=d-v+(j+1)//2
                hi=u-v+j//2
                native=[(2*b+delta-j,b+delta-j) for b in range(lo,hi+1)]
                check(f'root_polynomial_rectangle_{u}_{v}_{j}',
                      all(0<=i<=u and (1 if j<delta else 0)<=k<=v for i,k in native))
            # First support-allowed negative native y power in the extended root.
            j=delta+2; b=d-v+(j+1)//2
            check(f'first_possible_y_pole_{u}_{v}',(2*b+delta-j,b+delta-j)==(0,-1))

def globalization_models() -> None:
    for u,v,r in [(2,3,2),(2,4,3),(4,5,2)]:
        d=u//2; delta=2*v-u
        f=S.prod(z-k for k in range(1,d+1))
        H=y**(v-d)*f.subs(z,x*x*y)
        # All corrections have strictly positive t-order, no row 1.
        K=S.expand(H+y**(v-d-1)+x*y)
        P=S.expand(K**r+K+x)
        F=S.expand(t**(r*delta)*P.subs({x:t*z,y:t**-2/z},simultaneous=True))
        C=z**(d-v)*f
        out=root_symbolic(F,C,r,delta)
        expected=S.expand(t**delta*K.subs({x:t*z,y:t**-2/z},simultaneous=True))
        for j,dj in enumerate(out):
            eq(f'global_root_{u}_{v}_{r}_{j}',dj,expected.coeff(t,j))
            bounds=interval(dj)
            check(f'global_support_{u}_{v}_{r}_{j}',bounds is None or
                  (bounds[0]>=d-v+(j+1)//2 and bounds[1]<=u-v+j//2))
        for z0 in [d+1,d+2]:
            coeff=[Fraction(F.coeff(t,j).subs(z,z0)) for j in range(delta)]
            oracle=root_oracle(coeff,Fraction(C.subs(z,z0)),r)
            check(f'independent_fraction_oracle_{u}_{v}_{r}_{z0}',
                  oracle==[Fraction(q.subs(z,z0)) for q in out])
    # Polynomial P can have a nonpolynomial extended root, even with a simple face.
    H=y**2*(x*x*y-1)
    P=S.expand(H**2+2*H/y)
    F=S.expand(t**8*P.subs({x:t*z,y:t**-2/z},simultaneous=True))
    C=(z-1)/z**2
    ds=root_symbolic(F,C,2,8)
    eq('extended_root_first_pole_coefficient',ds[6],z)
    eq('inverse_y_native_identity',(t**2*z).subs({t:1/(x*y),z:x*x*y}),1/y)
    check('extended_root_control_P_polynomial',S.denom(P)==1)

def regularity_boundary() -> None:
    # All r roots split at order delta=4. The first centered defect is t^8.
    C=(z-1)/z**2
    for r in [2,3,4,5]:
        F=C**r+t**8*C**(r-2)
        out=root_symbolic(F,C,r,9)
        for j in range(1,8):
            eq(f'centered_regularity_r{r}_j{j}',out[j],0)
        eq(f'first_finite_root_pole_at_2delta_r{r}',out[8],1/(r*C))
        check(f'finite_root_pole_genuine_r{r}',S.denom(S.cancel(out[8])).subs(z,1)==0)
        coeff=[Fraction(S.expand(F).coeff(t,j).subs(z,2)) for j in range(9)]
        oracle=root_oracle(coeff,Fraction(C.subs(z,2)),r)
        check(f'extended_independent_oracle_r{r}',oracle==[Fraction(q.subs(z,2)) for q in out])

def main() -> int:
    try:
        geometry(); rows(); native_bounds(); globalization_models(); regularity_boundary()
    except Exception as exc:
        checks.append({'name':'checker_exception','pass':False,'detail':repr(exc)})
    failed=[c for c in checks if not c['pass']]
    report={'status':'FAIL' if failed else 'PASS','checks':len(checks),
            'passed':len(checks)-len(failed),'failed':failed,'detail':checks,
            'sympy':S.__version__,
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'scope':'Finite exact identities and regression models; not a universal proof or repository gate'}
    Path(__file__).with_name('global-prefix-verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f"{report['status']}: {report['passed']}/{report['checks']} exact checks")
    for item in failed: print(item)
    return int(bool(failed))

if __name__=='__main__':
    raise SystemExit(main())
