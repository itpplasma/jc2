# Brute force over F_2 of the reduced equation (R) of attempt.md, Proposition 4:
#   Kb^2 + Kb + lam*t = t*be^2*(Kb_even + 1) + t^2*be^3*be_even,   Kb(0)=1, be(0)=0, be != 0.
# Polynomials over F_2 are Python integers (bit j = coefficient of t^j).  Claim (Proposition 5):
# lam = 0 and either be is odd and Kb = 1, or be = e + t*e^3 with e even, e != 0, and Kb = 1 + t^2*e^4.
import sys
def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
EVEN = sum(1 << j for j in range(0, 200, 2))
def lhs(K, lam): return mul(K, K) ^ K ^ (2 if lam else 0)
def rhs(K, be):
    b2 = mul(be, be); return mul(2, mul(b2, (K & EVEN) ^ 1)) ^ mul(4, mul(mul(b2, be), be & EVEN))
NB, NK = int(sys.argv[1]), int(sys.argv[2])          # deg be <= NB, deg Kb <= NK
found = []; bad = 0
for be in range(2, 1 << (NB + 1), 2):
    for lam in (0, 1):
        for K in range(1, 1 << (NK + 1), 2):
            if lhs(K, lam) == rhs(K, be):
                e = be & EVEN; o = be ^ e
                s1 = (e == 0 and K == 1)
                s2 = (e != 0 and o == mul(2, mul(e, mul(e, e))) and K == 1 ^ mul(4, mul(mul(e, e), mul(e, e))))
                found.append((be, lam, K, 'S1' if s1 else 'S2' if s2 else '??'))
                if lam or not (s1 or s2): bad += 1
print('deg be <= %d, deg K <= %d: %d solutions; lam=1 or outside (S1),(S2): %d' % (NB, NK, len(found), bad))
print('  S1: %d   S2: %d' % (sum(f[3] == 'S1' for f in found), sum(f[3] == 'S2' for f in found)))
for f in found:
    if f[3] == 'S2': print('  S2 example: be = %s, K = %s' % (bin(f[0]), bin(f[2])))
# first-order consistency example for (III) alone at norm(U) = 2 (attempt.md, section 5):
K = 0b10000010111; U = (1 << 3) | (1 << 5) | (1 << 15); U1 = 1 << 5      # K=1+t+t^2+t^4+t^10, U=t^3+t^5+t^15, U_1 = t^5
print('example Kb^2+Kb+t = Ub*(part of Ub with exponents = 1 mod 4):', mul(K, K) ^ K ^ 2 == mul(U, U1))
