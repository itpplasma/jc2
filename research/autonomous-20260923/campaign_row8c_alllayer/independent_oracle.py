#!/usr/bin/env python3
"""Direct coefficient-matching reversion; independent of Lagrange extraction."""
import sympy as s

w = s.symbols("w")
B = 1 + w**3
u = B * w**2
K0 = s.Rational(29, 729)
L0 = s.Rational(15883, 839808)
M0 = s.Rational(-69853933, 2754990144)
lam = s.Rational(2087716639, 66119763456)
mu = s.Rational(9826767545, 352638738432)
nu1 = s.Rational(55873793751037, 1301435304104448)
h = -(B + 3) / 2
p = {
    1: h / (B**3 * (B - 1)),
    2: 1 / (B**4 * (B - 1)**2),
    3: K0 / (B**4 * (B - 1)**2),
    4: -L0 / (B**5 * (B - 1)**2),
    5: M0 / (B**4 * (B - 1)**3),
    6: lam / (B**5 * (B - 1)**3),
    7: (mu + nu1 * B**2) / (B**6 * (B - 1)**4),
    9: -1 / (B**7 * (B - 1)**4),
}

N = 10
# First build g(T)=phi(T)^(-1/6) by a power-series recurrence.
beta = s.Rational(-1, 6)
g = [s.Integer(1)]
for q in range(1, N):
    term = sum(((beta + 1) * j - q) * p[j] * g[q - j] for j in p if j <= q)
    g.append(s.cancel(term / q))


def mul(a, b):
    out = [s.Integer(0)] * min(N + 1, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < len(out) and x != 0 and y != 0:
                out[i + j] += x * y
    return [s.cancel(x) for x in out]


# Solve s=t/u*phi(t)^(-1/6) as s=tau*g(u*tau), t=u*tau.
tau = [s.Integer(0), s.Integer(1)]
for n in range(2, N + 1):
    tau += [s.Integer(0)] * (N + 1 - len(tau))
    power = [s.Integer(1)]
    total = s.Integer(0)
    for exponent in range(1, n + 1):
        power = mul(power, tau)
        j = exponent - 1
        if j >= 1 and j < len(g):
            total += g[j] * u**j * power[n]
    tau[n] = s.cancel(-total)

for n in (8, 9, 10):
    v_n = s.cancel(u * tau[n])
    omega = s.cancel(v_n * 3 * w**2 / B)
    r_minus_one = s.factor(s.residue(omega, w, -1))
    r_zero = s.factor(s.residue(omega, w, 0))
    assert r_minus_one == 0 and r_zero == 0, (n, r_minus_one, r_zero)
    print(f"direct reversion GI{n}: residues at w=-1,0 are (0,0)")

# Independently replay the unrepaired GI8 residue by changing only p6 to zero.
p_base = dict(p)
p_base[6] = 0
# Directly invert only through n=8 with the same convolution algorithm.
gb = [s.Integer(1)]
for q in range(1, 8):
    term = sum(((beta + 1) * j - q) * p_base[j] * gb[q - j] for j in p_base if j <= q)
    gb.append(s.cancel(term / q))
tau_b = [s.Integer(0), s.Integer(1)]
for n in range(2, 9):
    tau_b += [s.Integer(0)] * (9 - len(tau_b))
    power = [s.Integer(1)]
    total = s.Integer(0)
    for exponent in range(1, n + 1):
        power = mul(power, tau_b)
        j = exponent - 1
        if j >= 1 and j < len(gb):
            total += gb[j] * u**j * power[n]
    tau_b[n] = s.cancel(-total)
v8_base = s.cancel(u * tau_b[8])
omega8_base = s.cancel(v8_base * 3 * w**2 / B)
expected = s.Rational(2087716639, 793437161472)
assert s.factor(s.residue(omega8_base, w, -1)) == expected
print("direct reversion unrepaired GI8 residue at w=-1:", expected)
