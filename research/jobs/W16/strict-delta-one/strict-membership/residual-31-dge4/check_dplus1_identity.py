from fractions import Fraction


def mul(a, b, nmax):
    out = [Fraction(0) for _ in range(nmax + 1)]
    for i, x in enumerate(a[: nmax + 1]):
        for j, y in enumerate(b[: nmax + 1 - i]):
            out[i + j] += x * y
    return out


def power(a, n, nmax):
    out = [Fraction(1)] + [Fraction(0)] * nmax
    for _ in range(n):
        out = mul(out, a, nmax)
    return out


# Exact specialization: h=2,k=3,d=4; a=0,b=1,sigma=gamma=delta=eta=1;
# evaluate at s=2, so S=8, rho=64, p=8, q=12, D=18.
h, k, d = 2, 3, 4
p, q, D = d * h, d * k, d * (h + k) - 2
S, rho, delta, eta, sigma, Delta = 8, 64, 1, 1, 1, 1
A0, B0 = rho**h, rho**k
G0 = delta * rho ** (h * k - h - k) * S
Z = Fraction(eta, sigma * Delta * 2**2)
A1 = Fraction(A0, 2)
a1 = A1 / A0
w = d * (h * k - h - k) + 2
p = d * h
G1 = G0 * (Fraction(w, p) * a1 + Z)
nmax = D + 1

# A(z)=A0+A1*z. Define B(z) recursively as the formal square root of
# A(z)^3 + z^D*(G0+G1*z), using exact Fractions.
A = [Fraction(A0), A1] + [Fraction(0)] * (nmax - 1)
target = power(A, k, nmax)
target[D] += G0
target[D + 1] += G1
B = [Fraction(0)] * (nmax + 1)
B[0] = Fraction(B0)
for n in range(1, nmax + 1):
    known = sum(B[i] * B[n - i] for i in range(1, n))
    B[n] = (target[n] - known) / (2 * B[0])

# Independent oracle: directly convolve A,B and their formal derivatives.
Az = [Fraction(i) * A[i] for i in range(1, nmax + 1)]
Bz = [Fraction(i) * B[i] for i in range(1, nmax + 1)]
direct_F = [x - y for x, y in zip(power(B, h, nmax), power(A, k, nmax))]
assert direct_F[D] == G0 and direct_F[D + 1] == G1
ABz = mul(A, Bz, nmax)
BAz = mul(B, Az, nmax)
N = [h * ABz[i] - k * BAz[i] for i in range(nmax + 1)]

L = h * k - h - k
w = d * L + 2
expected_n0 = D * delta * S
expected_n1 = delta * S * ((D + 1) * Z + Fraction(D, p) * a1)
assert N[D - 1] == expected_n0
assert N[D] == expected_n1
assert all(N[i] == 0 for i in range(D - 1))

print(f"D={D}; p={p}; q={q}; D+1={D+1}")
print(f"N[z^(D-1)]={N[D-1]} (formula {expected_n0})")
print(f"N[z^D]={N[D]} (formula {expected_n1})")
print(f"formal B coefficient at q+1={B[q+1]}")
print(f"formal B coefficient at D={B[D]}; actual support ends at q={q}")
