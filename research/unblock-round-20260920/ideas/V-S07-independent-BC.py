import random, sympy as sp
from sympy import symbols
u,v = symbols('u v'); random.seed(7)
print("=== B: deg S_F = M*s re-derived from CHAU04-C1 implicit normal form (not from CHAU04-T1) ===")
print(" r  s  M | deg R_0   M*s  agree   (max total degree of the allowed lower terms)")
for (r,s) in [(2,3),(3,5),(2,5),(3,4),(3,8),(2,7)]:
    for M in [1,2,3]:
        A,B,C = 2,3,5
        top = C*(A**s*u**s - B**r*v**r)**M
        low = 0; maxlow = -1
        for i in range(0, M*s+3):
            for j in range(0, M*r+3):
                if i*r + j*s < M*r*s:
                    maxlow = max(maxlow, i+j)
                    if random.random() < 0.35:
                        low += random.randint(1,4)*u**i*v**j
        R0 = sp.expand(top + low)
        d = sp.Poly(R0, u, v).total_degree()
        print(f" {r:2d} {s:2d} {M:2d} | {d:7d} {M*s:5d}  {'OK' if d==M*s else 'MISMATCH'}     maxlow={maxlow}  (<{M*s})")
print()
print("=== C: integer equivalence  s*M' <= (K^2 r s - mu)/(K r)   <==>   mu <= K r s (K - M') ===")
bad=0; n=0
for K in range(2,60):
    for r in range(1,8):
        for s in range(r+1,12):
            if sp.gcd(r,s)!=1: continue
            for Mp in range(1,K+3):
                for mu in [1,2,3,K,K*r*s,K*r*s*(K-Mp) if K>Mp else 1, K*K*r*s]:
                    if mu<1: continue
                    n+=1
                    lhs = sp.Rational(s*Mp) <= sp.Rational(K*K*r*s - mu, K*r)
                    rhs = mu <= K*r*s*(K-Mp)
                    if lhs != rhs: bad+=1
print(f"  {n} integer instances, disagreements: {bad}")
print()
print("=== C2: does mu>=1 + Jelonek-substitution force M' <= K-1 ? (search for a counterexample) ===")
viol=0
for K in range(2,80):
    for r in range(1,8):
        for s in range(r+1,12):
            if sp.gcd(r,s)!=1: continue
            for Mp in range(1,3*K):
                for mu in range(1,4):
                    if mu <= K*r*s*(K-Mp) and Mp > K-1: viol+=1
print(f"  (M' > K-1 while mu <= K r s (K-M') and mu>=1) instances: {viol}")
print()
print("=== C3: hand table, max mu = K r s (K-1) vs Bezout K^2 r s ===")
for (K,r,s) in [(36,2,3),(16,3,8),(25,2,5),(20,5,7)]:
    print(f"  (K,r,s)=({K},{r},{s}): degP={K*r} degQ={K*s} Bezout={K*K*r*s} KrsK1={K*r*s*(K-1)} "
          f"ratio={sp.Rational(K*r*s*(K-1), K*K*r*s)} degQ-s={K*s-s} s(K-1)={s*(K-1)}")
