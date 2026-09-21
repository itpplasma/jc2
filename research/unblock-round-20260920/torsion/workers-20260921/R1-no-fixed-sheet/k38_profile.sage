# k38_profile.sage : exact singularity profile of the normalized (3,8) member via the Jacobian ideal
S.<t> = QQ[]
p = 4*t^3 - 3*t; q = 16*t^8 - 32*t^7 + 8*t^5 + 14*t^4 - 8*t^2 + t
T.<tt,x,y> = QQ[]
Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]
F = R(Fxy(0, X, Y))
print("deg F =", F.degree(), " squarefree:", F.is_squarefree(), " irreducible:", len(F.factor()) == 1)
J = R.ideal([F, F.derivative(X), F.derivative(Y)])
print("Tjurina total =", J.vector_space_dimension())
for Q in J.primary_decomposition():
    pts = Q.radical().variety(QQbar)
    print("  primary component: Tjurina", Q.vector_space_dimension(), " points", len(pts), " sample", pts[0] if pts else None)
# unibranch types: parameters t = +-1/2 ; local Tjurina 2 = A_2, 8 = A_8 (for A_k singularities Milnor = Tjurina = k)
for t0 in [QQ(1)/2, QQ(-1)/2]:
    print("  bad point t0 =", t0, " image", (p(t0), q(t0)))
