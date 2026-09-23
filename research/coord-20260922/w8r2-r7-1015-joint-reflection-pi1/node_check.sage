p = 32003
Fp = GF(p)
S.<s1,s2> = PolynomialRing(Fp)
Xc = [1, -3, 0, 2, -1, 1]
Hc = [3, 1, -2, 0, 1, -1, 0, 1]
def X(v): return sum(Fp(Xc[i])*v^i for i in range(6))
def H(v): return sum(Fp(Hc[i])*v^i for i in range(8))

# L(s) = (X(s), s*H(s)^2). Check injectivity of L: solve X(s1)-X(s2)=0, s1H(s1)^2-s2H(s2)^2=0, s1!=s2
F1 = X(s1) - X(s2)
F2 = s1*H(s1)^2 - s2*H(s2)^2
# remove diagonal s1=s2 factor
R1.<s> = PolynomialRing(Fp)
diag_check = (F1.resultant(F2, s2))  # poly in s1, should be divisible by (s1-s2)-type only after removing diagonal properly
# better: work in bivariate, factor out (s1-s2)
Rs1s2.<a,b> = PolynomialRing(Fp)
f1 = Rs1s2(F1); f2 = Rs1s2(F2)
g = gcd(f1,f2)  # common component - if includes (a-b) only, fine
print("gcd(F1,F2) =", g)
q1 = f1 // (a-b) if (a-b).divides(f1) else f1
q2 = f2 // (a-b) if (a-b).divides(f2) else f2
res = q1.resultant(q2, b)
print("res parent:", res.parent())
print("res is zero:", res.is_zero())
if not res.is_zero():
    print("deg residual resultant:", res.degree())
    print(res.factor())
