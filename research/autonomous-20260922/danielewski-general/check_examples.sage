"""Author's exact examples for the all-exponent construction.

This bounded oracle is not the universal proof.  For ell=1,...,6 it works in
the number field defined by one irreducible factor of the root equation and
checks polynomiality, the surface equation, and the Jacobian identity.
"""

for ell in range(1, 7):
    Qx.<x> = PolynomialRing(QQ)
    F = integral(x^ell * (x-1)^ell, x)
    G = F // x^(ell+1)
    fac = G.factor()[0][0]
    K.<r> = NumberField(fac)
    b = 1/r

    Rk.<k> = PolynomialRing(K)
    p = k*(k-b)
    f = integral(p^ell, k)
    a = f(b)
    assert f(0) == 0 and f(1) == 0 and a != 0
    assert f.derivative() == p^ell
    H, rem = (f*(f-a)).quo_rem(p^(ell+1))
    assert rem == 0 and H(0) != 0 and H(b) != 0
    assert H(1) == 0 and H.derivative()(1) != 0

    R.<s,t> = PolynomialRing(K, 2)
    n = ell+1
    kk = s^n*t+1
    pp = kk*(kk-b)
    PP = s*pp
    VV = f(kk)
    HH = H(kk)
    WW, rem = (t*HH).quo_rem(kk-1)
    assert rem == 0
    assert PP^n*WW == VV*(VV-a)
    jac = PP.derivative(s)*VV.derivative(t) - PP.derivative(t)*VV.derivative(s)
    assert jac == PP^n
    assert f.degree() == 2*ell+1

print("PASS: exact algebraic examples ell=1,...,6")
