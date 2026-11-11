# Numerical check (300 bits) of the tau-line ("spinor") form of equation (III) on all exact-degree solutions.
#   r = tau^2 - tau, bar: tau -> 1 - tau, sigma = tau - 1/2.
#   u = prod (tau - tau_i) (normalised so that u*ubar = U), tau_i := 1 - K(r_i) over the roots r_i of U;
#   a := (K - tau)/ubar.  Claims:
#   (c) u abar - ubar a = 2 tau - 1      (b) 3 a abar = 2 (rU - r)'      a(1) = 0
#   psi := a/u = k_d/u_d - sum_i w_i/(tau - tau_i),  w_i = 1/U'(r_i);  psi(0)=1, psi(1)=0,
#   psi'(0) = h(0) - 1,  psi'(1) = -4 (1 + h(0)),  h(0) = 1 + sum w_i/tau_i^2 = -sum w_i/(tau_i r_i) = -1 + (1/3) sum 1/r_i
#   odd power sums: sum_i s_i^k = sum_j a_j^k for odd k <= 2d-3 (s_i, a_j the sigma-coordinates of the roots of u, a).
import sys
d = int(sys.argv[1])
names = ['u%d'%i for i in range(1,d+1)] + ['k%d'%i for i in range(1,d+1)]
S = PolynomialRing(QQ, names, order='lex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
U = 1 + sum(g['u%d'%i]*r^i for i in range(1,d+1)); K = 1 + sum(g['k%d'%i]*r^i for i in range(1,d+1))
e = 3*(K^2-K-r) - 2*U*(r*U-r).derivative()
J = S.ideal(e.coefficients()).saturation(S.ideal(g['u%d'%d]))[0]
sols = J.variety(QQbar)
C = ComplexField(300); Rt.<tau> = PolynomialRing(C); Rr.<rr> = PolynomialRing(C)
worst = 0
def nrm(f): return max([abs(c) for c in f.list()] + [0])
for s in sols:
    uc = [C(1)]+[C(s[g['u%d'%i]]) for i in range(1,d+1)]; kc = [C(1)]+[C(s[g['k%d'%i]]) for i in range(1,d+1)]
    Ur = sum(c*rr^i for i,c in enumerate(uc)); Kr = sum(c*rr^i for i,c in enumerate(kc))
    rt = tau^2-tau
    Ut = Ur(rt); Kt = Kr(rt)
    roots = [z for z,m in Ur.roots()]
    taus = [1 - Kr(z) for z in roots]
    lam = C(uc[d]).sqrt()*(C(-1)**d).sqrt()          # u = lam * prod(tau - tau_i): u*ubar has leading coeff lam^2 (-1)^d = u_d
    u = lam*prod(tau - t for t in taus); ub = u(1-tau)
    a, rem = (Kt - tau).quo_rem(ub); ab = a(1-tau)
    Mp = (rr*Ur - rr).derivative()(rt)
    errs = [nrm(u*ub - Ut), nrm(rem), nrm(u*ab - ub*a - (2*tau-1)), nrm(3*a*ab - 2*Mp), abs(a(1))]
    w = [1/Ur.derivative()(z) for z in roots]
    cc = kc[d]/uc[d]
    psi = lambda t: cc - sum(wi/(t - ti) for wi,ti in zip(w,taus))
    dpsi = lambda t: sum(wi/(t - ti)^2 for wi,ti in zip(w,taus))
    h0 = uc[1]-kc[1]
    t0 = C(0.37, 0.21)
    errs += [abs(psi(t0) - a(t0)/u(t0)), abs(psi(0)-1), abs(psi(1)), abs(dpsi(0) - (h0-1)), abs(dpsi(1) + 4*(1+h0)),
             abs(h0 - 1 - sum(wi/ti^2 for wi,ti in zip(w,taus))), abs(h0 + sum(wi/(ti*z) for wi,ti,z in zip(w,taus,roots))),
             abs(h0 + 1 - sum(1/z for z in roots)/3)]
    sig_u = [t - C(1)/2 for t in taus]; sig_a = [z - C(1)/2 for z,m in a.roots() for _ in range(m)]
    for k in range(1, 2*d-2, 2):
        errs.append(abs(sum(x^k for x in sig_u) - sum(x^k for x in sig_a)))
    worst = max(worst, max(errs))
print('d=%d: %d solutions (2*Catalan(d-1) = %d); largest deviation in all identities: %.3e' % (d, len(sols), 2*catalan_number(d-1), worst))
