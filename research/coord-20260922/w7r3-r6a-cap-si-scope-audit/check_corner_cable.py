r"""CAP-SI corner checks: exact rational truncated power series (<5 s).
(1) Actual ends: A0(u) := u^n1 * P|Mbar with Q = u^-n2 (adapter s.5 corner).
    j := first exponent of A0 not divisible by m'. Independent route: beta :=
    second characteristic exponent of q as a series in z = p^(1/n1) (02-result s.1).
    Check j == n2 - beta.
(2) Lemma A' separation: A_t = (1-t)A0 + t(A0(0) + a_j u^j); for zeta in mu_m' \ {1}
    A_t(zeta u) - A_t(u) = a_j (zeta^j - 1) u^j + O(u^(j+1)) for every t (checked on
    coefficients: all exponents < j of A0 are divisible by m', so they cancel).
(3) Symbolic identity: Bridge-B (2.2)+(1.3) shift m a - w_Q - n1 equals beta - n2 = -j.
"""
from fractions import Fraction as F
import sympy as sp
N = 14

def mul(a, b):
    c = [F(0)] * N
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b[:N - i]):
                c[i + k] += x * y
    return c

def rpow(a, e):  # a[0] == 1, rational exponent e
    x = [F(0)] + a[1:]
    out = [F(0)] * N; out[0] = F(1)
    term = [F(1)] + [F(0)] * (N - 1); coef = F(1)
    for k in range(1, N):
        coef = coef * (e - k + 1) / k
        term = mul(term, x)
        out = [o + coef * tt for o, tt in zip(out, term)]
    return out

def compose(a, b):  # a(b(x)), b[0] == 0
    out = [F(0)] * N; pw = [F(1)] + [F(0)] * (N - 1)
    for k in range(N):
        out = [o + a[k] * q for o, q in zip(out, pw)]
        pw = mul(pw, b)
    return out

def revert(a):  # a = x + ..., return b with a(b(x)) = x
    b = [F(0), F(1)] + [F(0)] * (N - 2)
    for _ in range(N):
        ab = compose(a, b)
        b = [bi - (abi - (1 if i == 1 else 0)) for i, (bi, abi) in enumerate(zip(b, ab))]
    return b

def rev_poly(coeffs, n):  # poly(t) with coeffs {deg: c}, monic degree n -> t^-n*poly as series in s=1/t
    a = [F(0)] * N
    for d, c in coeffs.items():
        if 0 <= n - d < N: a[n - d] += F(c)
    return a

def analyse(name, p, q, n1, n2, m):
    ps, qs = rev_poly(p, n1), rev_poly(q, n2)
    # u = s * qs^(-1/n2); ratio u/s = qs^(-1/n2)
    ratio_u = rpow(qs, F(-1, n2)); useries = [F(0)] + ratio_u[:N - 1]
    s_of_u = revert(useries)
    # A0 = (u/s)^n1 * ps(s) evaluated at s = s(u)
    A0 = mul(compose(rpow(ratio_u, F(n1)), s_of_u), compose(ps, s_of_u))
    j = next(k for k in range(N) if A0[k] and k % m)
    # beta: w = s * ps^(1/n1), s(w), then (w/s)^n2 * qs(s)
    ratio_w = rpow(ps, F(-1, n1)); wseries = [F(0)] + ratio_w[:N - 1]  # w=1/z=s*ps^(-1/n1)
    s_of_w = revert(wseries)
    qz = mul(compose(rpow(ratio_w, F(n2)), s_of_w), compose(qs, s_of_w))
    kk = next(k for k in range(N) if qz[k] and k % m)
    beta = n2 - kk
    lower_div = all(A0[k] == 0 or k % m == 0 for k in range(j))
    r_, s_c = n1 // m, n2 // m
    print(f"{name}: A0(0)={A0[0]}, j={j}, a_j={A0[j]}, beta={beta}, cable C_({m},{m*r_*s_c-j})(T({r_},{s_c})), "
          f"j==n2-beta: {j == n2 - beta}, exps<j divisible by m': {lower_div}")

analyse("C/280 p=t^4+t, q=t^6+3/2t^3", {4: 1, 1: 1}, {6: 1, 3: F(3, 2)}, 4, 6, 2)
analyse("generic p=t^4+t, q=t^6+t^5", {4: 1, 1: 1}, {6: 1, 5: 1}, 4, 6, 2)
analyse("p=t^4+2t^3+t, q=t^6+t", {4: 1, 3: 2, 1: 1}, {6: 1, 1: 1}, 4, 6, 2)
analyse("ad hoc (4,10) p=t^4+4t, q=t^10+3t^7", {4: 1, 1: 4}, {10: 1, 7: 3}, 4, 10, 2)

mm, r, s, be = sp.symbols('m r s beta')
n1s, n2s = mm * r, mm * s
a = mm * s * (r - 1) + be
wQ = (n2s - mm) * n1s + (mm - 1) * (be + n1s - n2s)
print("identity m*a - w_Q - n1 - (beta - n2) =", sp.expand(mm * a - wQ - n1s - (be - n2s)))
e, b = sp.symbols('e b')
k = e * b + n1s + n2s - 1; j = n2s - be
B = mm * a - (mm * (r - 1) * (s - 1) + (mm - 1) * (a - 1))
print("identity a - (m r s - j) =", sp.expand(a - (mm * r * s - j)))
print("identity (k - j) - (e b + B) =", sp.expand((k - j) - (e * b + B)))
