"""Clean-room exact controls for packets 02--03.

The author checker is not imported.  These checks replay the weighted
Wronskian/resultant family and the two legal leading-degree descents.
"""
import sympy as sp

c, u, x, y, z, T, V = sp.symbols("c u x y z T V")


def zero(expr, label):
    got = sp.cancel(sp.expand(expr))
    assert got == 0, f"{label}: {got}"


def jac(A, B, a=c, b=u):
    return sp.expand(sp.diff(A, a) * sp.diff(B, b) - sp.diff(A, b) * sp.diff(B, a))


def ad_residual(A):
    P = sp.Poly(A, c)
    d = P.degree()
    a_d = P.nth(d)
    center = -P.nth(d - 1) / (d * a_d)
    alpha = sp.diff(a_d, u) / (d * a_d)
    beta = -sp.diff(center, u) - alpha * center
    gamma = sp.diff(A.subs(c, center), u)
    return sp.cancel(sp.diff(A, u) - (alpha * c + beta) * sp.diff(A, c) - gamma)


def reduce_divisible(A, B):
    original = jac(A, B)
    moves = 0
    while sp.degree(A, c) > 0 and sp.degree(B, c) > 0:
        d, n = sp.degree(A, c), sp.degree(B, c)
        old = d + n
        if n % d == 0:
            m = n // d
            a = sp.Poly(A, c).LC()
            b = sp.Poly(B, c).LC()
            lam = sp.cancel(b / a**m)
            assert not lam.free_symbols, f"nonconstant shear coefficient {lam}"
            B = sp.expand(B - lam * A**m)
        elif d % n == 0:
            m = d // n
            a = sp.Poly(A, c).LC()
            b = sp.Poly(B, c).LC()
            lam = sp.cancel(a / b**m)
            assert not lam.free_symbols, f"nonconstant symmetric coefficient {lam}"
            A = sp.expand(A - lam * B**m)
        else:
            break
        assert sp.degree(A, c) + sp.degree(B, c) < old
        zero(jac(A, B) - original, "legal target shear Jacobian")
        moves += 1
    return A, B, moves


def main():
    for v0 in range(1, 6):
        A = c**3 + 3*c*u**(2*v0)
        B = c**4 + 4*c**2*u**(2*v0) + 2*u**(4*v0)
        rho = 24*v0*u**(6*v0 - 1)
        zero(jac(A, B) - rho, f"WH Jacobian v={v0}")
        # Euler/Wronskian identity, with weights wt(c)=v0, wt(u)=1.
        aa, bb = A.subs({c: z, u: 1}), B.subs({c: z, u: 1})
        zero(4*v0*sp.diff(aa, z)*bb - 3*v0*aa*sp.diff(bb, z) - 24*v0,
             f"WH Wronskian v={v0}")
        zero(sp.resultant(A - T, B - V, c) -
             (T**4 + 4*T**2*u**(6*v0) - V**3 + 3*V*u**(8*v0) + 2*u**(12*v0)),
             f"WH resultant v={v0}")
        assert ad_residual(A) != 0 and ad_residual(B) != 0
        P = sp.expand(A.subs({c: x**(6*v0 + 1)*y, u: 1/x}, simultaneous=True))
        Q = sp.expand(B.subs({c: x**(6*v0 + 1)*y, u: 1/x}, simultaneous=True))
        assert sp.Poly(P, x, y).domain is not None
        assert sp.expand(Q).coeff(x, -4*v0) != 0
        assert sp.expand(Q).coeff(x, -4*v0) == 2
        zero(jac(P, Q, x, y) - 24*v0, f"retained rational Jacobian v={v0}")

    A = c**3 + 3*c*u**2
    B0 = c**4 + 4*c**2*u**2 + 2*u**4
    AA, BB, moves = reduce_divisible(A, B0 + A**2)
    assert moves == 1 and AA == A and BB == B0
    A = c**3 + u*c
    B0 = c**2 + sp.Rational(2, 3)*u
    AA, BB, moves = reduce_divisible(A, B0 + A**3 + A)
    assert moves == 2 and AA == A and BB == B0
    zero(ad_residual(BB), "quadratic terminal AD")
    # Mutation: the leading ratio is not a constant when the Jacobian's top
    # coefficient condition is omitted, so no legal shear may be inferred.
    A = c**3 + u*c
    B = u*c**6 + c
    assert sp.diff(sp.cancel(sp.Poly(B, c).LC() / sp.Poly(A, c).LC()**2), u) != 0
    print("PASS: clean-room weighted/descent exact controls")


if __name__ == "__main__":
    main()
