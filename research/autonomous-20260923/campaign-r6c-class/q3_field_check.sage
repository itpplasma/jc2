R.<a> = QQ[]
f = a^6 - QQ(113480)/1971*a^5 + QQ(73045600)/53217*a^4 \
    - QQ(307424000)/17739*a^3 + QQ(2166400000)/17739*a^2 \
    - QQ(24217600000)/53217*a + QQ(12416000000)/17739
print("Q3 irreducible:", f.is_irreducible())
roots = f.roots(AA, multiplicities=False)
print("Q3 real roots:", roots)
isolated = [r for r in roots if 6.48 < r < 6.49]
print("unique root in (6.48,6.49):", len(isolated) == 1)
print("protected coefficient nu_1:", 112-12*isolated[0])
print("nu_1 nonzero at every conjugate:", f(QQ(28)/3) != 0)
S.<A,T> = QQ[]
P = T^4 + 4*T
Q = T^14 + 14*T^11 + 70*T^8 + 140*T^5 + (140-6*A)*T^2 \
    - (3*A/10)*(T^10 + 10*T^7 + 30*T^4 + 20*T) \
    + A*(T^6 + 6*T^3 + 6)
print("gcd(p',q') in Q[a,t]:", gcd(P.derivative(T),Q.derivative(T)))
