#!/usr/bin/env python3
from math import gcd

assertions = 0

for mu in range(2, 18):
    for d in range(1, 9):
        for e in range(d + 1, 14):
            if gcd(d, e) != 1:
                continue
            for A in range(1, 14):
                chiP = mu - d*A
                chiQ = mu - e*A
                delta_inf = (e-d)*A
                Sigma = e*A
                C_rad = 2*Sigma - mu + 1
                LambdaP = d*A - mu + 1
                LambdaQ = e*A - mu + 1

                assert chiP - chiQ == delta_inf
                assertions += 1
                assert C_rad - delta_inf == (e+d)*A - mu + 1
                assertions += 1
                assert LambdaQ - LambdaP == delta_inf
                assertions += 1
                assert Sigma == e*A
                assertions += 1

                for m in range(1, 10):
                    assert m*(e-d) < m*e
                    assertions += 1

print(f"PASS: {assertions} common-infinity assertions")
