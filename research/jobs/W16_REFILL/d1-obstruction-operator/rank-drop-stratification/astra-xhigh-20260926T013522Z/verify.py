#!/usr/bin/env python3
"""Independent exact row extraction for the universal second-layer normal form.

Run under timeout 120. Samples are hostile controls, not universal evidence.
The symbolic identity and the result's PID proof supply the uniform claims.
"""
import sympy as S

s, z = S.symbols("s z")


def zero(f):
    return S.cancel(f) == 0


def polynomial(f):
    return S.Poly(S.denom(S.cancel(f)), s).degree() == 0


def primitive(a, g, x, g1, y, p, w):
    return S.cancel(S.Rational(w, p)*g*y/a
                    + S.Rational(w-1, p)*x*g1/a
                    - S.Rational(w*(w+p-2), 2*p*p)*g*x*x/a**2)


def abstract_identity():
    p, w = S.symbols("p w", nonzero=True)
    a, g, x, y, j = [S.Function(n)(s) for n in ("a", "g", "x", "y", "j")]
    F = w/p*g*y/a + (w-1)/p*x*j/a-w*(w+p-2)/(2*p*p)*g*x*x/a**2
    A, G = a+x*z+y*z*z, g+j*z+F*z*z
    raw = S.diff(A, s)*(w*G-z*S.diff(G, z))-(p*A-z*S.diff(A, z))*S.diff(G, s)
    e1, e2 = [S.expand(raw).coeff(z, i) for i in (1, 2)]
    residual = e2-(p+w-2)/p*x/a*e1
    assert zero(residual.subs(S.diff(g, s), w/p*g*S.diff(a, s)/a))
    print("PASS symbolic raw-J coefficient identity, arbitrary p,w,A0,A1,A2,G1")


def raw_rows(d, h, k, a, b, g, x, y, g1, kap, extra=0):
    p, q, w = d*h, d*k, d*(h*k-h-k)+2
    tau = S.Rational(k, h)
    b1 = S.cancel(tau*b*x/a)
    b2 = S.cancel(tau*b*y/a+tau*(tau-1)/2*b*x*x/a**2)
    g2 = primitive(a, g, x, g1, y, p, w)+extra
    A, B, G = a+x*z+y*z*z, b+b1*z+b2*z*z, g+g1*z+g2*z*z
    # Taylor extraction from full expressions, not the proposed row formula.
    r = B**h-A**k
    j = S.diff(A, s)*(w*G-z*S.diff(G, z))-(p*A-z*S.diff(A, z))*S.diff(G, s)-h*kap*z*B**(h-1)
    for i in range(3):
        assert zero(S.diff(r, z, i).subs(z, 0))
        assert zero(S.diff(j, z, i).subs(z, 0))
    return b1, b2, S.cancel(g2)


def residue(a, c, target, scalar):
    common = S.gcd(a, c)
    quotient = S.cancel(target/(a*common))
    if not polynomial(quotient):
        return None
    modulus = S.Poly(S.cancel(a/common), s).monic().as_expr()
    if S.degree(modulus, s) == 0:
        return S.Integer(0), modulus
    unit = S.cancel(scalar*c/common)
    return S.rem(S.invert(unit, modulus, s)*quotient, modulus, s), modulus


def gate(a, b, g, x, g1, p, w, h, k):
    tau, rho = S.Rational(k, h), S.Rational(w, p)
    rb = residue(a, b, -tau*(tau-1)/2*b*x*x, tau)
    rg = residue(a, g, w*(w+p-2)/S.Integer(2*p*p)*g*x*x-(w-1)/S.Integer(p)*a*x*g1, rho)
    if rb is None or rg is None:
        return False
    return zero(S.rem(rb[0]-rg[0], S.gcd(rb[1], rg[1]), s))


def square_controls():
    C = S.symbols("C")
    for e in (0, 2, 3):
        d, h, k, p, q, w = 3, 2, 3, 6, 9, 5
        a, b, g = s**(e*p), s**(e*q), s**(e*w)
        x = 0 if e == 0 else p*s**(e*p-2)
        y = 0 if e == 0 else S.binomial(p, 2)*s**(e*p-4)
        Z = -s/3+C if e == 0 else S.Rational(1, 3*(e-1))*s**(1-2*e)+C*s**(-e)
        g1 = S.cancel(g*Z+S.Rational(w,p)*g*x/a)
        b1, b2, g2 = raw_rows(d,h,k,a,b,g,x,y,g1,1,7*s**(e*d))
        assert all(polynomial(f) for f in (b1,b2,g1,g2))
        assert gate(a,b,g,x,g1,p,w,h,k)
        for lead, first, second, degree in ((a,x,y,p),(b,b1,b2,q),(g,g1,g2,w)):
            cap=s**4*second-(degree-1)*s**2*first+S.binomial(degree,2)*lead
            assert S.degree(S.cancel(cap),s)<=3*degree-2
        if e:
            old_weight_error=2*S.diff(a,s)*g2-2*S.diff(y,s)*g
            assert not zero(old_weight_error)
    print("PASS square e=0,2,3; arbitrary resonance C, A1=0, homogeneous C2; old-weight mutation fails")


def cubic_controls():
    R = (s-2)**3*(s-5)**3
    a,b,g=R**4,R**10,R**7
    Z=-4*(s-S.Rational(7,2))/(9*(s-2)**2*(s-5)**2)
    bad=8*S.div(a,s*s,s)[0]
    badg1=S.cancel(g*Z+S.Rational(7,4)*R**3*bad)
    assert not gate(a,b,g,bad,badg1,8,14,2,5)
    x=8*(s-2)**2*(s-5)**2*s**18
    g1=S.cancel(g*Z+S.Rational(7,4)*R**3*x)
    assert gate(a,b,g,x,g1,8,14,2,5)
    b1,b2,g2=raw_rows(4,2,5,a,b,g,x,0,g1,-4)
    assert all(polynomial(f) for f in (b1,b2,g2))
    cap=s**4*0-7*s*s*x+28*a
    assert S.degree(cap,s)==24 and S.LC(S.Poly(cap,s))==-28
    print("PASS reviewed cubic bad jet rejected; good J2 jet retained; A2=0 membership failure retained")


def quintic_controls():
    r=(s-2)**5*(s-5)
    a,b,g=r**6,r**4,r**3
    Z=(2*(s-2)+3)/(27*(s-2)**4)
    # Small polynomial H suffices to test the local gate, not membership.
    for H, accepted in ((S.Integer(1),False),(r,True)):
        x=12*r**3*H
        g1=S.cancel(6*H+g*Z)
        assert gate(a,b,g,x,g1,12,6,3,2)==accepted
    H=r
    x=12*r**3*H
    g1=S.cancel(6*H+g*Z)
    K=12+r*5
    y=24*H**2+r*r*K
    b1,b2,g2=raw_rows(4,3,2,a,b,g,x,y,g1,-2)
    assert all(polynomial(f) for f in (b1,b2,g2))
    assert zero(g2-(S.Rational(5,2)+5*r*Z))
    # Constant mutation preserves R2 but breaks the remaining congruence.
    assert not polynomial(primitive(a,g,x,g1,y+r*r,12,6))
    print("PASS quintic cancellation stratum retained; insufficient H and R2-preserving mutation rejected")


if __name__ == "__main__":
    abstract_identity()
    square_controls()
    cubic_controls()
    quintic_controls()
    print("LIMIT: finite controls do not test later power/J/H rows or endpoints")
