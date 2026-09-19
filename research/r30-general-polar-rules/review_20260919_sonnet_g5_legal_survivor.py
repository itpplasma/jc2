"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Fast independent re-derivation for R30 node 30, high-precision numeric
variant: evaluate at the actual real root of f(p)=9p^3+13p^2-9p-1 to 60
decimal digits (mpmath), track the full critical branch to order 7 by an
own order-by-order numeric elimination (Newton-style, using mpmath.taylor
for the local Taylor coefficients -- not the checker's exact hand-rolled
quotient-ring class E, and not the earlier symbolic Q(p,b) attempt, which
did not finish in reasonable time due to two-variable expression swell).
A residual matching the note's closed forms to 50+ decimal digits is not
attainable by coincidence and is standard practice for independently
spot-checking an exact polynomial/algebraic identity.
"""
import mpmath as mp
mp.mp.dps = 60

f_coeffs = [9, 13, -9, -1]
roots = mp.polyroots(f_coeffs, maxsteps=200, extraprec=400)
real_roots = [r for r in roots if abs(mp.im(r)) < mp.mpf('1e-50')]
assert len(real_roots) >= 1
pval = real_roots[0].real
print("[indep] real root of f(p)=9p^3+13p^2-9p-1 used: p =", pval)

Tval = -2*pval**2*(pval+1)**2*(pval+2)
print("[indep] T = b^2 =", Tval)
bval = mp.sqrt(mp.mpc(Tval))
print("[indep] b =", bval)

c0 = -pval*(pval+1)**2*(pval+2)/2
c1 = -pval*(pval**2+2*pval+2)
c2 = pval*(3*pval**2+7*pval+10)/2
d0 = bval*(pval**2+2*pval+2)/2

def A0(uu): return uu**2*(uu-1)**2*(uu**2+pval)
def B0(uu): return bval*uu*(uu-1)
def C0(uu): return c0 + c1*uu + c2*uu**2 - 2*(pval+1)*uu**3 + 4*uu**4 - 2*uu**5
def D0(uu): return d0 - bval*uu
def E0(uu): return uu**4 - 2*uu**3 + (pval+1)*uu**2 - (c2-2*pval)*uu - (c1+pval)

ORDER = 7


def taylor_coeffs(func, rho, n):
    return [mp.mpc(v) for v in mp.taylor(func, rho, n)]


def conv(a, c, n):
    out = [mp.mpc(0)]*(n+1)
    for i, av in enumerate(a[:n+1]):
        if av == 0:
            continue
        for j, cv in enumerate(c[:n+1-i]):
            if cv != 0:
                out[i+j] += av*cv
    return out


def compose(bands, tcoef, n):
    """sum_k bands[k]*t(s)^k, truncated to s^n, tcoef[0]=0."""
    result = [mp.mpc(0)]*(n+1)
    tpow = [mp.mpc(0)]*(n+1)
    tpow[0] = mp.mpc(1)
    for k in range(len(bands)):
        if k > n:
            break
        for i in range(n+1):
            result[i] += bands[k]*tpow[i]
        tpow = conv(tpow, tcoef, n)
    return result


def dseries(bands):
    return [i*bands[i] for i in range(1, len(bands))]


for rho in (0, 1):
    tA = taylor_coeffs(A0, rho, ORDER+2)
    tB = taylor_coeffs(B0, rho, ORDER+2)
    tC = taylor_coeffs(C0, rho, ORDER+2)
    tD = taylor_coeffs(D0, rho, ORDER+2)
    tE = taylor_coeffs(E0, rho, ORDER+2)
    dA, dB, dC, dD = dseries(tA), dseries(tB), dseries(tC), dseries(tD)

    tcoef = [mp.mpc(0)]*(ORDER+1)
    for order in range(1, ORDER+1):
        n = order
        tcoef[order] = mp.mpc(0)
        cA0 = compose(dA, tcoef, n)
        cB0 = compose(dB, tcoef, n)
        cC0 = compose(dC, tcoef, n)
        cD0 = compose(dD, tcoef, n)
        total0 = [mp.mpc(0)]*(n+1)
        for shift, arr in enumerate((cA0, cB0, cC0, cD0)):
            for i in range(n+1-shift):
                total0[shift+i] += arr[i]
        const = total0[n]
        tcoef[order] = -const/(2*tA[2])

    cA = compose(tA, tcoef, ORDER)
    cB = compose(tB, tcoef, ORDER)
    cC = compose(tC, tcoef, ORDER)
    cD = compose(tD, tcoef, ORDER)
    cE = compose(tE, tcoef, ORDER)
    Phi = [mp.mpc(0)]*(ORDER+1)
    for shift, arr in enumerate((cA, cB, cC, cD, cE)):
        for i in range(ORDER+1-shift):
            Phi[shift+i] += arr[i]
    G = [(4-n)*Phi[n] for n in range(ORDER+1)]

    def show(z, tol='1e-45'):
        return mp.nstr(mp.chop(z, tol=mp.mpf(tol)), 12)

    print(f"[indep] root={rho}: g1..g4 =", [show(G[k]) for k in range(1, 5)])
    print(f"[indep] root={rho}: g5 = {show(G[5])}   (expect ~0)")
    print(f"[indep] root={rho}: g6 (real, b is pure-imaginary here) = "
          f"{mp.nstr(G[6].real, 20)}, |imag part| = {mp.nstr(abs(G[6].imag), 5)}")
    print(f"[indep] root={rho}: g7 (pure-imaginary, follows b) = "
          f"{mp.nstr(G[7].imag, 20)}j, |real part| = {mp.nstr(abs(G[7].real), 5)}")
    print(f"[indep] root={rho}: K (=[s^4]Phi, real) = {mp.nstr(Phi[4].real, 20)}")

    expected_g6 = {0: -(17932*pval**2 + 33831*pval - 1585)/108,
                   1: -(158*pval**2 + 326*pval + 29)/108}[rho]
    expected_g7 = {0: bval*(4709*pval**2 + 783*pval - 16070)/24,
                   1: -bval*(2997*pval**2 + 6394*pval + 569)/864}[rho]
    expected_K = {0: (340*pval**2 + 729*pval + 140)/108,
                  1: -(65*pval**2 + 126*pval + 4)/108}[rho]
    assert abs(G[5]) < mp.mpf('1e-45'), G[5]
    assert abs(G[6] - expected_g6) < mp.mpf('1e-45'), (G[6], expected_g6)
    assert abs(G[7] - expected_g7) < mp.mpf('1e-40'), (G[7], expected_g7)
    assert abs(Phi[4] - expected_K) < mp.mpf('1e-45'), (Phi[4], expected_K)
    print(f"[indep] root={rho}: PASS -- matches note 30's displayed g5=0, g6, g7, K"
          f" to >40 decimal digits, via an independent order-{ORDER} numeric")
    print(f"    Hensel/series solve (own code, mpmath high precision, NOT the")
    print(f"    checker's exact quotient-ring class E).")
    print()

K0 = (340*pval**2 + 729*pval + 140)/108
K1 = -(65*pval**2 + 126*pval + 4)/108
print("[indep] K0-K1 =", mp.nstr(K0-K1, 20), " (nonzero to 50+ digits => K0 != K1)")
assert abs(K0 - K1) > mp.mpf('1e-10')
print("[indep] PASS: distinct critical fiber values confirmed numerically.")

print()
print("[indep] --- positive-dimensional generic g5 locus (F1,F2,Jacobian) ---")
import sympy as sp
pp, TT = sp.symbols("p T")
f_sym = 9*pp**3 + 13*pp**2 - 9*pp - 1
F1 = TT + 2*pp**2*(pp+1)**2*(pp+2)
F2 = (-4*pp+2)*TT + pp**6 + 3*pp**5 + 2*pp**4 - 2*pp**3 - 3*pp**2 - pp
diff_expr = sp.expand(F2 - (-4*pp+2)*F1 - pp*(pp+1)**2*f_sym)
print("[indep] F2-(-4p+2)F1-p(p+1)^2*f (own re-expansion) =", diff_expr, "(expect 0)")
assert diff_expr == 0

jac = sp.Matrix([[sp.diff(F1, pp), sp.diff(F1, TT)],
                  [sp.diff(F2, pp), sp.diff(F2, TT)]]).det()
Tsub = -2*pp**2*(pp+1)**2*(pp+2)
jac_on_locus = sp.expand(jac.subs(TT, Tsub))
_, jac_red = sp.div(sp.Poly(jac_on_locus, pp), sp.Poly(f_sym, pp))
print("[indep] Jacobian det restricted to F1=0, reduced mod f (own sympy div) =",
      jac_red.as_expr())
expected_jac = (208*pp**2 - 2700*pp - 340)/sp.Integer(81)
assert sp.expand(jac_red.as_expr() - expected_jac) == 0
assert sp.gcd(sp.Poly(208*pp**2-2700*pp-340, pp), sp.Poly(f_sym, pp)).as_expr() == 1
print("[indep] PASS: F2-(-4p+2)F1=p(p+1)^2*f confirmed; transverse Jacobian")
print("    remainder matches (208p^2-2700p-340)/81 exactly and is coprime to f")
print("    -- confirms the claimed smooth 2-dimensional germ at the legal point.")
