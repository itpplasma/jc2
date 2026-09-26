# Build (10,15) joint-reflection member: x=X(t^2) deg5, y=t*Yp(t^2) deg7 (=H in proof.md notation)
R.<t> = PolynomialRing(QQ)
S.<s> = PolynomialRing(QQ)

# choose small integer coeffs, avoid obvious degeneracies
Xc = [1, -3, 0, 2, -1, 1]   # X(s) = sum Xc[i]*s^i, deg5 (index0..5)
Hc = [3, 1, -2, 0, 1, -1, 0, 1]  # H(s), deg7, H(0)=3 !=0

X = S(sum(Xc[i]*s^i for i in range(6)))
H = S(sum(Hc[i]*s^i for i in range(8)))
print("X =", X)
print("H =", H)
print("deg X, deg H:", X.degree(), H.degree())
print("H(0) =", H(0))
print("H squarefree:", H.is_squarefree())

Xp = X.derivative()
Hp = H.derivative()
roots = H.roots(QQbar, multiplicities=False)
print("num distinct roots of H:", len(roots))
bad = [r for r in roots if Xp(r)==0]
print("roots with X'(s_j)=0 (BAD):", bad)
badH = [r for r in roots if Hp(r)==0]
print("roots with H'(s_j)=0 (should be none, squarefree):", badH)
