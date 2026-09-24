# Exact scoped oracle for the Hermite remainder construction.
# The universal statement is proved algebraically in proof.md; this run anchors
# it at the rational specialization A=r=1 and all three ordered partitions.
P.<u> = PolynomialRing(QQ)
K = P.fraction_field()
Rt.<t> = PolynomialRing(K)
A = K(1); rr = K(1); s = t
R = u^2-u*(rr^4+4*rr^2*s+2*s^2)+s^4
M = R^3
d = 2*s+rr^2
q0 = (u+s^2)/d
Q = q0 - R/(2*q0*d^2) - R^2/(8*q0^3*d^4)
assert (Q^2-u).numerator().quo_rem(M)[1] == 0
for m0,m1,mi in [(3,3,5),(2,3,6),(3,4,4)]:
    D = t^m0*(t-1)^m1
    x = Q*D
    num, den = Rt(x.numerator()), Rt(x.denominator())
    g, inv, _ = den.xgcd(M)
    assert g.degree() == 0
    N = Rt((num*(inv/g[0])).mod(M))
    assert N.degree() == 11
    assert (N - num*(inv/g[0])).quo_rem(M)[1] == 0
    assert N(0) != 0 and N(1) != 0
    # The quotient congruence above is the exact source-branch check.
    H = N.derivative()*D-N*D.derivative()
    fac = R^2*t^(m0-1)*(t-1)^(m1-1)
    G, rem = H.quo_rem(fac)
    assert rem == 0 and G.degree() == 4
print('A=r=1: exact Hermite cusp branch, degree-11 numerator, and')
print('three ordered pole partitions (335),(236),(344): PASS')
