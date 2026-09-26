"""Exact generic t^7/t^8 elimination and fixed-control falsifier.

Run with a Python environment containing SymPy. The generic section treats
all coefficients through each tested order as algebraically independent.
"""
import sympy as sp

s, t = sp.symbols("s t")


def convolution_power(xs, degree, power):
    """Coefficient of t^degree in (sum xs[i] t^i)^power."""
    out = 0
    def add_tuple(prefix, slots, remaining):
        nonlocal out
        if slots == 1:
            if remaining >= 0:
                out += sp.prod(xs[i] for i in prefix + [remaining])
            return
        for i in range(remaining + 1):
            add_tuple(prefix + [i], slots - 1, remaining - i)
    add_tuple([], power, degree)
    return out


def generic_rows(n):
    a = sp.symbols(f"a0:{n+1}")
    b = sp.symbols(f"b0:{n+1}")
    da = sp.symbols(f"da0:{n+1}")
    db = sp.symbols(f"db0:{n+1}")
    g = convolution_power(b, n, 2) - convolution_power(a, n, 3)
    jac = sum((n - i) * da[i] * b[n - i] - i * a[i] * db[n - i]
              for i in range(n + 1))
    lower_g = sp.expand(g - (2*b[0]*b[n] - 3*a[0]**2*a[n]))
    lower_j = sp.expand(jac - n*(da[0]*b[n] - a[n]*db[0]))
    rprime = 2*b[0]*db[0] - 3*a[0]**2*da[0]
    matrix = sp.Matrix([[-3*a[0]**2, 2*b[0]],
                        [-n*db[0], n*da[0]]])
    det = matrix.det()
    assert sp.expand(det - n*rprime) == 0

    # Cramer's numerators for g=0 and J=0, with a_n,b_n as the unknowns.
    anum = sp.expand(2*b[0]*lower_j - n*da[0]*lower_g)
    bnum = sp.expand(3*a[0]**2*lower_j - n*db[0]*lower_g)
    assert sp.expand(matrix * sp.Matrix([anum, bnum])
                     - det*sp.Matrix([-lower_g, -lower_j])) == sp.zeros(2, 1)
    return lower_g, lower_j, anum, bnum, rprime


for order in (7, 8):
    generic_rows(order)

# Singular points are retained: if r'(s0)=0, compatibility at s0 requires
# both Cramer numerators to vanish there. If r' is a nonzero polynomial,
# polynomial solutions require exact divisibility by r', including all root
# multiplicities. No division is performed at a root of r'.

# Reconstruct the frozen d=4 control and verify its n=8 equations fail the
# divisibility condition even when both a8 and b8 are free.
u = sp.Rational(-10571456, 531441)
v = sp.Rational(-45371264, 3720087)
A = -s**13 + u*s + v
c = -3*s**2 + 2*s + 2
U = sp.cancel((-2*A + sp.Rational(2, 7)*(s + 1)*sp.diff(A, s))/c)
V = sp.cancel(U - sp.diff(A, s)/7)
rho = s**6*(s - 1)**2
chi = s + s**3*t
y = s**2*t
L = sp.expand(chi*sum((-y)**j for j in range(6)))
P = sp.expand(L + (A + s**13)*t**6 + U*t**7 + rho**2*t**8)
Q0 = sp.expand(L + 1 + t + (A + s**13)*t**6 + V*t**7 + rho**3*t**12)

def coeff(F, n):
    return sp.Poly(sp.expand(F), t).coeff_monomial(t**n)

# The same control passes the n=7 support cut. At n=7 its matrix is singular
# at the roots of c; exact divisibility, rather than pointwise division,
# supplies the polynomial coefficients U,V.
P6 = sp.expand(L + (A + s**13)*t**6)
Q6 = sp.expand(L + 1 + t + (A + s**13)*t**6)
lower_g7 = coeff(Q6**2 - P6**3, 7)
lower_j6 = coeff(sp.diff(P6, s)*sp.diff(Q6, t)
                  - sp.diff(P6, t)*sp.diff(Q6, s), 6)
a7_num = sp.expand(2*(s + 1)*lower_j6 - 7*lower_g7)
b7_num = sp.expand(3*s**2*lower_j6 - 7*lower_g7)
assert sp.rem(a7_num, c, domain=sp.QQ) == 0
assert sp.rem(b7_num, c, domain=sp.QQ) == 0
assert sp.cancel(a7_num/(7*c) - U) == 0
assert sp.cancel(b7_num/(7*c) - V) == 0

lower_g8 = coeff(Q0**2 - P**3, 8)
lower_j7 = coeff(sp.diff(P, s)*sp.diff(Q0, t)
                  - sp.diff(P, t)*sp.diff(Q0, s), 7)
# Here a0=s, b0=s+1, so a0'=b0'=1 and r'=c.
a8_num = sp.expand(2*(s + 1)*lower_j7 - 8*lower_g8)
b8_num = sp.expand(3*s**2*lower_j7 - 8*lower_g8)
rem_a = sp.rem(a8_num, c, domain=sp.QQ)
rem_b = sp.rem(b8_num, c, domain=sp.QQ)
assert rem_a != 0 and rem_b != 0
assert sp.gcd(rem_a, c) == 1 and sp.gcd(rem_b, c) == 1

print("generic t^7 and t^8 row determinants are n*r'")
print("generic polynomial-solvability conditions are r' | a_n numerator and r' | b_n numerator")
print("frozen-control n=7 numerators are divisible by r'; recovered degrees are", sp.degree(U, s), sp.degree(V, s))
print("frozen-control n=8 remainder(a8 numerator, r') =", rem_a)
print("frozen-control n=8 remainder(b8 numerator, r') =", rem_b)
print("each fixed-control numerator is nonzero at both roots of r'")
