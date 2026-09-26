# Sage engine (independent code path): random-rational specialisations for A/B, power series for C,
# elimination ideals for D.  Run: timeout 120 sage check_sage.sage
set_random_seed(20260923)
out = []
R.<f,u> = QQ[]
for trial in range(5):
    eta = QQ.random_element(num_bound=9, den_bound=5)
    while eta == 0: eta = QQ.random_element(num_bound=9, den_bound=5)
    P = u^2 + sum(QQ.random_element()*f^i*u^j for i in range(1,4) for j in range(6))
    Q = u^3 + eta*u + sum(QQ.random_element()*f^i*u^j for i in range(1,4) for j in range(6))
    G = Q^2 - P*(P+eta)^2
    H, r = G.quo_rem(f)
    J = P.derivative(f)*Q.derivative(u) - P.derivative(u)*Q.derivative(f)
    ok = (r == 0) and (H.subs(f=0) == -(u^2+eta)*J.subs(f=0))
    out.append(('A random trial %d: f|G and H(0,u)=-(u^2+eta)J(0,u)' % trial, ok))
# B: tangent of B+ solved by linear algebra over a number field, random Pf,Qf
Zx.<xx> = QQ[]
K.<s> = NumberField(xx^2 + 3)          # u+ = s, eta = -s^2 = 3
up = s; eta = -up^2
for trial in range(3):
    Pf = QQ.random_element(); Qf = QQ.random_element()
    M = matrix(K, [[Pf, 2*up], [Qf, 3*up^2+eta]])
    kap = M.det()
    if kap == 0: continue
    ab = M.solve_right(vector(K, [-2*up, 3*up^2+eta]))
    out.append(('B trial %d: f-component of B+ tangent = 8 u+ eta/kappa' % trial, ab[0] == 8*up*eta/kap))
# C: power series control
S.<F> = PowerSeriesRing(QQ, default_prec=16)
c = -(2/3)*(1+3*F).sqrt()
out.append(('C0 c^2=4/9+4f/3', (c^2 - 4/9 - 4/3*F).valuation() >= 16))
T.<U> = S[]
Pc = U^2 + c; Qc = U^3 + (3/2)*c*U
d = lambda p: T([a.derivative() for a in p.list()])
Jc = d(Pc)*Qc.derivative() - Pc.derivative()*d(Qc)
out.append(('C1 J=1 to precision 15', all((a - (1 if i == 0 else 0)).valuation() >= 15 for i, a in enumerate(Jc.list()))))
# C2/C3 in (c,u): W(z,w)=(z^3+w z, w) with (z,w)=(u,-3(c+u^2))
A.<cc,uu> = QQ[]
Pcu = uu^2 + cc; Qcu = uu^3 + (3/2)*cc*uu
W1 = uu^3 + (-3*(cc+uu^2))*uu; W2 = -3*(cc+uu^2)
Jcu = Pcu.derivative(cc)*Qcu.derivative(uu) - Pcu.derivative(uu)*Qcu.derivative(cc)
out.append(('C2 P=-W2/3,Q=-W1/2', Pcu == -W2/3 and Qcu == -W1/2))
out.append(('C3 J_(c,u)=(3/2)c', Jcu == (3/2)*cc))
# D: elimination: points (c,u,t) with G(c,u)=G(c0,t), u!=t
B.<c1,u1,t1,z1> = QQ[]
c0 = -2/3
X = u1^2 + c1 - (t1^2 + c0); Y = u1^3 + (3/2)*c1*u1 - (t1^3 + (3/2)*c0*t1)
I = B.ideal([X, Y, z1*(u1 - t1) - 1])
E = I.elimination_ideal([c1, z1])
out.append(('D0 second component in (u,t): (u-t)(u+2t)+2', E == B.ideal([(u1-t1)*(u1+2*t1)+2])))
N = B.ideal([X, Y, z1*(u1 - t1) - 1, t1^2 - 1])
pts = set((p[c1], p[u1], p[t1]) for p in N.variety())
out.append(('D1 node preimages on C\' (c,u,t)', pts == {(c0,-1,1),(1/3,0,1),(c0,1,-1),(1/3,0,-1)}))
Rm = B.ideal([X, Y, z1*(u1 - t1) - 1, (2*u1 + t1)])   # d/du of (u-t)(u+2t)=2u+t
out.append(('D2 ramification of t on C\' lies on c=0', all(p[c1] == 0 for p in Rm.variety(QQbar)) and len(Rm.variety(QQbar)) == 2))
# S: u-graded skeleton, generic polynomial a,b,e of degree 4 in f
Cs = PolynomialRing(QQ, ['a%d' % i for i in range(5)] + ['b%d' % i for i in range(5)] + ['e%d' % i for i in range(5)] + ['f', 'u'])
g = Cs.gens(); fS, uS = g[-2], g[-1]
aS = sum(g[i]*fS^i for i in range(5)); bS = sum(g[5+i]*fS^i for i in range(5)); eS = sum(g[10+i]*fS^i for i in range(5))
PS = uS^2 + aS; QS = uS^3 + bS*uS + eS
JS = PS.derivative(fS)*QS.derivative(uS) - PS.derivative(uS)*QS.derivative(fS)
out.append(("S J=(3a'-2b')u^2-2e'u+a'b", JS == (3*aS.derivative(fS) - 2*bS.derivative(fS))*uS^2 - 2*eS.derivative(fS)*uS + aS.derivative(fS)*bS))
for name, ok in out:
    print(('PASS ' if ok else 'FAIL ') + name)
