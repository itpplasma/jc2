"""Exact checks for w4r1 keller-orbifold-bmy (sympy). Run: timeout 120 python3 check_bmy_bookkeeping.py"""
import sympy as sp
a, mu, d, TT, TG, GG, J, eG, c = sp.symbols('a mu d TT TG GG J eG c')
ok = True
# (1) square identity: (pi^*T_a + (1-a)Zsum)^2 with projection formula, Zsum^2=(mu-d)GG-J
lhs = mu*TT + 2*(1-a)*(mu-d)*TG + (1-a)**2*((mu-d)*GG - J)
T1sq = TT + 2*(1-a)*TG + (1-a)**2*GG            # (T_a+(1-a)G)^2 = T_1^2
rhs = d*TT + (mu-d)*T1sq - (1-a)**2*J
ok &= sp.simplify(lhs - rhs) == 0
# (2) Euler bookkeeping (iii) vs mixture form, for profile with points p=1..3 (r_p, n_p, e_p symbolic)
r = sp.symbols('r1:4'); n = sp.symbols('n1:4'); e = sp.symbols('e1:4')
R = sum(r); P = 3
eGam = 1 - sum(ri-1 for ri in r)                  # chi(Gamma), Gamma~ = A^1
tgt = (1-eGam) + (1-a)*(eGam-P) + sum(e)          # e_orb target
eSig = c - mu*(1-eGam)                            # chi(Sigma) from chi(source)=c
src = mu*(1-eGam) + (1-a)*(eSig - sum(n)) + sum(ni*ei for ni,ei in zip(n,e))
iii = mu*tgt - (1-a)*(mu-c) + sum((mu-ni)*((1-a)-ei) for ni,ei in zip(n,e))
ok &= sp.expand(src - iii) == 0
# mixture form needs Theorem Sigma: sum(n_p) = d - c + mu*sum(r-1)... general: sum[mu-n_p-r_p(mu-d)] = d - c
sig = sp.solve(sp.Eq(sum(mu-ni-ri*(mu-d) for ni,ri in zip(n,r)), d - c), n[0])[0]
mix = d*tgt + (mu-d)*(1-eGam) + sum((ni-d)*ei for ni,ei in zip(n,e))
ok &= sp.expand((src - mix).subs(n[0], sig).subs(c, 1)) == 0
print('identities', ok)
# (3) fold cusp control W=(z^3+wz,w): discriminant pullback and escape intersection
z, w, u, t = sp.symbols('z w u t')
disc = 4*w**3 + 27*u**2
pb = sp.factor(disc.subs(u, z**3 + w*z)); print('pi^*Gamma =', pb)
ok &= sp.expand(pb - (w + 3*z**2)**2*(4*w + 3*z**2)) == 0
# local intersection J at origin of Z={w=-3z^2} and Sigma={4w+3z^2=0}: resultant order in z
res = sp.resultant(w + 3*z**2, 4*w + 3*z**2, w); print('resultant', sp.factor(res))
ok &= sp.Poly(res, z).degree() == 2 and res.subs(z, 0) == 0
# fold Euler: chi(source)=0, n_0=0, mu=3: e_src - 3 e_tgt = -3 e_loc(0)
el = sp.symbols('el')
fold = (-(1-a)*(3-0) + (3-0)*((1-a) - el))
ok &= sp.simplify(fold + 3*el) == 0
# lc threshold of (C^2, Z + b*Sigma), Z,Sigma smooth with contact 2: log discrepancy of 2nd blowup = 3-2-2b
b = sp.symbols('b'); print('lc needs b <=', sp.solve(sp.Eq(3 - 2 - 2*b, 0), b)[0])
print('ALL OK' if ok else 'FAIL')
