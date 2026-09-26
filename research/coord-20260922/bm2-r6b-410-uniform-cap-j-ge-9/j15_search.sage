# Search for (4,10) polynomial curves with an element of t-degree 5 in C[p,q]
# (approximate square root of degree 20-j=5, i.e. level j=15).
# Unknowns: p = t^4 + b2 t^2 + b1 t (b1=1 or b1=0 branch), S = t^10 + sum s_i t^i.
# Condition: S^2 in C[p]_{<=5} + V_5 (p-adic digits rho_k const for k>=2, deg rho_1<=1).
import sys
branch = int(sys.argv[1]) if len(sys.argv) > 1 else 1
R = PolynomialRing(QQ, ['b2'] + ['s%d' % i for i in range(10)])
b2 = R.gen(0); s = R.gens()[1:]
T = PolynomialRing(R, 't'); t = T.gen()
b1 = R(branch)
p = t^4 + b2*t^2 + b1*t
S = t^10 + sum(s[i]*t^i for i in range(10))
F = S^2
digits = []
for k in range(6):
    F, rho = F.quo_rem(p)
    digits.append(rho)
assert F == 0
eqs = []
for k in range(2, 6):
    eqs += [digits[k][i] for i in (1, 2, 3)]
eqs += [digits[1][i] for i in (2, 3)]
I = R.ideal(eqs)
print("branch b1=", branch, " dim:", I.dimension())
for b2v in [0, 1, -1, 2]:
    J = I + R.ideal([b2 - b2v])
    if J.dimension() != 0:
        print("b2=", b2v, "dim", J.dimension()); continue
    V = J.variety(QQ)
    print("b2=", b2v, "deg", J.vector_space_dimension(), "rational pts", len(V))
    for P in V[:3]:
        Sv = S.map_coefficients(lambda c: c.subs(P))
        pv = p.map_coefficients(lambda c: c.subs(P))
        F = Sv^2; dg = []
        for k in range(6):
            F, rho = F.quo_rem(pv); dg.append(rho)
        g = dg[0] + (dg[1] - dg[1][0])*pv  # degree<=5 part
        print("   S=", Sv, " | g deg", g.degree(), "g=", g)
