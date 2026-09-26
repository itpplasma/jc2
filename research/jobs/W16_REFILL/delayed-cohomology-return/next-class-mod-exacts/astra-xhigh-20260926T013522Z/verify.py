"""Bounded exact oracles for the all-order theorem's algebra and hostile control.

Run: timeout 120s python3 verify.py
The proof for every degree and coefficient is in result.md, not in these samples.
"""
import sympy as S

s, t, u, c, v, x = S.symbols("s t u c v x")
a, kappa = S.symbols("a kappa", nonzero=True)

def jac(P, Q):
    return S.factor(S.diff(P, s)*S.diff(Q, t)-S.diff(P, t)*S.diff(Q, s))

for d in (4, 5, 7):
    R = s**(d+1)*(s-1)**(d-1)
    H = d*s*(s-1)
    U = R*t**d
    P = U**2+a
    Q0 = U**3+S.Rational(3, 2)*a*U
    C = -kappa*H/(2*d*R**2*t**(2*d-1))
    Q = Q0+C
    assert jac(P, Q) == kappa
    assert jac(P, Q0) == 0
    assert jac(P, Q0-C) == -kappa  # deliberately wrong forcing sign
    assert S.factor(S.diff(H, s)-S.diff(R, s)*H/(d*R)-1) == 0
    assert S.factor(S.diff(2*H, s)-S.diff(R, s)*2*H/(d*R)-1) == 1
    W = (-S.Rational(3, 4)*a*a*U**2-a**3
         -kappa*H*R*t**(d+1)/d
         -S.Rational(3, 2)*a*kappa*H*t**(1-d)/(d*R)
         +kappa*kappa*H*H*t**(2-4*d)/(4*d*d*R**4))
    assert S.factor(Q**2-P**3-W) == 0
    Uchart = (1-u)**(d-1)*(u*c-1)**d
    assert S.cancel(U.subs({s: 1/u, t: u*u*(u*c-1)})-Uchart) == 0
    Cchart = -kappa*S.Rational(1, 2)*(1-u)**(3-2*d)*(u*c-1)**(1-2*d)
    assert S.cancel(C.subs({s: 1/u, t: u*u*(u*c-1)})-Cchart) == 0
    assert Cchart.subs(u, 0) == kappa/2
    # Verify the primitive on the actual rational Kummer parameter.
    sv = 1/(1-v**d)
    Tv = sv**2*v**(d-1)
    assert S.cancel(Tv**d-R.subs(s, sv)) == 0
    assert S.cancel(S.diff(H.subs(s, sv)/Tv, v)-S.diff(sv, v)/Tv) == 0
    # Independent negative test: the reviewed A1=0,A2=A0 slice.
    residue = S.residue(Tv*S.diff(sv, v), v, 1)
    assert residue == S.Rational(d*d-1, 6*d**3) and residue != 0
    # Closed inverse, independent of coefficient recurrence, and master identity.
    # Set T=1 and H/T=M with dM/ds=1/T=1 in this identity oracle.
    inv_t = (1-a*x**(2*d))**S.Rational(1, 2*d)/x
    F_s = (-kappa*x**(5*d-1)/(2*d)
           *(1-a*x**(2*d))**S.Rational(1-2*d, 2*d))
    rhs = kappa*x**(5*d+1)*S.diff(inv_t, x)/(2*d)
    assert S.simplify(F_s-rhs) == 0
    print(f"d={d}: direct full J, power, chart, primitive, residue, inverse PASS")

# Check Lagrange extraction through L2 using its defining inverse equation.
aa, bb, cc, pp = S.symbols("aa bb cc pp", nonzero=True)
L1 = (pp-1)*aa**2/(2*pp**2)-bb/pp
L2 = -(cc+(2/pp-1)*aa*bb+(2/pp-1)*(2/pp-2)*aa**3/6)/pp
tau = 1-aa*x/pp+L1*x*x+L2*x**3
zz = S.series(x/tau, x, 0, 4).removeO()
inverse_residual = S.series(tau**pp*(1+aa*zz+bb*zz**2+cc*zz**3), x, 0, 4).removeO()-1
assert S.simplify(S.expand(inverse_residual)) == 0
print("symbolic inverse through L2; wrong forcing and primitive controls PASS")
