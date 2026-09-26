"""Independent bounded arithmetic replay of the source/Jacobian coefficient map."""
from collections import defaultdict

BOUND = 8
monomials = [
    (i, j, 3*j - 2*i, i - j)
    for i in range(BOUND + 1)
    for j in range(BOUND + 1)
]
checked = 0
for n in range(2*BOUND + 1):
    for M in range(-2*BOUND - 1, 2*BOUND):
        checked += 1
        transformed = 0
        direct = defaultdict(int)
        for i, j, k, m in monomials:
            for ip, jp, kp, mp in monomials:
                if k + kp == n and m + mp - 1 == M:
                    transformed += k*mp - kp*m
                    direct[i + ip - 1, j + jp - 1] += i*jp - j*ip
        I, J = n + 3*(M + 1), n + 2*(M + 1)
        expected = -direct[I - 1, J - 1] if I > 0 and J > 0 else 0
        assert transformed == expected, (n, M, transformed, expected)
print(f"PASS: {checked} coefficient indices; 0<=i,j<={BOUND}.")
