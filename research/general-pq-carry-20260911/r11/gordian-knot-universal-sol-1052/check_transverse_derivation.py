#!/usr/bin/env python3
"""Exact sign/regression checks for note 12.

Finite fixtures do not prove the universal theorem.
"""
import sympy as sp

x, y, z, Lam = sp.symbols("x y z Lam", nonzero=True)


def jac(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x))


def vec_apply(X, f):
    Xx, Xy = X
    return sp.cancel(Xx*sp.diff(f, x)+Xy*sp.diff(f, y))


def bracket(X, Y):
    return (
        sp.cancel(vec_apply(X, Y[0])-vec_apply(Y, X[0])),
        sp.cancel(vec_apply(X, Y[1])-vec_apply(Y, X[1])),
    )


def check_fixture(P, Q, m, n, a, b):
    kap = jac(P, Q)
    assert kap != 0 and not (kap.has(x) or kap.has(y))
    dP = (sp.diff(Q, y)/kap, -sp.diff(Q, x)/kap)
    dQ = (-sp.diff(P, y)/kap, sp.diff(P, x)/kap)
    V = (sp.expand(m*P*dP[0]+n*Q*dQ[0]), sp.expand(m*P*dP[1]+n*Q*dQ[1]))
    W = (sp.expand(-b*P*dP[0]+a*Q*dQ[0]), sp.expand(-b*P*dP[1]+a*Q*dQ[1]))
    assert a*m+b*n == 1
    r = P**a * Q**b
    zeta = Q**m/P**n
    assert sp.cancel(vec_apply(W, r)) == 0
    assert sp.cancel(vec_apply(W, zeta)-zeta) == 0
    assert all(sp.cancel(c) == 0 for c in bracket(V, W))
    Delta = Q**m-Lam*P**n
    assert sp.cancel(vec_apply(V, Delta)-m*n*Delta) == 0
    assert sp.cancel(vec_apply(W, Delta)-Lam*P**n-a*m*Delta) == 0
    return 6


def main():
    checks = 0
    checks += check_fixture(x+y**2, y, 2, 3, -1, 1)
    checks += check_fixture(x, y+x**2, 3, 5, 2, -1)

    h = z**2+2
    k = z**3+3*z
    m, n, D, H, kap = 2, 3, 1, 1, 12
    c = sp.Rational(H, D)
    wr = sp.expand(n*sp.diff(h,z)*k-m*h*sp.diff(k,z))
    assert wr == sp.Rational(-H*kap, D)
    checks += 1
    psi = sp.cancel(k**m/h**n)
    v = sp.cancel(h*k/(c*kap))
    W0psi = sp.cancel(v*sp.diff(psi,z))
    assert sp.cancel(W0psi-psi) == 0
    checks += 1
    a, b = -1, 1
    R0 = sp.cancel(h**a*k**b)
    lhs = sp.cancel(v*sp.diff(R0,z)/R0)
    rhs = sp.cancel((a*sp.diff(h,z)*k+b*h*sp.diff(k,z))/(c*kap))
    assert sp.cancel(lhs-rhs) == 0
    checks += 1

    print(f"PASS: {checks} exact transverse-derivation controls")


if __name__ == "__main__":
    main()
