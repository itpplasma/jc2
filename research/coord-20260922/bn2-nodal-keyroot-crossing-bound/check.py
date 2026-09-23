"""bn2 nodal key-root crossing bound: exact checks (sympy route).

A. Lemma T (pullback tautology) on an explicit plane curve with a missing place:
   T=V(fu-1), F polynomial with F(0,u)=gamma(u), F|T=gamma(1+u^n) (not Keller).
   I_aff(T, V(k o F)) by Groebner standard-monomial count  vs  prediction
   n*deg(k o gamma) - sum_b e_b*ord_{t_b}(k o gamma)   (missing place t_b=1, e_b=n).
B. h19 truncations F_N=G(a_N(f),u): g(F_N)=f*H_N exactly, H_N = H0 mod f^N,
   I_aff(V(H_N), V(K_lam o F_N)) = 6n, n=3N-1 measured by a fibre count (no missing places), and
   J(F_N)=(eta+3a_N/2)a_N'(f) vanishes on V(H_N) (N(iv) fails).
C. Arithmetic of models M_d (bn1) and M'_d (this note), d=4..12.
"""
from sympy import (symbols, Rational as Q_, expand, groebner, Poly, factor_list,
                   series, solve, diff, simplify, cancel, degree, together, S)

f, u, t, a = symbols('f u t a')
eta, kap = Q_(1), Q_(1)
g1 = lambda T: T**2
g2 = lambda T: T**3 + eta*T
gcub = lambda x, y: y**2 - x*(x + eta)**2
res = []


def rec(name, ok, info=''):
    res.append(ok)
    print(('PASS' if ok else 'FAIL'), name, info)


def qdim(polys, gens):
    """dim_C C[gens]/(polys) for a zero-dimensional ideal (grevlex GB)."""
    G = groebner(polys, *gens, order='grevlex')
    lms = [Poly(p, *gens).monoms(order='grevlex')[0] for p in G.exprs]
    # count standard monomials in a box bounded by pure-power leading terms
    bx = [min(m[i] for m in lms if all(m[j] == 0 for j in range(len(gens)) if j != i))
          for i in range(len(gens))]
    cnt = 0
    for i in range(bx[0]):
        for j in range(bx[1]):
            if not any(i >= m[0] and j >= m[1] for m in lms):
                cnt += 1
    return cnt


def kf(lam):
    return lambda x, y: x**3 - lam*y**2


# ---- A. Lemma T on T=V(fu-1) ----
for n in (2, 3):
    tt = 1 + u**n
    P = expand(u**2 + f*u*(g1(tt) - u**2))
    Qp = expand(u**3 + eta*u + f*u*(g2(tt) - u**3 - eta*u))
    rec(f'A{n}.restr L0', expand(P.subs(f, 0) - u**2) == 0 and
        expand(Qp.subs(f, 0) - g2(u)) == 0)
    onT = lambda E: expand(cancel(E.subs(f, 1/u)))
    rec(f'A{n}.restr T', onT(P - g1(tt)) == 0 and onT(Qp - g2(tt)) == 0)
    gF = expand(gcub(P, Qp))
    q1, r1 = Poly(gF, f, u).div(Poly(f*u - 1, f, u))
    rec(f'A{n}.(fu-1) f | g(F)', r1.is_zero and expand(gF.subs(f, 0)) == 0)
    lam_star = 1/(1 + eta)**2          # k_lam(gamma(1)) = 0
    for lab, k in (('Kgen', kf(Q_(3, 7))), ('Kstar', kf(lam_star)),
                   ('Q', lambda x, y: y)):
        kg = expand(k(g1(t), g2(t)))
        ordb = 0
        kk = kg
        while expand(kk.subs(t, 1)) == 0:
            kk = expand(cancel(kk/(t - 1)))
            ordb += 1
        pred = n*degree(kg, t) - n*ordb
        I = qdim([f*u - 1, expand(k(P, Qp))], (f, u))
        rec(f'A{n}.{lab} I_aff', I == pred, f'I={I} pred={pred} ord_b={ordb}')

# ---- B. h19 truncations ----
aser = solve(eta*a + Q_(3, 4)*a**2 - kap*f, a)
aser = [s for s in aser if simplify(s.subs(f, 0)) == 0][0]
aS = series(aser, f, 0, 5).removeO()
phi = a*(4*a + 5*eta)/(3*a + 4*eta)
for N in (1, 2, 3):
    aN = expand(sum(aS.coeff(f, i)*f**i for i in range(1, N + 1)))
    PN, QN = expand(u**2 + aN), expand(u**3 + (eta + Q_(3, 2)*aN)*u)
    gF = expand(gcub(PN, QN))
    HN = expand(cancel(gF/f))
    rec(f'B{N}.f | g(F_N)', expand(gF.subs(f, 0)) == 0)
    H0 = -kap*(u**2 + eta + series(phi.subs(a, aser), f, 0, N).removeO())
    rec(f'B{N}.H_N = H0 mod f^N', all(expand(HN - H0).coeff(f, i) == 0
                                        for i in range(N)))
    # n = t-degree of V(H_N), measured independently: #F_N^{-1}(gamma(t0)) - 1 (the L0 point)
    t0 = Q_(5, 11)
    nfib = qdim([PN - g1(t0), QN - g2(t0)], (f, u)) - 1
    npred = 2*N + (N - 1)   # hyperbola sheets (2 per f-root of a_N=a) + lines f=f_i, a_N(f_i)=0, f_i!=0
    rec(f'B{N}.n = 3N-1', nfib == npred, f'n={nfib}')
    I = qdim([HN, expand(kf(Q_(3, 7))(PN, QN))], (f, u))
    rec(f'B{N}.I_aff(V(H_N),V(K))=6n', I == 6*nfib, f'I={I} degH={Poly(HN, f, u).total_degree()}')
    JN = expand(diff(PN, f)*diff(QN, u) - diff(PN, u)*diff(QN, f))
    rec(f'B{N}.J(F_N)=(eta+3a_N/2)a_N\'', expand(JN - (eta + Q_(3, 2)*aN)*diff(aN, f)) == 0)
    # fold point on V(H_N): a_N(f) = -2eta/3, u = -t/2, t^2 = -8/9 (eta=1)
    Ifold = qdim([HN, expand(3*aN + 2*eta)], (f, u))
    rec(f'B{N}.V(H_N) meets J=0', Ifold > 0, f'#=|V(H_N) cap fold|={Ifold}')

# ---- C. models ----
for d in range(4, 13):
    # M_d: m1=2, x* excess d_x=d-1 off C; d-2 transverse crossings (e=2), n=d-1, r=1, g=0
    # M'_d: same Z, x* ON C; one missing place e=d-1; n=d-1, r=1, g=0
    B_ok = (d - 1 == 2 + (d - 3))
    chi = d - ((2 - 1) + (d - 3)) == 2
    E1M = (d - 1) + 1 + 0 - 2 == (d - 2)*(2 - 1)
    E1Mp = (d - 1) + 1 + 0 - 2 == (d - 1) - 1
    fibM = 1 + (d - 1 - 2) + 2 == d          # L0 + V points + d_x
    fibMp = 1 + 0 + (d - 1) == d
    E3Mp = (d - 1) == 1*(d - 1)              # sum e_b = nu d_x at x*
    W = (d - 1) - 1                          # nu d_x - beta_x
    E4 = W == d - 1 - 0 + (1 + 0 - 2)
    rec(f'C.d={d}', all([B_ok, chi, E1M, E1Mp, fibM, fibMp, E3Mp, E4]),
        f'M_d:|B|+r={d-1}  M\'_d:|B|+r=2')
print('ALL PASS' if all(res) else 'SOME FAIL', sum(res), '/', len(res))
