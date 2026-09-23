"""Symbolic checks for the cubic Faber lemma (proof.md s.1-3).
(1) Faber polynomials Phi_m of v^3+p v+q: Phi_m(v(tau)) = tau^m + O(tau^-1), Phi_{3i} = t^i.
(2) 1/(3v^2+p) has only tau^(<=-2) terms (so tau^(>=-1) coefficients of Q are constant).
(3) Leading-form Jacobian formula J(x^al phi(W), x^be psi(W)) = x^(al+be+mu-1)(al phi psi' - be phi' psi).
(4) Punctured-plane control P=f^6u^3+c/f, Q=s f^2 u: J=-c s exactly; D=P(f,0)=c/f not regular.
(5) Degree-3 positive control P=(f+u)^3+u, Q=f+u: J=-1; depressed form p=0? (p const, q linear).
Usage: timeout 120 python3 faber_check.py"""
import sympy as sp
v, p, q, T, W, s, c, f, u = sp.symbols('v p q T W s c f u')
x, mu = sp.symbols('x mu', positive=True)
ORD = 14
# v(tau) as series in T = 1/tau: v = tau*(1 + sum a_k T^k); solve v^3+p v+q = tau^3
# write v = (1/T)*w(T), w^3 + p T^2 w + q T^3 = 1
w = 1
for _ in range(ORD):
    w = sp.series((1 - p*T**2*w - q*T**3)**sp.Rational(1, 3), T, 0, ORD).removeO()
w = sp.expand(w)
vt = w / T  # v(tau), tau = 1/T

def faber(m):
    # tau^m as series in 1/v: tau = v (1 + p v^-2 + q v^-3)^(1/3)
    y = sp.symbols('y')  # y = 1/v
    ser = sp.series((1 + p*y**2 + q*y**3)**sp.Rational(m, 3), y, 0, m + 1).removeO()
    return sp.expand(ser.subs(y, 1/v) * v**m)  # series kept to y^m: exactly the polynomial part

ok = True
for m in range(1, 8):
    Fm = faber(m)
    e = sp.expand(Fm.subs(v, vt) - T**(-m))
    e = sp.expand(sp.series(e, T, 0, 3).removeO())
    good = all(sp.Poly(sp.expand(t * T**(m+2)), T).monoms()[0][0] >= m + 3 for t in sp.Add.make_args(e) if t != 0)
    print(f"(1) Phi_{m} = {sp.factor(Fm) if m % 3 == 0 else Fm};  Phi(v(tau))-tau^m has only tau^<=-1: {good}")
    if m % 3 == 0:
        z = sp.expand(Fm - (v**3 + p*v + q)**(m//3))
        print(f"    Phi_{m} - t^{m//3} = {z}")
        ok &= (z == 0)
    ok &= good
# (2)
dv = sp.series(1/(3*vt**2 + p), T, 0, 7).removeO()
pw = sorted(sp.Poly(sp.expand(dv), T).monoms())
print("(2) 1/(3v^2+p) = ", sp.expand(dv), "; min tau-power <= -2:", pw[0][0] >= 2)
ok &= pw[0][0] >= 2
# (3)
al, be = sp.symbols('al be')
cs = sp.symbols('c0:5')
phiW = W**3 + p*W + q; psiW = sum(cs[i]*W**i for i in range(5))
F = x**al * phiW.subs(W, x**mu*v); G = x**be * psiW.subs(W, x**mu*v)
J = sp.diff(F, x)*sp.diff(G, v) - sp.diff(F, v)*sp.diff(G, x)
rhs = (x**(al+be+mu-1)*(al*phiW*sp.diff(psiW, W) - be*sp.diff(phiW, W)*psiW)).subs(W, x**mu*v)
chk = sp.simplify(sp.powsimp(sp.expand(J - rhs), force=True))
print("(3) leading-form Jacobian formula residual:", chk); ok &= (chk == 0)
# (4)
P = f**6*u**3 + c/f; Q = s*f**2*u
J4 = sp.simplify(sp.diff(P, f)*sp.diff(Q, u) - sp.diff(P, u)*sp.diff(Q, f))
print("(4) C*xC control J =", J4, "; P(f,0) =", P.subs(u, 0)); ok &= (J4 == -c*s)
# (5)
P = (f+u)**3 + u; Q = f + u
J5 = sp.expand(sp.diff(P, f)*sp.diff(Q, u) - sp.diff(P, u)*sp.diff(Q, f))
print("(5) positive control J =", J5); ok &= (J5 == -1)
print("ALL OK" if ok else "FAILURE")
