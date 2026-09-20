#!/usr/bin/env python3
"""Exact author replay for the finite nodal nonmonic source family.

Requires SymPy. This checks specified identities, not unrestricted JC2,
independent review, or the repository integration gate.
"""
import hashlib
import json
import platform
from pathlib import Path
import sympy as s


def main() -> None:
    checks = []
    def require(condition, label: str) -> None:
        if not bool(condition):
            raise AssertionError(label)
        checks.append(label)

    x, y, z, w, p, h, t, k = s.symbols('x y z w p h t k')
    H = y**2-x**3-2*x
    K = x*H-1
    L, U, V = x*K**2, y*K**3, y*H*K
    R0 = U-V*(1-K+K**2-K**3)
    P, Q = s.expand(L+H**3), s.expand(R0+H**7)
    def jac(f, g):
        return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))

    require(s.expand(L*R0-U*(L-1+K**4)) == 0, 'norm numerator identity')
    require(s.expand(U**2-(H*K**6+L**3+2*L*K**4)) == 0,
            'quadratic U identity')
    require(s.expand(jac(L,H)-2*y*K*(3*K+2)) == 0, 'J(L,H) identity')

    # Characteristic polynomial on the original finite base (L,H).
    numerator = s.resultant(k**3+k**2-h*p,
        p**2*t**2-(p-1+k**4)**2*(h*k**6+p**3+2*p*k**4), k)
    C = s.Poly(s.cancel(numerator/p**6), p,h,t)
    require(s.Poly(C.as_expr(),t).LC() == 1, 'monic norm in t')
    require(s.degree(C.as_expr(),t) == 6, 'norm degree six')
    shifted = s.Poly(s.expand(C.as_expr().subs(p,p-h**3)),t)
    degrees = {j: int(s.degree(shifted.nth(j),h)) for j in (0,2,4,6)}
    require(degrees == {0:39, 2:26, 4:13, 6:0}, 'shifted coefficient degrees')
    require(all(shifted.nth(j) == 0 for j in (1,3,5)), 'odd norm coefficients zero')
    require(all(degrees[j]+7*j < 42 for j in (0,2,4)),
            'unique monic h^42 after t=q-h^7')

    chart = {x:z**-2, y:z**-3+z+z**6*w}
    J0 = s.expand(jac(L,R0).subs(chart))
    minimum = min(term.as_powers_dict().get(z,0) for term in s.Add.make_args(J0))
    residue = s.factor(J0.coeff(z,0))
    expected = 32*w**2*(16*w**4+4*w**2-1)
    require(minimum == 0, 'generic boundary Jacobian valuation zero')
    require(s.expand(residue-expected) == 0, 'exact boundary Jacobian polynomial')
    require(all(residue.subs(w,v) == 8 for v in (s.Rational(1,2),-s.Rational(1,2))),
            'Jacobian unit at both nodal endpoints')

    J7 = jac(P,Q)
    require(J7.subs({x:0,y:0}) == -1, 'first source Jacobian value')
    require(J7.subs({x:1,y:0}) == 59620, 'second source Jacobian value')
    require(s.rem(J7-6*y**2*H**4,K,y).expand() == 0, 'K is not a forced critical factor')
    require(s.gcd(s.gcd(P,s.diff(P,x)),s.diff(P,y)) == 1, 'P is squarefree')

    F = s.expand(Q**2-P*(P-1)**2)
    require(s.Poly(F,y).LC() == 1, 'pullback monic in y')
    require(s.degree(F,y) == 28, 'pullback y-degree 28')
    specialized = s.Poly(F.subs(x,1),y,modulus=101)
    require(specialized.degree() == 28, 'specialization preserves degree')
    require(s.gcd(specialized,specialized.diff()).degree() == 0,
            'squarefree specialization modulo 101')

    receipt = {
        'status':'PASS_EXACT_AUTHOR_NODAL_NONMONIC_CONTROL',
        'scope':'Specified identities and a single squarefree source instance; not an independent review or a repository gate.',
        'python':platform.python_version(), 'sympy':s.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'checks':checks, 'check_count':len(checks),
        'M_checked':7, 'generic_degree_from_author_proof':42,
        'boundary_residue_in_w':str(residue),
        'shifted_norm_h_degrees':degrees,
        'unrestricted_JC2':'OPEN', 'repository_gate':'NOT_RUN'
    }
    print(json.dumps(receipt,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
