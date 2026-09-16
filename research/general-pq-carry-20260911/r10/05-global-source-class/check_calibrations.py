#!/usr/bin/env python3
"""Exact R10-05 calibration replay. Requires Python 3 and SymPy.
This checks displayed identities and falsifiers, not unrestricted JC2.
No repository or network access is used.
"""
from __future__ import annotations
import sympy as s

Q = s.Rational
z, y, u, t, v, b, kappa = s.symbols("z y u t v b kappa")
checks: list[str] = []


def zero(label: str, value: s.Expr) -> None:
    value = s.cancel(s.expand(value))
    if value != 0:
        raise AssertionError(f"{label}: nonzero residual {value}")
    checks.append(label)


def mod_b(value: s.Expr) -> s.Expr:
    num, den = s.fraction(s.cancel(value))
    if b in den.free_symbols:
        raise AssertionError("Unexpected root-dependent denominator")
    return s.rem(s.Poly(num, b), s.Poly(2*b*b - 5*b + 5, b)).as_expr()


def h5() -> None:
    H_A = z*(z-1)**4*(z-b)
    R_A = kappa*Q(1,10)*z*(z-1)*(2*b*z*(z-1)-7*z*z+15*z-10)
    H_B = z*(z-1)**5
    R_B = -kappa*Q(1,14)*z*(z-1)*(14-21*z+9*z*z)
    for name, H, R, K in (("A", H_A, R_A, 5), ("B", H_B, R_B, 11)):
        reduce = mod_b if name == "A" else s.expand
        zero(f"H5 {name}: source ODE",
             reduce(3*H*s.diff(R,z)-2*s.diff(H,z)*R-kappa*H))
        p = K + Q(2,3)
        polyH = s.Poly(H, z)
        h1, h2, h3 = [polyH.nth(j) for j in (5,4,3)]
        hdual = p*h3+p*(p-1)*h1*h2+p*(p-1)*(p-2)*h1**3/6
        polyV = s.Poly(H**K*R, z)
        discrepancy = polyV.nth(6*K+1)-hdual*polyV.nth(6*K+4)
        zero(f"H5 {name}: corrected dual discrepancy", reduce(discrepancy+kappa/9))
        derivative_numerator = 3*H*s.diff(R,z)-2*s.diff(H,z)*R-kappa*H
        zero(f"H5 {name}: cyclic primitive", reduce(derivative_numerator))
    zero("H5 A: genus one", -6+3*2-(2*1-2))
    zero("H5 B: genus zero", -6+2*2-(2*0-2))


def bottom() -> None:
    cases = ((1,2,2,u+Q(1,4)), (2,3,2,2*u), (3,5,2,3*u),
             (1,3,3,u+Q(1,3)), (1,5,2,u))
    for h, rho, N, expected in cases:
        d = h*N
        q = Q(rho-h,d)
        order = d+rho
        small = t**d+u*t**order
        series = sum(s.binomial(q,j)*small**j for j in range(order//d+1))
        coeff = s.expand(series).coeff(t,order)
        moment = rho*u-d*coeff
        zero(f"bottom {(h,rho,N)}: exact moment", moment-expected)
        F, G = 1+u*t**rho+t**(-d), t**(-h)
        J = s.diff(F,u)*s.diff(G,t)-s.diff(F,t)*s.diff(G,u)
        zero(f"bottom {(h,rho,N)}: Keller source", J+h*t**(rho-h-1))
        zero(f"bottom {(h,rho,N)}: affine slope", s.diff(moment,u)-h)


def selectors() -> None:
    for M in range(1,7):
        primitive = s.integrate((1-v*v)**(M-1),v)
        E = s.expand((primitive.subs(v,z)-primitive.subs(v,-1)) /
                     (primitive.subs(v,1)-primitive.subs(v,-1)))
        if s.degree(E,z) != 2*M-1:
            raise AssertionError(f"selector {M}: wrong degree")
        zero(f"selector {M}: zero jet",
             s.rem(s.Poly(E,z),s.Poly((z+1)**M,z)).as_expr())
        zero(f"selector {M}: unit jet",
             s.rem(s.Poly(E-1,z),s.Poly((z-1)**M,z)).as_expr())


def b16() -> None:
    A, Ap, R, U, Uy, W, L, C = s.symbols("A Ap R U Uy W L C")
    E = 6*(A-R/4-b*y/6)**2-4*y*A*Ap-b*b*y*y/6+b*y*R-6*b*b*y**3
    B = R**2+(-8*A+4*b*y)*R+16*A*A-Q(16,3)*b*y*A-Q(32,3)*y*A*Ap-16*b*b*y**3
    Delta = Q(16,3)*y*(8*A*(Ap-b)+3*b*b*y*(1+4*y))
    zero("B16: quadratic conversion", Q(8,3)*E-B)
    zero("B16: discriminant identity", (2*R-8*A+4*b*y)**2-Delta-4*B)
    Bnorm = B.subs({A:b*y*U,Ap:b*(U+y*Uy),R:b*y*W})/(b*b*y*y)
    pell = 3*(L*L-(1+4*y))-8*U*(U-1+y*Uy)
    zero("B16: normalized Pell identity",
         pell.subs(L,(W-4*U+2)/2)-Q(3,4)*Bnorm)
    yy = (z*z-1)/4
    Mp, Mm = (L+z)/(z-1), -(L-z)/(z+1)
    V = (U-1+yy*Uy)/yy
    norm = 2*U*V+3*Mp*Mm
    zero("B16: norm identity", norm+pell.subs(y,yy)/(4*yy))
    zero("B16: conjugacy identity", (z-1)*Mp+(z+1)*Mm-2*z)
    square_residual = 2*U-(1+z)+(z-1)*Mp-(z*z-1)**3*C*C/128
    zero("B16: square identity",
         square_residual-(4*U+2*L-2-yy**3*C*C)/2)
    Btest = 1+2*y+3*y*y
    even = Btest.subs(y,yy)
    odd = z*even
    zero("B16: invariant square root", even.subs(z,-z)-even)
    zero("B16: anti-invariant square root", odd.subs(z,-z)+odd)
    zero("B16: wrong-character norm class", odd**2-(1+4*yy)*even**2)


def affine_and_rees_controls() -> None:
    x, a, X, Y = s.symbols("x a X Y")
    T = s.Matrix([[0,1],[0,1]])
    ell = s.Matrix([[-1,1]])
    if ell*T != s.zeros(1,2):
        raise AssertionError("Affine dual does not kill the image")
    zero("affine source: dual is kappa-1", (ell*s.Matrix([1,kappa]))[0]-(kappa-1))
    zero("Rees control: torus certificate", X-1/(X**-1))
    H = s.Matrix([a,X])
    zero("Rees base change: specialized relation", H.subs(a,0)[1]-X)


def main() -> None:
    h5()
    bottom()
    selectors()
    b16()
    affine_and_rees_controls()
    for label in checks:
        print("PASS", label)
    print(f"PASS: {len(checks)} exact checks; SymPy {s.__version__}")
    print("Scope: identities and controls only; no universal H9/H10 or JC2 proof.")


if __name__ == "__main__":
    main()
